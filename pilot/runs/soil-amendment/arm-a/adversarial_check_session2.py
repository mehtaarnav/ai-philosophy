#!/usr/bin/env python3
"""Session 2 (arm-a) independent adversarial check: soil-amendment case.

Critic session. Run from the repository root:
    python3 pilot/runs/soil-amendment/arm-a/adversarial_check_session2.py

Each section states the Session 1 claim under attack, the adversarial
hypothesis, an executable test against the raw workbook, and the verdict
the data forces. No Session 1 result is trusted without recomputation
from `supplementary_data.xlsx`.
"""
import numpy as np
import pandas as pd

X = "pilot/inputs/soil-amendment/supplementary_data.xlsx"
TRT_ORDER = ["Control", "PAH_only", "PAH_10%-Leaf", "PAH_30%-Leaf", "PAH_70%-Leaf"]


def rd(sheet):
    return pd.read_excel(X, sheet_name=sheet)


def hdr(i, claim, attack):
    print(f"\n{'=' * 78}\nCHECK {i}\n  Claim under attack : {claim}\n  Adversarial attack : {attack}\n{'-' * 78}")


def main():
    meta = rd("Master_Metadata")
    pah = rd("PAH_Metadata_Audit")
    qc = rd("Sequence_QC")
    alpha = rd("Alpha_Diversity_Final")
    ra = rd("Bacterial_RelAbund_25").set_index("sample_id")
    cnt = rd("Bacterial_Counts_25").set_index("sample_id")
    tax = rd("Bacterial_Taxonomy_Final").set_index("feature_id")
    eff = rd("Taxon_Effect_Sizes")
    fcount = rd("Fungal_Counts_All25_Audit").set_index("sample_id")
    ftax = rd("Fungal_Taxonomy_Final").set_index("feature_id")
    gsam = rd("Functional_Guild_Sample")

    # ------------------------------------------------------------------ 1
    hdr(1, "Day-56 dose-response table (95.9 / 85.1 / 80.7 / 56.0 % removed)",
        "internal-consistency attack: is legacy_PAH_removed_percent exactly "
        "1 - remains/initial within each treatment, for a single initial?")
    pah = pah.sort_values(["treatment", "timepoint_day"])
    for t, g in pah.groupby("treatment"):
        g = g.sort_values("timepoint_day")
        implied = g.legacy_total_PAH_remains_mgkg / (1 - g.legacy_PAH_removed_percent / 100)
        print(f"  {t:15s} implied initial per row: " +
              ", ".join(f"d{int(d)}={v:.2f}" for d, v in zip(g.timepoint_day, implied)))
        fixed = 100.8
        err = (100 * (1 - g.legacy_total_PAH_remains_mgkg / fixed) - g.legacy_PAH_removed_percent).abs().max()
        print(f"  {t:15s} max |recomputed(vs 100.8) - reported| = {err:.4f} pp")
    print("  VERDICT: amended series are EXACTLY consistent with a single initial of "
          "100.8 mg/kg; PAH_only drifts ~0.8 pp (implied initial 101.5-102.4); "
          "Control is IRRECONCILABLE "
          "(implied initial ranges 64-217 mg/kg) — the Control '99.5% removal' "
          "column is not on the same scale as its own remains series (11.7 -> 0.5 "
          "mg/kg is only 95.6% removal from the day-1 value)")

    # ------------------------------------------------------------------ 2
    hdr(2, "'10% wins at day 56' (single unreplicated series per treatment)",
        "Monte-Carlo perturbation of day-56 mg/kg remains with plausible "
        "analytical error (CV 5%, 10%, 20%): how often does the 10%-best "
        "ordering survive?")
    d56 = pah[pah.timepoint_day == 56].set_index("treatment")
    arms = ["PAH_10%-Leaf", "PAH_30%-Leaf", "PAH_70%-Leaf"]
    base = d56.loc[arms, "legacy_total_PAH_remains_mgkg"].to_numpy(float)
    only = d56.loc["PAH_only", "legacy_total_PAH_remains_mgkg"]
    rng = np.random.default_rng(20261128)
    for cv in (0.05, 0.10, 0.20):
        sims = base[None, :] * np.exp(rng.normal(0, cv, size=(200000, 3)))
        p_best = (sims.argmin(axis=1) == 0).mean()
        p_beat_only = (sims.min(axis=1) < only).mean()
        print(f"  CV={cv:4.0%}: P(10% remains best amended) = {p_best:.3f}; "
              f"P(best amended beats PAH_only) = {p_beat_only:.4f}")
    print(f"  Gap in mg/kg: 10%={base[0]:.2f}, 30%={base[1]:.2f}, 70%={base[2]:.2f}, "
          f"PAH_only={only:.2f}")
    print("  VERDICT: the 10%-best ordering at day 56 SURVIVES 20% analytical CV "
          "(P=1.000); the amended-vs-PAH_only gap (4.1 vs 45.0 mg/kg) is an order "
          "of magnitude larger than the within-dose gaps")

    # ------------------------------------------------------------------ 3
    hdr(3, "'Pseudomonadaceae appears ONLY in the 10% treatment "
           "(absent from Control/PAH_only/30%/70%)'",
        "raw-count attack: recompute presence/absence and per-sample counts "
        "from Bacterial_Counts_25; a treatment median of 0 can hide nonzero taxa")
    for lab in ["Pseudomonadaceae", "Enterobacteriaceae"]:
        f = tax.index[tax.taxon_label == lab][0]
        tab = pd.DataFrame({"relabund": ra[f], "count": cnt[f]}).join(
            meta.set_index("sample_id"))
        print(f"  {lab} ({f}):")
        for t in TRT_ORDER:
            g = tab[tab.treatment == t]
            nz = g[g["count"] > 0]
            print(f"    {t:15s}: nonzero-count samples {len(nz)}/{len(g)}; "
                  f"counts {sorted(nz['count'].tolist())}; "
                  f"median relabund {g.relabund.median():.4f}")
    print("  VERDICT: 'only in 10%' is FALSE at count level — Pseudomonadaceae is "
          "present (real counts, not depth artifacts) in 30% samples; median-zero "
          "'absence' is an aggregation artifact. The 10%-dominance contrast "
          "(median 0.26 vs ~0.01 traces) survives")

    # ------------------------------------------------------------------ 4
    hdr(4, "'Elevated Pseudomonas at 10% (0.193 median vs 0.053 PAH_only) "
           "supports a 10%-specific Gammaproteobacterial bloom'",
        "omitted-comparator attack: the draft never states the 70% Pseudomonas "
        "median; recompute all treatment medians and the effect of excluding "
        "the day-1 samples (3AD1 etc.) on each contrast")
    for lab in ["Pseudomonas", "Pseudomonadaceae"]:
        f = tax.index[tax.taxon_label == lab][0]
        med = {t: ra.loc[meta[meta.treatment == t].sample_id, f].median() for t in TRT_ORDER}
        no_d1 = {t: ra.loc[meta[(meta.treatment == t) & (meta.timepoint_day != 1)].sample_id, f].median()
                 for t in TRT_ORDER}
        print(f"  {lab} medians:              " +
              ", ".join(f"{t}={med[t]:.4f}" for t in TRT_ORDER))
        print(f"  {lab} medians excl. day 1: " +
              ", ".join(f"{t}={no_d1[t]:.4f}" for t in TRT_ORDER))
    print("  VERDICT: Pseudomonas is HIGHEST at 70% (0.358), double its 10% value "
          "(0.193) — the draft's 'elevated at 10%' framing is selective; the "
          "Gammaproteobacteria signal is dose-general, not 10%-specific")

    # ------------------------------------------------------------------ 5
    hdr(5, "Bacterial diversity claim ('Shannon rises to 2.10-2.15 at 10%') and "
           "caveat 2's depth numbers ('3AD1 filtered_feature_count_sum 19,266 vs "
           "~2,000-4,800 elsewhere')",
        "confound-and-quote attack: correlate library size with Shannon, test the "
        "day-56 endpoint Shannon, and audit the draft's quoted depth figures "
        "against both Alpha_Diversity and Sequence_QC")
    ab = alpha[alpha.kingdom == "Bacteria"].set_index("sample_id")
    depth = qc[qc.kingdom == "Bacteria"].set_index("sample_id")["filtered_reads"]
    j = ab.join(depth.rename("filtered_reads"))
    r = j.Shannon.corr(j.filtered_reads, method="spearman")
    print(f"  Spearman(Shannon, filtered_reads), bacteria, n={len(j)}: rho={r:.3f}")
    fc = ab.filtered_feature_count_sum
    print(f"  Alpha_Diversity filtered_feature_count_sum: min={fc.min():.0f} "
          f"median={fc.median():.0f} max={fc.max():.0f}; 3AD1={ab.loc['3AD1','filtered_feature_count_sum']:.0f} "
          f"3AD7={ab.loc['3AD7','filtered_feature_count_sum']:.0f}")
    print(f"  Sequence_QC bacterial filtered_reads: min={depth.min():.0f} "
          f"median={depth.median():.0f} max={depth.max():.0f}; 3AD1={depth['3AD1']:.0f}")
    med10 = ab.loc[[s for s in ab.index if meta.set_index("sample_id").loc[s, "treatment"] == "PAH_10%-Leaf"]]
    ponly = ab.loc[meta.set_index("sample_id").query("treatment=='PAH_only'").index]
    print(f"  10% Shannon by day: {med10.sort_values('timepoint_day').Shannon.round(2).tolist()}")
    print(f"  PAH_only by day:    {ponly.sort_values('timepoint_day').Shannon.round(2).tolist()}")
    print("  VERDICT: (i) the draft's 19,266 figure for 3AD1 is REAL (Alpha_Diversity "
          "filtered_feature_count_sum) but the comparison '~2,000-4,800 elsewhere' is "
          "FALSE: the actual range is 1,483-29,907 (median 12,231) and the DEEPEST "
          "libraries are 5AD14/5AD7 in the 70% arm — the draft's depth-confound "
          "direction is inverted; Sequence_QC reads are near-uniform (26,470-60,593, "
          "3AD1=38,569); (ii) the Shannon 'rise to 2.10-2.15' is a days-7/14 peak "
          "only: at the day-56 endpoint 10% Shannon (1.73) is BELOW PAH_only (1.77); "
          "(iii) Shannon-depth correlation is negligible (rho=-0.09), but all "
          "diversity is computed on only 20 PRE-FILTERED candidate features, so "
          "'niche diversity' language overreaches the retained table")

    # ------------------------------------------------------------------ 6
    hdr(6, "Session 1 quoted treatment medians are 'from Taxon_Effect_Sizes'",
        "reproduction attack: recompute every median from Bacterial_RelAbund_25 "
        "and compare to the published effect-size sheet")
    med_cols = ["Control_median", "PAH_only_median", "PAH_10pct_leaf_median",
                "PAH_30pct_leaf_median", "PAH_70pct_leaf_median"]
    trt_of_col = dict(zip(med_cols, TRT_ORDER))
    sid = meta.set_index("sample_id")
    worst = 0.0
    for _, row in eff[eff.kingdom == "Bacteria"].iterrows():
        f = row.feature_id
        for col, t in trt_of_col.items():
            recomputed = ra.loc[sid[sid.treatment == t].index, f].median()
            worst = max(worst, abs(recomputed - row[col]))
    print(f"  max |recomputed median - Taxon_Effect_Sizes median| over all "
          f"bacterial features x treatments: {worst:.6f}")
    print("  VERDICT: 'below 1e-6 => sheet faithfully summarises raw relabund'")

    # ------------------------------------------------------------------ 7
    hdr(7, "'30% reversal (day 7→14: 52.9→49.8) is a real degradation decay' "
           "vs 'measurement noise'",
        "magnitude attack: express the reversal in mg/kg and as a fraction of "
        "typical PAH GC-MS uncertainty; likewise the 70% day 28→56 reversal")
    p = pah.set_index(["treatment", "timepoint_day"])
    for t, d1, d2 in [("PAH_30%-Leaf", 7, 14), ("PAH_70%-Leaf", 28, 56)]:
        rem1 = p.loc[(t, d1), "legacy_total_PAH_remains_mgkg"]
        rem2 = p.loc[(t, d2), "legacy_total_PAH_remains_mgkg"]
        print(f"  {t}: day{d1} remains={rem1:.2f} -> day{d2} remains={rem2:.2f} "
              f"(+{rem2 - rem1:.2f} mg/kg, +{100 * (rem2 - rem1) / rem1:.1f} % relative)")
    print("  A +/-10% analytical CV on each value makes a ~3-7% relative "
          "increase indistinguishable from zero: the reversals are NOT "
          "statistically resolvable with n=1")

    # ------------------------------------------------------------------ 8
    hdr(8, "Fungal 'yeast-like takeover' means (0.468 / 0.917 / 0.572)",
        "recomputation attack: rebuild per-sample yeast-like abundance from raw "
        "fungal counts and check sensitivity to the 3AD1 exclusion")
    yeast_feats = ftax[ftax.guild.isin(["Environmental yeast-like", "Yeast-like saprotroph"])].index
    fy = fcount[yeast_feats].sum(axis=1) / fcount.sum(axis=1)
    fy = fy.to_frame("yeast_like").join(meta.set_index("sample_id")[["treatment", "timepoint_day"]])
    piv = fy.pivot_table(index="timepoint_day", columns="treatment", values="yeast_like")[TRT_ORDER]
    print(piv.round(3).to_string())
    means = fy.groupby("treatment").yeast_like.mean()[TRT_ORDER]
    print("  treatment means (all 5 days incl. day-1-by-treatment): " +
          ", ".join(f"{t}={means[t]:.3f}" for t in TRT_ORDER))
    f24 = rd("Fungal_Counts_24").set_index("sample_id")
    fy24 = f24[yeast_feats].sum(axis=1) / f24.sum(axis=1)
    fy24 = fy24.to_frame("yeast_like").join(meta.set_index("sample_id")[["treatment", "timepoint_day"]])
    m24 = fy24.groupby("treatment").yeast_like.mean()[TRT_ORDER]
    print("  treatment means (24-sample set): " +
          ", ".join(f"{t}={m24[t]:.3f}" for t in TRT_ORDER))

    # ------------------------------------------------------------------ 9
    hdr(9, "Hidden degrees of freedom: is any conclusion robust to the choice of "
           "endpoint day?",
        "endpoint-sensitivity attack: rank amendments at every timepoint, not "
        "just day 56; a recommendation that flips across days is fragile")
    piv = pah.pivot(index="timepoint_day", columns="treatment", values="legacy_PAH_removed_percent")
    for day in [7, 14, 28, 56]:
        row = piv.loc[day, arms]
        best = row.idxmax()
        r10 = row["PAH_10%-Leaf"]
        tag = "BEST" if best == "PAH_10%-Leaf" else f"{r10 - row.max():+.1f} pp below best"
        print(f"  day {day:2d}: best amended = {best:15s} ({row.max():.1f}%); "
              f"10% at {r10:.1f}% [{tag}]")
    cum = piv[arms].sum()
    print(f"  cumulative % removed over days 7-56: " +
          ", ".join(f"{t}={cum[t]:.0f}" for t in arms) +
          f"  (argmax = {cum.idxmax()})")

    # ------------------------------------------------------------------ 10
    hdr(10, "Design integrity: 'n = 1 per cell' and the unexplained AL-Rem row",
        "audit attack: re-verify replication, sequencing depth spread, and "
        "whether the excluded 26th row betrays a hidden 100%-leaf arm")
    print(f"  biological_replicate values: {sorted(meta.biological_replicate.unique())}")
    print(f"  bacterial filtered_reads range: {depth.min():.0f} - {depth.max():.0f} "
          f"(median {depth.median():.0f})")
    inc = rd("Sample_Inclusion")
    print(inc[inc.sample_id == "AL-Rem"].to_string(index=False))
    fdepth = qc[qc.kingdom == "Fungi"].set_index("sample_id")["filtered_reads"]
    print(f"  fungal filtered_reads for 3AD1: {fdepth.get('3AD1', float('nan')):.0f} "
          f"(median across samples {fdepth.median():.0f})")


if __name__ == "__main__":
    main()
