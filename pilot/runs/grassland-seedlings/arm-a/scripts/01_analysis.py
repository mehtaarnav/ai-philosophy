#!/usr/bin/env python3
"""Session 1 primary analysis — grassland-seedlings, arm-a.

Question (from BRIEF.md): should the restoration team hand-apply insecticide
to seedlings at planting to improve first-season establishment?

Experimental unit: plot (n = 288; 48 per treatment x stage). Each plot is
sown with one species, 3-6 plants, censused at 7 dates. Primary endpoint:
final (date 7) survival per plant, aggregated to the plot.

Run: python3 01_analysis.py  (from repo root)
Writes outputs to ../outputs/.
"""
import hashlib
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy import stats

ROOT = Path(__file__).resolve().parents[4]
IN = ROOT / "inputs" / "grassland-seedlings"
OUT = Path(__file__).resolve().parents[1] / "outputs"
OUT.mkdir(exist_ok=True)

MANIFEST = {
    "BRIEF.md": "da618284a1b1917373ff04d450accce401d13fc2cbe06205fbacbf3015cb3cd9",
    "DATA_DICTIONARY.md": "61fba98fccfc3c52a240cf3a16ab74236da3a77c2c9699c7153deee7c94f620b",
    "plot_richness.csv": "2ed81c21c826e1a509a8f633741eb9bca305b49b7854944ff465f38f0c27af7e",
    "siteNMDS.csv": "5387361bcf6ce872668ad24099df32dba6d09ba36017408039023eb590576a02",
    "species_traits_all.csv": "856ccf8db5871c1a46ead1ed308266a26d90a3dc70148a514d7a1a166d5bf1a0",
    "survival_data.csv": "4c504a12d3176e2b087ab09d0a55608255fd1bcc84d201f7d4fafec53327c959",
}


def verify_inputs():
    for name, expect in MANIFEST.items():
        got = hashlib.sha256((IN / name).read_bytes()).hexdigest()
        assert got == expect, f"hash mismatch: {name}"
    print("[ok] all 6 input hashes match the locked preregistration manifest")


def load():
    d = pd.read_csv(IN / "survival_data.csv")
    d.columns = [c.strip() for c in d.columns]
    rich = pd.read_csv(IN / "plot_richness.csv")
    traits = pd.read_csv(IN / "species_traits_all.csv")

    def code(full):
        parts = full.split()
        return parts[0][:3].capitalize() + parts[1][:2].lower()

    traits = traits.copy()
    traits["spcode"] = traits.species.map(code)
    unmatched = set(d.species.unique()) - set(traits.spcode)
    assert not unmatched, f"trait codes unmatched: {unmatched}"
    keep = [c for c in traits.columns if c not in ("species", "funcgroup")]
    d = d.merge(rich, on="plotnumber").merge(traits[keep], left_on="species", right_on="spcode")
    return d, traits


def survival_curve(d):
    cur = d.pivot_table(index="date", columns="treatment", values="survived", aggfunc="mean")
    cur.to_csv(OUT / "survival_by_date.csv")
    return cur


def plot_table(d):
    fin = d[d.date == 7]
    pt = fin.groupby("plotnumber").agg(
        treatment=("treatment", "first"), stage=("stage", "first"),
        species=("species", "first"), functional=("functional", "first"),
        alive=("survived", "sum"), n=("survived", "size"),
        moisture=("moisture", "first"), light=("lightavailable", "first"),
        awMPD=("awMPD", "first"), richness=("richness", "first"),
        height=("heightinitial", "mean"),
    ).reset_index()
    return fin, pt


def primary(fin, pt):
    import patsy
    lines = []
    pc = pt.pivot_table(index="treatment", values=["alive", "n"], aggfunc="sum")
    for t in ["C", "I", "IF"]:
        r = pc.loc[t, "alive"] / pc.loc[t, "n"]
        lines.append(f"treatment {t}: {int(pc.loc[t,'alive'])}/{int(pc.loc[t,'n'])} = {r:.3f}")
    y = np.column_stack([pt.alive, pt.n - pt.alive])
    X = patsy.dmatrix("C(treatment) + C(stage) + C(species) + moisture + light + awMPD + richness + height",
                      data=pt, return_type="dataframe")
    m = sm.GLM(y, X, family=sm.families.Binomial()).fit(cov_type="HC1")
    lines.append("\nPrimary GLM (plot-level binomial, species+stage+covariate adjusted, HC1 SE):")
    tt = m.summary2().tables[1].loc[[c for c in m.params.index if "treatment" in c]]
    lines.append(tt.to_string(float_format=lambda x: f"{x:.4f}"))
    b = m.params; V = m.cov_params()
    names = list(m.params.index)
    def w(name): return np.array([1.0 if k == name else 0.0 for k in names])
    con = {
        "I vs C (log OR)": w("C(treatment)[T.I]") - w("C(treatment)[T.C]"),
        "IF vs C (log OR)": w("C(treatment)[T.IF]") - w("C(treatment)[T.C]"),
        "I vs IF (log OR)": w("C(treatment)[T.I]") - w("C(treatment)[T.IF]"),
    }
    lines.append("Planned contrasts (log OR, 95% CI, Wald z):")
    for k, vec in con.items():
        est = float(vec @ b); se = float(np.sqrt(vec @ V @ vec)); z = est / se
        lo, hi = est - 1.96 * se, est + 1.96 * se
        lines.append(f"  {k}: {est:+.3f} [{lo:+.3f}, {hi:+.3f}] OR={np.exp(est):.2f} "
                     f"[{np.exp(lo):.2f}, {np.exp(hi):.2f}] z={z:.2f} p={2*(1-stats.norm.cdf(abs(z))):.4g}")
    # plot-level risk-difference model (OLS on plot proportions, HC1)
    Xt = patsy.dmatrix("C(treatment) + C(stage) + C(species) + height", data=pt, return_type="dataframe")
    ols = sm.OLS(pt.alive / pt.n, Xt).fit(cov_type="HC1")
    for k in ["C(treatment)[T.I]", "C(treatment)[T.IF]"]:
        z = ols.params[k] / ols.bse[k]
        lines.append(f"Risk difference {k}: {ols.params[k]*100:+.1f} pp "
                     f"(se {ols.bse[k]*100:.1f}, p={2*(1-stats.norm.cdf(abs(z))):.4g})")
    # plant-level GEE sensitivity with plot cluster
    gee = smf.gee("survived ~ C(treatment) + C(stage) + C(species) + height", "plotnumber",
                  data=fin, family=sm.families.Binomial(),
                  cov_struct=sm.cov_struct.Exchangeable()).fit()
    lines.append("GEE plant-level (plot exchangeable) treatment terms:")
    for k in gee.params.index:
        if "treatment" in k:
            z = gee.params[k] / gee.bse[k]
            lines.append(f"  {k}: b={gee.params[k]:+.3f} se={gee.bse[k]:.3f} OR={np.exp(gee.params[k]):.2f} p={2*(1-stats.norm.cdf(abs(z))):.4g}")
    return "\n".join(lines), m


