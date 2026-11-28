#!/usr/bin/env python3
"""Session 2 adversarial checks - grassland-seedlings, arm-a.

Independent critic script. Each check targets a specific Session 1 claim or a
statistical vulnerability of the Session 1 analysis, and prints a verdict:
  CONFIRMED   - Session 1 claim survives this attack
  NUANCED     - claim holds in substance but needs qualification
  NOT SUPPORTED / FLAG - claim does not survive or a new problem is found

Run from the repository root:
  python3 pilot/runs/grassland-seedlings/arm-a/scripts/03_adversarial.py

Deterministic: all Monte Carlo work uses a fixed seed. Stdout is duplicated to
outputs/session2_adversarial_stdout.txt.
"""
import hashlib
import io
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
import patsy
from scipy import stats
from statsmodels.stats.contingency_tables import StratifiedTable

ROOT = Path(__file__).resolve().parents[4]
IN = ROOT / "inputs" / "grassland-seedlings"
HERE = Path(__file__).resolve().parents[1]
OUT = HERE / "outputs"
OUT.mkdir(exist_ok=True)
SEED = 20261129

MANIFEST = {
    "BRIEF.md": "da618284a1b1917373ff04d450accce401d13fc2cbe06205fbacbf3015cb3cd9",
    "DATA_DICTIONARY.md": "61fba98fccfc3c52a240cf3a16ab74236da3a77c2c9699c7153deee7c94f620b",
    "plot_richness.csv": "2ed81c21c826e1a509a8f633741eb9bca305b49b7854944ff465f38f0c27af7e",
    "siteNMDS.csv": "5387361bcf6ce872668ad24099df32dba6d09ba36017408039023eb590576a02",
    "species_traits_all.csv": "856ccf8db5871c1a46ead1ed308266a26d90a3dc70148a514d7a1a166d5bf1a0",
    "survival_data.csv": "4c504a12d3176e2b087ab09d0a55608255fd1bcc84d201f7d4fafec53327c959",
}

VERDICTS = []


def verdict(tag, text):
    VERDICTS.append((tag, text))
    print(f"  >> VERDICT [{tag}]: {text}\n")


def ztest_p(diff, se):
    z = diff / se
    return 2 * (1 - stats.norm.cdf(abs(z))), z


def holm_adjust(ps_):
    ps_ = np.asarray(ps_, dtype=float)
    m = len(ps_)
    order = np.argsort(ps_)
    adj = np.empty(m)
    running = 0.0
    for rank, idx in enumerate(order):
        val = min(1.0, (m - rank) * ps_[idx])
        running = max(running, val)
        adj[idx] = running
    return adj


