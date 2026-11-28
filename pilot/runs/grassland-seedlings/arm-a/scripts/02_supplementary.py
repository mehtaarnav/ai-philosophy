#!/usr/bin/env python3
"""Session 1 supplementary checks."""
import pandas as pd, numpy as np
from pathlib import Path
from scipy import stats
IN = Path(__file__).resolve().parents[4] / "inputs" / "grassland-seedlings"
d = pd.read_csv(IN / "survival_data.csv"); d.columns=[c.strip() for c in d.columns]
fin = d[d.date==7]
pt = fin.groupby("plotnumber").agg(treatment=("treatment","first"), species=("species","first"),
    alive=("survived","sum"), n=("survived","size"), awMPD=("awMPD","first"), stage=("stage","first"))
# 1. Is awMPD a species proxy? within- vs between-species variance
gb = pt.groupby("species").awMPD
within = gb.var(ddof=1).mean()
means = gb.mean()
between = ((means - pt.awMPD.mean())**2).mean()
print("awMPD within-species var: %.1f, between-species var (of group means): %.1f" % (within, between))
print("between share:", between/(between+within))
# 2. awMPD vs survival within species (partial out species)
resid_y, resid_x = [], []
for sp, g in pt.groupby("species"):
    if len(g) < 6: continue
    ry = (g.alive/g.n) - (g.alive/g.n).mean(); rx = g.awMPD - g.awMPD.mean()
    resid_y.extend(ry); resid_x.extend(rx)
print("awMPD vs survival, within-species (residualized): rho=%.2f p=%.3g" %
      stats.spearmanr(resid_x, resid_y))
# 3. early vs late mortality: date1 and date1->7 conditional
d1 = d[d.date==1].groupby("treatment").survived.mean()
print("\ndate-1 survival:", d1.round(3).to_dict())
d17 = d[d.date>1].groupby(["treatment","date"]).survived.mean().unstack()
print("conditional (dates 2-7) survival:\n", d17.round(3))
# 4. insecticide effect on early mortality only? cumulative hazard style
for t in ["C","I","IF"]:
    g = d[d.treatment==t].groupby("date").survived.agg(["mean"])
    print(t, "date1:", round(g['mean'].iloc[0],3), "later attrition (2-7):",
          round((d[(d.treatment==t)&(d.date==7)].survived.mean()/d[(d.treatment==t)&(d.date==1)].survived.mean()),3))
# 5. Equivalence check I vs IF: TOST-style on risk difference with margin 5pp
gi = pt[pt.treatment=="I"]; gf = pt[pt.treatment=="IF"]
diff = gi.alive.sum()/gi.n.sum() - gf.alive.sum()/gf.n.sum()
se = np.sqrt(gi.alive.sum()/gi.n.sum()*(1-gi.alive.sum()/gi.n.sum())/gi.n.sum() +
             gf.alive.sum()/gf.n.sum()*(1-gf.alive.sum()/gf.n.sum())/gf.n.sum())
z_lo = (diff+0.05)/se; z_hi = (diff-0.05)/se
print("\nI-IF RD = %+.3f, TOST p(max of one-sided) = %.3f" % (diff, max(1-stats.norm.cdf(z_lo), stats.norm.cdf(z_hi))))
# 6. stage-specific treatment effects (plot-level RD)
for st in ["E","M"]:
    g = pt[pt.stage==st]
    for t in ["I","IF"]:
        a = g[g.treatment==t]; b = g[g.treatment=="C"]
        rd = a.alive.sum()/a.n.sum() - b.alive.sum()/b.n.sum()
        p = stats.chi2_contingency(np.array([[a.alive.sum(), a.n.sum()-a.alive.sum()],[b.alive.sum(), b.n.sum()-b.alive.sum()]]))[1]
        print(f"stage {st} {t}-C RD={rd*100:+.1f}pp p={p:.3f}")

# 7. Formal covariate balance by treatment (plot-level)
import statsmodels.api as sm, statsmodels.formula.api as smf
rich = pd.read_csv(IN / "plot_richness.csv")
pc = d.drop_duplicates("plotnumber").merge(rich, on="plotnumber")
print("\nBalance tests (plot level, treatment as predictor):")
for cov in ["moisture", "lightavailable", "awMPD", "richness", "heightinitial"]:
    mres = smf.ols(f"{cov} ~ C(treatment)", data=pc).fit()
    F = sm.stats.anova_lm(mres, typ=1).F.iloc[0]
    print(f"  {cov}: F={F:.2f} p={mres.f_pvalue:.3f}")
# 8. Treatment x richness interaction
pt2 = pt.merge(rich, on="plotnumber", suffixes=("", "_r"))
pt2["surv"] = pt2.alive / pt2.n
mi = smf.ols("surv ~ C(treatment)*richness + C(species) + C(stage)", data=pt2).fit(cov_type="HC1")
print("\nTreatment x richness interaction terms:")
for k in mi.params.index:
    if ":richness" in k:
        print(f"  {k}: {mi.params[k]:+.4f} p={mi.pvalues[k]:.3f}")
# 9. Headroom check: species baseline (C) survival vs leaf N
tc = pt[pt.treatment=="C"].groupby("species").apply(lambda g: g.alive.sum()/g.n.sum())
traits = pd.read_csv(IN / "species_traits_all.csv")
traits["spcode"] = traits.species.map(lambda s: s.split()[0][:3].capitalize()+s.split()[1][:2].lower())
j = pd.DataFrame({"base_surv": tc}).join(traits.set_index("spcode").drop(columns=["species"]))
rho, p = stats.spearmanr(j.base_surv, j.N)
print(f"\nSpecies baseline (C) survival vs leaf N: rho={rho:+.2f} p={p:.3f}")
rho2, p2 = stats.spearmanr(j.base_surv, j.SLA)
print(f"Species baseline (C) survival vs SLA: rho={rho2:+.2f} p={p2:.3f}")
# 10. siteNMDS quick use: native vs non-native cover? skip; check planted species cover in plots
nmds = pd.read_csv(IN / "siteNMDS.csv")
print("\nsiteNMDS rows:", len(nmds), "plots matched to plotnumber:", nmds.Plot.str.split("_").str[0].astype(int).isin(pt.index).sum())