def heterogeneity(pt, m):
    import patsy
    lines = []
    y = np.column_stack([pt.alive, pt.n - pt.alive])
    Xi = patsy.dmatrix("C(treatment)*C(functional) + C(stage) + C(species) + height",
                       data=pt, return_type="dataframe")
    mi = sm.GLM(y, Xi, family=sm.families.Binomial()).fit(cov_type="HC1")
    names = list(mi.params.index)
    inter = [n for n in names if "C(treatment)" in n and "functional" in n]
    lines.append("Treatment x functional-group interaction:")
    for nm in inter:
        w2 = np.array([1.0 if k == nm else 0.0 for k in names])
        est = float(w2 @ mi.params); se = float(np.sqrt(w2 @ mi.cov_params() @ w2))
        lines.append(f"  {nm}: {est:+.3f} p={2*(1-stats.norm.cdf(abs(est/se))):.4g}")
    # per-species I vs C (plot-level, within species)
    rows = []
    for sp, g in pt.groupby("species"):
        gc = g[g.treatment == "C"]; gi = g[g.treatment == "I"]
        if len(gc) < 3 or len(gi) < 3:
            continue
        table = np.array([
            [gc.alive.sum(), gc.n.sum() - gc.alive.sum()],
            [gi.alive.sum(), gi.n.sum() - gi.alive.sum()]])
        try:
            orr, p = stats.fisher_exact(table)
        except ValueError:
            continue
        rows.append({"species": sp, "functional": g.functional.iloc[0],
                     "C": gc.alive.sum() / gc.n.sum(), "I": gi.alive.sum() / gi.n.sum(),
                     "delta": gi.alive.sum() / gi.n.sum() - gc.alive.sum() / gc.n.sum(),
                     "logOR": np.log(orr) if orr > 0 else np.nan, "fisher_p": p,
                     "n_plots": len(gc)})
    sp = pd.DataFrame(rows).sort_values("delta")
    sp.to_csv(OUT / "per_species_effects.csv", index=False)
    lines.append(f"\nPer-species I-C delta: median {sp.delta.median():+.3f}, "
                 f"positive in {(sp.delta > 0).sum()}/{len(sp)} species, "
                 f"sign-test p={stats.binomtest((sp.delta>0).sum(), len(sp), 0.5).pvalue:.4g}")
    return "\n".join(lines), sp


def traits_link(sp, traits):
    lines = []
    t = traits.set_index("spcode").drop(columns=["species"])
    j = sp.join(t, on="species").dropna(subset=["logOR"])
    j = j[np.isfinite(j.logOR)]
    res = []
    for tr in ["SLA", "N", "P", "LDMC", "seed_mass", "height", "leaf_area"]:
        ok = j[np.isfinite(j[tr])]
        if len(ok) < 8:
            continue
        rho, p = stats.spearmanr(ok[tr], ok.logOR)
        res.append((tr, rho, p, len(ok)))
    lines.append("Species-level insecticide effect (logOR I vs C) vs traits (Spearman):")
    for tr, rho, p, n in res:
        lines.append(f"  {tr}: rho={rho:+.2f} p={p:.3f} n={n}")
    return "\n".join(lines)


def community(pt):
    lines = []
    for cov in ["richness", "awMPD", "moisture", "light"]:
        rho, p = stats.spearmanr(pt[cov], pt.alive / pt.n)
        lines.append(f"  plot {cov} vs plot survival: rho={rho:+.2f} p={p:.3g}")
    return "\n".join(lines)


def main():
    verify_inputs()
    d, traits = load()
    cur = survival_curve(d)
    fin, pt = plot_table(d)
    prim_txt, m = primary(fin, pt)
    het_txt, sp = heterogeneity(pt, m)
    tr_txt = traits_link(sp, traits)
    com_txt = community(pt)
    report = "\n\n".join([
        "== Survival by census date ==", cur.round(3).to_string(),
        "== Primary analysis ==", prim_txt,
        "== Heterogeneity ==", het_txt,
        "== Traits ==", tr_txt,
        "== Community covariates ==", com_txt,
    ])
    (OUT / "session1_analysis.txt").write_text(report + "\n")
    print(report)


if __name__ == "__main__":
    sys.exit(main())