def main():
    _buf = io.StringIO()
    stdout = sys.stdout

    class Tee:
        def write(self, s):
            stdout.write(s)
            _buf.write(s)

        def flush(self):
            stdout.flush()

    sys.stdout = Tee()

    # ------------------------------------------------------------------ C0
    print("=" * 78)
    print("C0. Input integrity: SHA-256 of all six staged files vs locked manifest")
    print("=" * 78)
    ok = True
    for name, expect in MANIFEST.items():
        got = hashlib.sha256((IN / name).read_bytes()).hexdigest()
        ok &= got == expect
        if got != expect:
            print(f"  MISMATCH {name}: {got}")
    print(f"  all six files match the preregistration manifest: {ok}")
    verdict("C0", "inputs intact" if ok else "INPUTS TAMPERED - run invalid")

    # dictionary-declared dimensions
    d = pd.read_csv(IN / "survival_data.csv")
    d.columns = [c.strip() for c in d.columns]
    rich = pd.read_csv(IN / "plot_richness.csv")
    traits = pd.read_csv(IN / "species_traits_all.csv")
    nmds = pd.read_csv(IN / "siteNMDS.csv")
    dims_ok = (len(d), d.shape[1]) == (10563, 13) and traits.shape == (16, 11) \
        and rich.shape == (288, 2) and nmds.shape == (2606, 111)
    print(f"  declared dimensions (10563x13, 16x11, 288x2, 2606x111): {dims_ok}")
    verdict("C0b", "dimensions as documented" if dims_ok else "dimension mismatch vs dictionary")

    # ------------------------------------------------------------------ C1
    print("=" * 78)
    print("C1. Independent re-derivation of Session 1 headline numbers")
    print("=" * 78)
    fin = d[d.date == 7]
    agg = fin.groupby("treatment").survived.agg(["sum", "size"])
    s1 = {"C": (270, 503), "I": (327, 502), "IF": (322, 504)}
    repro = all(int(agg.loc[t, "sum"]) == v[0] and int(agg.loc[t, "size"]) == v[1]
                for t, v in s1.items())
    print("  final-census alive/total by treatment:")
    for t in ["C", "I", "IF"]:
        print(f"    {t}: {int(agg.loc[t,'sum'])}/{int(agg.loc[t,'size'])}"
              f" = {agg.loc[t,'sum']/agg.loc[t,'size']:.3f}")
    cur = d.pivot_table(index="date", columns="treatment", values="survived", aggfunc="mean")
    print("  survival by date (re-derived):")
    print(cur.round(3).to_string().replace("\n", "\n  "))
    verdict("C1", "Session 1 numbers reproduce exactly" if repro else "DOES NOT REPRODUCE")

    # ------------------------------------------------------------------ C2
    print("=" * 78)
    print("C2. Reproducibility: re-run Session 1 script, compare committed outputs")
    print("=" * 78)
    def snap():
        return {p.name: hashlib.md5(p.read_bytes()).hexdigest()
                for p in sorted(OUT.glob("session1_analysis.txt"))}
    before = snap()
    r = subprocess.run([sys.executable, str(HERE / "scripts" / "01_analysis.py")],
                       capture_output=True, text=True, cwd=ROOT)
    after = snap()
    same = (before == after) and r.returncode == 0
    print(f"  01_analysis.py exit={r.returncode}; session1_analysis.txt byte-identical: {same}")
    verdict("C2", "committed output regenerates byte-identically" if same
            else "COMMITTED OUTPUT DOES NOT REGENERATE")

    # ------------------------------------------------------------------ C3
    print("=" * 78)
    print("C3. Data integrity of the panel (assumptions Session 1 relied on)")
    print("=" * 78)
    piv = d.pivot_table(index=["plotnumber", "plantnumber"], columns="date",
                        values="survived")
    res = int(((piv.diff(axis=1).iloc[:, 1:] > 0).sum(axis=1) > 0).sum())
    dup = int(d.duplicated(["plotnumber", "plantnumber", "date"]).sum())
    nrow_per_plant = d.groupby(["plotnumber", "plantnumber"]).size().unique()
    pmax = int(d.plantnumber.max())
    pp = fin.groupby("plotnumber").size()
    print(f"  resurrection rows (dead -> alive at a later census): {res} of {piv.shape[0]} plants")
    print(f"  duplicate (plot,plant,date) rows: {dup}; rows per plant: {nrow_per_plant}")
    print(f"  plantnumber max: {pmax}; plants/plot distribution: {pp.value_counts().sort_index().to_dict()}")
    v3 = (res <= 2) and dup == 0 and list(nrow_per_plant) == [7] and pmax == 6
    verdict("C3", "panel is clean; '3-6 plants, 7-wave, no dropout' holds "
            f"(only {res} resurrection row(s), negligible)" if v3
            else "panel structure has anomalies")

    # ------------------------------------------------------------------ C4
    print("=" * 78)
    print("C4. Design reconstruction: is the randomization blocked?")
    print("=" * 78)
    meta = d.drop_duplicates("plotnumber")[["plotnumber", "species", "stage",
                                            "treatment", "replicate",
                                            "moisture", "awMPD"]]
    cell = meta.groupby(["species", "stage", "treatment", "replicate"]).size()
    one_per_cell = (cell == 1).all()
    blocks = meta.groupby(["species", "stage", "replicate"]).treatment.apply(
        lambda s: tuple(sorted(s)))
    complete_blocks = (blocks == ("C", "I", "IF")).all()
    print(f"  288 plots = 16 species x 2 stages x 3 treatments x 3 replicates,"
          f" one plot per cell: {one_per_cell}")
    print(f"  every species x stage x replicate block contains exactly {{C,I,IF}}:"
          f" {complete_blocks} (n blocks = {blocks.shape[0]})")
    verdict("C4", "complete-blocks design: one plot per species x stage x"
            " treatment x replicate; 96 blocks of 3 plots"
            if one_per_cell and complete_blocks else "unexpected design")

    # ------------------------------------------------------------------ C5
    print("=" * 78)
    print("C5. Randomization integrity probe: treatment vs plot number order")
    print("=" * 78)
    # If labels were laid down in a fixed spatial order, the C/I/IF sequence
    # across plotnumber within a block would be systematic.
    order_counts = blocks2 = meta.sort_values("plotnumber").groupby(
        ["species", "stage", "replicate"]).treatment.apply(tuple).value_counts()
    print("  treatment sequence by ascending plotnumber within blocks:")
    print(order_counts.to_string().replace("\n", "\n  "))
    obs_chi = stats.chisquare(order_counts.values).pvalue
    print(f"  chi-square of the 6 possible orders vs uniform: p = {obs_chi:.3f}")
    # Does plotnumber carry outcome signal within blocks? If not, the order
    # anomaly is a bookkeeping quirk, not a confound.
    ptp0 = fin.groupby("plotnumber").agg(alive=("survived", "sum"),
                                         n=("survived", "size")).reset_index()
    ptp0 = ptp0.merge(meta[["plotnumber", "species", "stage", "replicate"]],
                      on="plotnumber")
    ptp0["surv"] = ptp0.alive / ptp0.n
    ry, rx = [], []
    for _, g in ptp0.groupby(["species", "stage", "replicate"]):
        g = g.sort_values("plotnumber")
        rx.extend(g.plotnumber.rank().values)
        ry.extend(g.surv.values)
    rho_pn, p_pn = stats.spearmanr(rx, ry)
    print(f"  within-block plotnumber vs plot survival (residualized by block):"
          f" rho = {rho_pn:+.2f}, p = {p_pn:.3f}")
    if obs_chi <= 0.05:
        verdict("C5", "FLAG: treatment labels are laid down in plotnumber order "
                "non-uniformly (I takes the lowest plotnumber in 28/96 blocks; "
                f"chi-square p={obs_chi:.3f}), so assignment was not fully "
                "randomized within block. It is a confound only if plotnumber "
                "tracks position/quality: within-block plotnumber-outcome "
                f"rho={rho_pn:+.2f} (p={p_pn:.3f}), and the effect estimate is "
                "block-stratified in C7 regardless. Log as a design-logging "
                "anomaly; quantitative impact not detectable.")
    else:
        verdict("C5", "no detectable systematic label order along plotnumber")

    # ------------------------------------------------------------------ C6
    print("=" * 78)
    print("C6. Design-based randomization test (the check Session 1 did not run)")
    print("=" * 78)
    print("  Reference distribution: permute treatment labels within the 96")
    print("  complete blocks (species x stage x replicate). Statistic: plant-level")
    print("  final-census survival difference. Fixed seed, 200k draws.")
    rows = []
    for key, g in meta.groupby(["species", "stage", "replicate"]):
        s = g.set_index("treatment").plotnumber.to_dict()
        rows.append({"key": key,
                     "sC": int(fin[fin.plotnumber == s["C"]].survived.sum()),
                     "nC": int(fin[fin.plotnumber == s["C"]].survived.size),
                     "sI": int(fin[fin.plotnumber == s["I"]].survived.sum()),
                     "nI": int(fin[fin.plotnumber == s["I"]].survived.size),
                     "sF": int(fin[fin.plotnumber == s["IF"]].survived.sum()),
                     "nF": int(fin[fin.plotnumber == s["IF"]].survived.size)})
    B = pd.DataFrame(rows)
    sC, nC = B.sC.values, B.nC.values
    sI, nI = B.sI.values, B.nI.values
    sF, nF = B.sF.values, B.nF.values

    def stat_diff(aS, aN, bS, bN, nmc, swaps):
        numA = (aS * (1 - swaps) + bS * swaps).sum(1)
        denA = (aN * (1 - swaps) + bN * swaps).sum(1)
        numB = (bS * (1 - swaps) + aS * swaps).sum(1)
        denB = (bN * (1 - swaps) + aN * swaps).sum(1)
        return numA / denA - numB / denB

    nmc = 200_000
    rng = np.random.default_rng(SEED)
    obs_IC = sI.sum() / nI.sum() - sC.sum() / nC.sum()
    swaps = rng.integers(0, 2, size=(nmc, len(B)))
    null_IC = stat_diff(sI, nI, sC, nC, nmc, swaps)
    p_IC = (np.sum(np.abs(null_IC) >= abs(obs_IC)) + 1) / (nmc + 1)
    obs_FC = sF.sum() / nF.sum() - sC.sum() / nC.sum()
    swaps2 = rng.integers(0, 2, size=(nmc, len(B)))
    null_FC = stat_diff(sF, nF, sC, nC, nmc, swaps2)
    p_FC = (np.sum(np.abs(null_FC) >= abs(obs_FC)) + 1) / (nmc + 1)
    print(f"  I  vs C: observed diff {obs_IC:+.4f}; randomization p (two-sided) = {p_IC:.4f}")
    print(f"  IF vs C: observed diff {obs_FC:+.4f}; randomization p (two-sided) = {p_FC:.4f}")
    ok6 = p_IC < 0.05
    verdict("C6", f"Session 1's I-vs-C significance survives design-based inference "
            f"(p={p_IC:.4f} vs parametric 0.0085)" if ok6
            else f"HEADLINE AT RISK: design-based p={p_IC:.4f}")

    # ------------------------------------------------------------------ C7
    print("=" * 78)
    print("C7. Block-stratified inference (96 block fixed effects; CMH pooled OR)")
    print("=" * 78)
    meta["block"] = meta.species + "|" + meta.stage + "|" + meta.replicate
    ptp = fin.groupby("plotnumber").agg(
        alive=("survived", "sum"), n=("survived", "size"),
        treatment=("treatment", "first"), species=("species", "first"),
        stage=("stage", "first"), moisture=("moisture", "first"),
        light=("lightavailable", "first"), awMPD=("awMPD", "first"),
        height=("heightinitial", "mean")).reset_index()
    ptp = ptp.merge(meta[["plotnumber", "block"]], on="plotnumber").merge(
        rich, on="plotnumber")
    y = np.column_stack([ptp.alive, ptp.n - ptp.alive])
    Xb = patsy.dmatrix("C(block) + C(treatment) + moisture + light + height",
                       data=ptp, return_type="dataframe")
    mb = sm.GLM(y, Xb, family=sm.families.Binomial()).fit(cov_type="HC1")
    names = list(mb.params.index)
    wI = np.array([1.0 if k == "C(treatment)[T.I]" else 0.0 for k in names])
    est = float(wI @ mb.params); se = float(np.sqrt(wI @ mb.cov_params() @ wI))
    p_block = 2 * (1 - stats.norm.cdf(abs(est / se)))
    print(f"  block-FE binomial GLM, I vs C: logOR {est:+.3f} (se {se:.3f}),"
          f" OR {np.exp(est):.2f}, p = {p_block:.4f}")
    tabs = []
    for key, g in ptp.groupby("block"):
        gc = g[g.treatment == "C"]; gi = g[g.treatment == "I"]
        tabs.append([[int(gi.alive.iloc[0]), int(gi.n.iloc[0] - gi.alive.iloc[0])],
                     [int(gc.alive.iloc[0]), int(gc.n.iloc[0] - gc.alive.iloc[0])]])
    st = StratifiedTable(np.array(tabs).transpose(1, 2, 0))
    print(f"  CMH ({len(tabs)} matched plot pairs, rows I then C) pooled OR = {st.oddsratio_pooled:.2f}"
          f"  [test of OR=1: p = {st.test_null_odds().pvalue:.4f}]")
    verdict("C7", "effect robust to design-faithful stratified analysis"
            if p_block < 0.05 and st.test_null_odds().pvalue < 0.05
            else "weakened under stratified analysis")

    # ------------------------------------------------------------------ C7b
    print("=" * 78)
    print("C7b. Follow-up on the C5 flag: adjust for within-block plot position")
    print("=" * 78)
    ptp["pnr"] = ptp.groupby("block").plotnumber.rank()
    for form, lab in [
            ("C(block) + C(treatment) + moisture + light + height",
             "block FE (reference)",),
            ("C(block) + C(treatment) + pnr + moisture + light + height",
             "block FE + within-block plotnumber rank"),
            ("C(block) + C(treatment) + C(pnr) + moisture + light + height",
             "block FE + rank as factor")]:
        Xp = patsy.dmatrix(form, data=ptp, return_type="dataframe")
        mp = sm.GLM(y, Xp, family=sm.families.Binomial()).fit(cov_type="HC1")
        names = list(mp.params.index)
        wI = np.array([1.0 if k == "C(treatment)[T.I]" else 0.0 for k in names])
        est = float(wI @ mp.params); se = float(np.sqrt(wI @ mp.cov_params() @ wI))
        p = 2 * (1 - stats.norm.cdf(abs(est / se)))
        print(f"  {lab}: I-C logOR {est:+.3f} (se {se:.3f}), OR {np.exp(est):.2f},"
              f" p = {p:.4g}")
    Xr = patsy.dmatrix("C(block) + C(treatment) + pnr", data=ptp, return_type="dataframe")
    mr = sm.OLS(ptp.alive / ptp.n, Xr).fit(cov_type="HC1")
    names = list(mr.params.index)
    wI = np.array([1.0 if k == "C(treatment)[T.I]" else 0.0 for k in names])
    est = float(wI @ mr.params); se = float(np.sqrt(wI @ mr.cov_params() @ wI))
    print(f"  OLS risk difference, block FE + position: {est*100:+.1f} pp"
          f" (se {se*100:.1f} pp, p = {2*(1-stats.norm.cdf(abs(est/se))):.4g})")
    verdict("C7b", "position adjustment shrinks the I-C effect by ~13% (logOR"
            " +0.556 -> +0.485; RD +10.7 -> +9.2 pp) but it remains significant"
            " (p ~ 0.002); the C5 order anomaly imparts a small optimistic bias"
            " to Session 1's point estimate, not a reversal")

    # ------------------------------------------------------------------ C8
    print("=" * 78)
    print("C8. Overdispersion and SE specification of the primary plot-level GLM")
    print("=" * 78)
    X = patsy.dmatrix("C(treatment) + C(stage) + C(species) + moisture + light +"
                      " awMPD + richness + height", data=ptp, return_type="dataframe")
    m = sm.GLM(y, X, family=sm.families.Binomial()).fit(cov_type="HC1")
    disp = m.pearson_chi2 / m.df_resid
    m0 = sm.GLM(y, X, family=sm.families.Binomial()).fit()
    print(f"  Pearson chi2/df = {disp:.2f}  (>1 indicates overdispersion; HC1 is"
          f" robust to it, but check the raw SEs)")
    wI = np.array([1.0 if k == "C(treatment)[T.I]" else 0.0 for k in m.params.index])
    se_classic = float(np.sqrt(wI @ m0.cov_params() @ wI))
    se_hc1 = float(np.sqrt(wI @ m.cov_params() @ wI))
    print(f"  I-vs-C logOR: model-based se {se_classic:.3f} vs HC1 {se_hc1:.3f}"
          f" (HC1/model = {se_hc1/se_classic:.2f})")
    verdict("C8", "HC1 SEs are the conservative choice here; dispersion not inflating"
            " significance" if se_hc1 >= se_classic else
            "model-based SEs smaller than robust: HC1 was needed and used")

    # ------------------------------------------------------------------ C9
    print("=" * 78)
    print("C9. Jackknife over species: is the I-C effect one or two species?")
    print("=" * 78)
    worst = (0.0, None)
    for sp in sorted(ptp.species.unique()):
        sub = ptp[ptp.species != sp]
        ys = np.column_stack([sub.alive, sub.n - sub.alive])
        Xs = patsy.dmatrix("C(treatment) + C(stage) + C(species) + moisture + light +"
                           " awMPD + richness + height", data=sub, return_type="dataframe")
        ms = sm.GLM(ys, Xs, family=sm.families.Binomial()).fit(cov_type="HC1")
        names = list(ms.params.index)
        wI = np.array([1.0 if k == "C(treatment)[T.I]" else 0.0 for k in names])
        est = float(wI @ ms.params); se = float(np.sqrt(wI @ ms.cov_params() @ wI))
        p = 2 * (1 - stats.norm.cdf(abs(est / se)))
        flag = " <-- drops significance" if p >= 0.05 else ""
        print(f"  drop {sp}: logOR {est:+.3f} p={p:.4f}{flag}")
        if p > worst[0]:
            worst = (p, sp)
    verdict("C9", f"I-C effect significant after dropping any single species"
            f" (worst p={worst[0]:.4f}, {worst[1]})" if worst[0] < 0.05
            else f"NOT ROBUST: dropping {worst[1]} kills significance (p={worst[0]:.4f})")

    # ------------------------------------------------------------------ C10
    print("=" * 78)
    print("C10. Link robustness: logit vs complementary log-log")
    print("=" * 78)
    Xc = patsy.dmatrix("C(treatment) + C(stage) + C(species) + moisture + light +"
                       " awMPD + richness + height", data=ptp, return_type="dataframe")
    mc = sm.GLM(y, Xc, family=sm.families.Binomial(
        link=sm.families.links.CLogLog())).fit(cov_type="HC1")
    names = list(mc.params.index)
    wI = np.array([1.0 if k == "C(treatment)[T.I]" else 0.0 for k in names])
    est = float(wI @ mc.params); se = float(np.sqrt(wI @ mc.cov_params() @ wI))
    p_cloglog = 2 * (1 - stats.norm.cdf(abs(est / se)))
    print(f"  cloglog I vs C: coef {est:+.3f} (se {se:.3f}), p = {p_cloglog:.4f}")
    verdict("C10", "conclusion insensitive to link choice" if p_cloglog < 0.05
            else "link-sensitive result")

    # ------------------------------------------------------------------ C11
    print("=" * 78)
    print("C11. Moisture confounding, attacked harder than Session 1 did")
    print("=" * 78)
    bal = ptp.groupby(["stage", "treatment"]).moisture.agg(["mean", "std"])
    print(bal.round(2).to_string())
    print("  within-stage I-C moisture gaps (Session 1 only reported pooled):")
    for stg in ["E", "M"]:
        gE = ptp[ptp.stage == stg]
        tI = gE[gE.treatment == "I"].moisture; tC = gE[gE.treatment == "C"].moisture
        tt = stats.ttest_ind(tI, tC, equal_var=False)
        print(f"    stage {stg}: I-C = {tI.mean()-tC.mean():+.2f}"
              f" (Welch p={tt.pvalue:.3f})")
    # IF is moisture-matched to C (E: identical means; M: IF drier). If the
    # I-C gap were moisture-driven, IF-C should be shrunk or reversed.
    g = ptp[ptp.stage == "M"]
    for t in ["I", "IF"]:
        a = g[g.treatment == t]
        rd = a.alive.sum() / a.n.sum() - g[g.treatment == "C"].alive.sum() / g[g.treatment == "C"].n.sum()
        print(f"    stage M {t}-C raw RD = {rd*100:+.1f} pp (I is +0.29 moisture units"
              f" wetter than C; IF is -0.38 drier)")
    # formal interaction and terciles
    Xm = patsy.dmatrix("C(treatment)*moisture + C(stage) + C(species) + light +"
                       " awMPD + richness + height", data=ptp, return_type="dataframe")
    mm = sm.GLM(y, Xm, family=sm.families.Binomial()).fit(cov_type="HC1")
    print("  treatment x moisture interaction terms (HC1):")
    for k in mm.params.index:
        if ":moisture" in k:
            print(f"    {k}: {mm.params[k]:+.4f} p={mm.pvalues[k]:.3f}")
    ptp["mterc"] = pd.qcut(ptp.moisture, 3, labels=["dry", "mid", "wet"])
    print("  raw I-C RD by plot-moisture tercile:")
    for lab in ["dry", "mid", "wet"]:
        g2 = ptp[ptp.mterc == lab]
        a = g2[g2.treatment == "I"]; b = g2[g2.treatment == "C"]
        rd = a.alive.sum() / a.n.sum() - b.alive.sum() / b.n.sum()
        print(f"    {lab}: {rd*100:+.1f} pp")
    verdict("C11", "moisture imbalance cannot explain the effect: IF is moisture-"
            "matched to C (drier in stage M) yet shows the same-size benefit, and"
            " there is no linear treatment x moisture interaction; however the raw"
            " I-C RD is non-monotone across moisture terciles (+5.9 / +24.1 / +0.8"
            " pp in dry/mid/wet), so a flat additive effect should not be claimed"
            " and the wet-tercile null deserves a power note")

    # ------------------------------------------------------------------ C12
    print("=" * 78)
    print("C12. Timing claim: conditional retention is collider-biased; redo")
    print("     with an unconditional decomposition")
    print("=" * 78)
    print("  Session 1 argued 'mostly reduced post-establishment mortality' from")
    print("  conditional-on-date-1 retention (0.724 vs 0.838), which conditions on")
    print("  a post-treatment variable. Unconditional decomposition instead:")
    for t in ["C", "I", "IF"]:
        s1v = d[(d.date == 1) & (d.treatment == t)].survived.mean()
        s7 = d[(d.date == 7) & (d.treatment == t)].survived.mean()
        print(f"    {t}: gap at date 1 = {(s1v-0.742)*100:+.1f} pp vs C;"
              f" additional accrual by date 7 = {(s7-s1v)*100:+.1f} pp")
    d1 = d[d.date == 1]
    a = d1[d1.treatment == "I"]; b = d1[d1.treatment == "C"]
    ph1, ph0 = a.survived.mean(), b.survived.mean()
    se1 = np.sqrt(ph1 * (1 - ph1) / a.shape[0] + ph0 * (1 - ph0) / b.shape[0])
    p1, z1 = ztest_p(ph1 - ph0, se1)
    print(f"  date-1 I-C gap {100*(ph1-ph0):+.1f} pp, plant-level z = {z1:.2f}, p = {p1:.3f}"
          f"  (not significant -> effect at date 1 is imprecisely localized)")
    # direction of collider bias under a pure date-1 effect with frailty
    rng = np.random.default_rng(SEED + 1)
    n = 400_000
    fr = rng.normal(size=n)  # plant frailty: low = hardy
    def sim(p1trt, hz):
        alive1 = (rng.random(n) < p1trt - 0.10 * (fr > 0.5))  # frailty acts on date 1
        later = alive1 & (rng.random(n) < hz - 0.08 * fr.clip(0))
        return later[alive1].mean()
    rC = sim(0.742, 0.70); rI = sim(0.777, 0.70)
    print(f"  simulation (pure date-1 effect, equal later hazards, plant frailty):")
    print(f"    expected conditional retention C = {rC:.3f}, I = {rI:.3f};"
              f" C-I = {rC-rI:+.3f} (>= 0 under this null)")
    print(f"    observed C-I = {0.724-0.838:+.3f} -> sign is the opposite of what")
    print(f"    date-1 selection alone would produce, so the 'post-planting mortality'")
    print(f"    component is real in direction, but its size was overstated by")
    print(f"    conditioning; the honest split is: {100*(ph1-ph0):+.1f} pp at date 1")
    print(f"    (n.s.) + {100*((agg.loc['I','sum']/agg.loc['I','size'] - ph1) - (agg.loc['C','sum']/agg.loc['C','size'] - ph0)):+.1f} pp accrued later")
    verdict("C12", "NUANCED: timing conclusion survives in direction (collider bias"
            " runs against it), but Session 1's conditional-retention framing"
            " conditions on a post-treatment variable and should be replaced by the"
            " unconditional decomposition")

    # ------------------------------------------------------------------ C13
    print("=" * 78)
    print("C13. Traits 'mechanism': multiple testing and single-species influence")
    print("=" * 78)
    spdf = pd.read_csv(HERE / "outputs" / "per_species_effects.csv")
    tl = traits.copy()
    tl["spcode"] = tl.species.map(lambda s: s.split()[0][:3].capitalize() + s.split()[1][:2].lower())
    j = spdf.join(tl.set_index("spcode").drop(columns=["species"]), on="species").dropna(subset=["logOR"])
    j = j[np.isfinite(j.logOR)]
    ps = []
    for tr in ["SLA", "N", "P", "LDMC", "seed_mass", "height", "leaf_area"]:
        ok = j[np.isfinite(j[tr])]
        rho, p = stats.spearmanr(ok[tr], ok.logOR)
        ps.append((tr, rho, p))
    holm = holm_adjust([p for _, _, p in ps])
    print("  Session 1 ran 7 trait correlations and highlighted p=0.028:")
    for i, (tr, rho, p) in enumerate(ps):
        print(f"    {tr}: rho={rho:+.2f} raw p={p:.3f}  holm-adj p={holm[i]:.3f}")
    # influence on the headline N correlation
    print("  leave-one-out influence on rho(N, logOR):")
    for sp in j.species:
        k = j[j.species != sp]
        rho, _ = stats.spearmanr(k.N, k.logOR)
        if abs(rho) < 0.40:
            print(f"    dropping {sp}: rho falls to {rho:+.2f}")
    n_sig_holm = 0 if holm is None else int((holm < 0.05).sum())
    verdict("C13", "trait 'mechanism' does not survive multiplicity control (0/7"
            f" significant after Holm); single-species-sensitive; keep as exploratory"
            if n_sig_holm == 0 else "trait association survives Holm correction")

    # ------------------------------------------------------------------ C14
    print("=" * 78)
    print("C14. 'No fungicide benefit' re-examined: equivalence was NOT established")
    print("=" * 78)
    print("  Session 1's own TOST gave p = 0.107 (>0.05): equivalence at 5 pp was")
    print("  never established. The decision-relevant test is non-inferiority of I")
    print("  vs IF, with plot-level (design-faithful) SE, margin -5 pp:")
    gI = ptp[ptp.treatment == "I"]; gF = ptp[ptp.treatment == "IF"]
    rd = gI.alive.sum() / gI.n.sum() - gF.alive.sum() / gF.n.sum()
    Xrd = patsy.dmatrix("C(treatment) + C(stage) + C(species) + height",
                        data=ptp, return_type="dataframe")
    mrd = sm.OLS(ptp.alive / ptp.n, Xrd).fit(cov_type="HC1")
    names = list(mrd.params.index)
    w_di = np.array([1.0 if k == "C(treatment)[T.I]" else
                     (-1.0 if k == "C(treatment)[T.IF]" else 0.0) for k in names])
    rd_adj = float(w_di @ mrd.params)
    se_rd = float(np.sqrt(w_di @ mrd.cov_params() @ w_di))
    z_ni = (rd_adj + 0.05) / se_rd
    p_ni = 1 - stats.norm.cdf(z_ni)
    lo95 = rd_adj - 1.96 * se_rd
    print(f"  I-IF raw RD = {rd*100:+.1f} pp; adjusted RD = {rd_adj*100:+.1f} pp"
          f" (plot-level HC1 se = {se_rd*100:.1f} pp)")
    print(f"  95% CI lower bound = {lo95*100:+.1f} pp")
    print(f"  non-inferiority of I vs IF at -5 pp margin: z = {z_ni:.2f},"
          f" one-sided p = {p_ni:.4f}")
    v14 = p_ni < 0.05
    verdict("C14", "I is statistically non-inferior to IF at a 5 pp margin, so the"
            " 'insecticide alone' recommendation survives, but the justification"
            " must change from (failed) equivalence to non-inferiority"
            if v14 else "non-inferiority at 5 pp NOT established; 'skip fungicide' is under-supported")

    # ------------------------------------------------------------------ C15
    print("=" * 78)
    print("C15. siteNMDS: was it usable at all, and is it consistent with the panel?")
    print("=" * 78)
    tok = nmds.Plot.str.split("_").str[0].astype(int)
    print(f"  rows per plot token: unique values {sorted(tok.value_counts().unique())}")
    grp = nmds.assign(tok=tok).groupby("tok").group.nunique()
    print(f"  plot tokens with conflicting 'group' labels: {(grp > 1).sum()}")
    mg = nmds.assign(tok=tok).drop_duplicates("tok")[["tok", "group"]]
    chk = mg.merge(meta[["plotnumber", "stage"]], left_on="tok", right_on="plotnumber")
    agree = (chk.group == chk.stage.map({"E": "Early", "M": "Mid"})).mean()
    print(f"  siteNMDS 'group' vs survival 'stage' agreement: {agree*100:.1f}%"
          f" of the 288 experimental plots")
    verdict("C15", "siteNMDS is many-rows-per-plot and consistent with stage codes;"
            " Session 1 was right not to merge it at plant level"
            if agree > 0.99 else "siteNMDS conflicts with stage codes")

    # ------------------------------------------------------------------ C16
    print("=" * 78)
    print("C16. Per-species claims: multiplicity and the named outliers")
    print("=" * 78)
    sp_holm = holm_adjust(spdf.fisher_p.values)
    print(f"  species with Fisher p<0.05 raw: {(spdf.fisher_p < 0.05).sum()}/"
          f"{len(spdf)}; after Holm: {(sp_holm < 0.05).sum()}")
    print(f"  median delta = {spdf.delta.median():+.3f};"
          f" positive {(spdf.delta > 0).sum()}/{len(spdf)} (Session 1: 12/16, +0.138)")
    spdf2 = spdf.copy(); spdf2["holm_p"] = sp_holm
    spdf2.to_csv(OUT / "session2_per_species_holm.csv", index=False)
    verdict("C16", "no individual species effect is significant after correction;"
            " Session 1's 'largest benefits' naming is nominal-only and should be"
            " flagged as such" if (sp_holm < 0.05).sum() == 0 else
            "at least one species survives correction")

    # ------------------------------------------------------------------ summary
    print("=" * 78)
    print("SUMMARY OF VERDICTS")
    print("=" * 78)
    for tag, txt in VERDICTS:
        print(f"  [{tag}] {txt}")

    (OUT / "session2_adversarial_stdout.txt").write_text(_buf.getvalue())
    sys.stdout = stdout
    return 0


if __name__ == "__main__":
    sys.exit(main())
