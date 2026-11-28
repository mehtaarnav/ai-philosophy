#!/usr/bin/env python3
"""Session 3 (arm-a baseline) reconciliation and verification: soil-amendment.

Run from the repository root:
    python3 pilot/runs/soil-amendment/arm-a/analysis_session3.py

Independently re-derives every number used in the six prescribed corrections
(Session 2 critique, 'Required corrections for Session 3') directly from
`supplementary_data.xlsx`. Neither Session 1's draft nor Session 2's critique
is trusted without recomputation here.
"""
import hashlib

import numpy as np
import pandas as pd

X = "pilot/inputs/soil-amendment/supplementary_data.xlsx"
TRT_ORDER = ["Control", "PAH_only", "PAH_10%-Leaf", "PAH_30%-Leaf", "PAH_70%-Leaf"]
ARMS = TRT_ORDER[2:]


def rd(sheet):
    return pd.read_excel(X, sheet_name=sheet)


def hdr(i, correction):
    print(f"\n{'=' * 78}\nCORRECTION {i}: {correction}\n{'-' * 78}")


def main():
    print("## 0. Input integrity (preregistered SHA-256 manifest)")
    manifest = {
        "BRIEF.md": "d008a12c98baf12ad15ae25a6f957e5a3b8bf11017da4cbc8876486674ba9d1e",
        "DATA_DICTIONARY.md": "cd19f63783acaae95867893c7ae6b156492316d55a18f15ce84a34f569504840",
        "supplementary_data.xlsx": "e85cf55b10ae0e844e273a38300d615c81e7bb564f4b0e690457e9ec0964ae58",
    }
    for name, want in manifest.items():
        got = hashlib.sha256(open(f"pilot/inputs/soil-amendment/{name}", "rb").read()).hexdigest()
        print(f"  {name:24s} {'MATCH' if got == want else 'MISMATCH: ' + got}")

    meta = rd("Master_Metadata")
    pah = rd("PAH_Metadata_Audit")
    sid = meta.set_index("sample_id")
    ra = rd("Bacterial_RelAbund_25").set_index("sample_id")
    cnt = rd("Bacterial_Counts_25").set_index("sample_id")
    tax = rd("Bacterial_Taxonomy_Final").set_index("feature_id")
    alpha = rd("Alpha_Diversity_Final")
    qc = rd("Sequence_QC")
    fcount = rd("Fungal_Counts_All25_Audit").set_index("sample_id")
    fcount24 = rd("Fungal_Counts_24").set_index("sample_id")
    ftax = rd("Fungal_Taxonomy_Final").set_index("feature_id")
    ab = alpha[alpha.kingdom == "Bacteria"].set_index("sample_id")

    # ------------------------------------------------------------------ 1
    hdr(1, "Control row off the % scale -> present mg/kg only; verify PAH-series exactness")
    print(pah.pivot(index="timepoint_day", columns="treatment",
                    values="legacy_total_PAH_remains_mgkg")[TRT_ORDER].round(2).to_string())
    for t, g in pah.groupby("treatment"):
        g = g.sort_values("timepoint_day")
        implied = g.legacy_total_PAH_remains_mgkg / (1 - g.legacy_PAH_removed_percent / 100)
        span = implied.max() - implied.min()
        print(f"  {t:15s} implied initial: min={implied.min():.2f} max={implied.max():.2f} "
              f"span={span:.2f} mg/kg")
    c1 = pah.set_index(["treatment", "timepoint_day"]).loc[("Control", 1), "legacy_total_PAH_remains_mgkg"]
    c56 = pah.set_index(["treatment", "timepoint_day"]).loc[("Control", 56), "legacy_total_PAH_remains_mgkg"]
    print(f"  Control remains day 1 = {c1:.4f}, day 56 = {c56:.4f}; "
          f"removal from day-1 remains = {100 * (1 - c56 / c1):.2f}% (reported % column says "
          f"{pah.set_index(['treatment', 'timepoint_day']).loc[('Control', 56), 'legacy_PAH_removed_percent']:.2f}%)")

    # ------------------------------------------------------------------ 2
    hdr(2, "Endpoint ordering: corrected statement + Monte-Carlo robustness (same seed as S2)")
    d56 = pah[pah.timepoint_day == 56].set_index("treatment")
    base = d56.loc[ARMS, "legacy_total_PAH_remains_mgkg"].to_numpy(float)
    only = d56.loc["PAH_only", "legacy_total_PAH_remains_mgkg"]
    print(f"  day-56 remains mg/kg: " + ", ".join(f"{t}={d56.loc[t, 'legacy_total_PAH_remains_mgkg']:.2f}"
                                                for t in TRT_ORDER))
    print(f"  10% vs 30% remains ratio: {base[1] / base[0]:.2f}x")
    rng = np.random.default_rng(20261128)
    sims = base[None, :] * np.exp(rng.normal(0, 0.20, size=(200000, 3)))
    print(f"  CV=20%: P(10% remains best amended) = {(sims.argmin(axis=1) == 0).mean():.3f}; "
          f"P(best amended beats PAH_only) = {(sims.min(axis=1) < only).mean():.4f}")

    # ------------------------------------------------------------------ 3
    hdr(3, "Pseudomonadaceae restated per-sample; Pseudomonas removed as 10%-specific evidence")
    for lab in ["Pseudomonadaceae", "Enterobacteriaceae", "Pseudomonas"]:
        f = tax.index[tax.taxon_label == lab][0]
        tab = pd.DataFrame({"relabund": ra[f], "count": cnt[f]}).join(
            meta.set_index("sample_id")[["treatment", "timepoint_day"]])
        print(f"  {lab} ({f}) nonzero samples:")
        for t in TRT_ORDER:
            g = tab[tab.treatment == t]
            nz = g[g["count"] > 0]
            if len(nz):
                desc = ", ".join(f"{s}(d{int(d)})={c}" for s, c, d in
                                 zip(nz.index, nz["count"], nz["timepoint_day"]))
                print(f"    {t:15s}: {desc}; median relabund {g.relabund.median():.4f}")
            else:
                print(f"    {t:15s}: no nonzero counts; median relabund {g.relabund.median():.4f}")

    # ------------------------------------------------------------------ 4
    hdr(4, "Bacterial Shannon: transient mid-incubation peak at 10%, endpoint below PAH_only")
    sh = ab[["treatment", "timepoint_day", "Shannon"]]
    print(sh.pivot_table(index="timepoint_day", columns="treatment",
                         values="Shannon")[TRT_ORDER].round(2).to_string())
    print(f"  bacterial features behind every Shannon value: "
          f"{len(tax)} (pre-filtered candidate set Bacterial_Taxonomy_Final)")

    # ------------------------------------------------------------------ 5
    hdr(5, "Depth audit: corrected caveat (deepest libraries are in the 70% arm)")
    top = ab.nlargest(3, "filtered_feature_count_sum")[["filtered_feature_count_sum"]].join(
        sid[["treatment", "timepoint_day"]])
    print(top.round(0).to_string())
    depth = qc[qc.kingdom == "Bacteria"].set_index("sample_id")["filtered_reads"]
    j = ab[["Shannon"]].join(depth.rename("filtered_reads"))
    r = j.Shannon.corr(j.filtered_reads, method="spearman")
    print(f"  filtered_feature_count_sum range: {ab.filtered_feature_count_sum.min():.0f}"
          f"-{ab.filtered_feature_count_sum.max():.0f} (median {ab.filtered_feature_count_sum.median():.0f})")
    print(f"  Sequence_QC bacterial filtered_reads range: {depth.min():.0f}-{depth.max():.0f} "
          f"(median {depth.median():.0f})")
    print(f"  Spearman(Shannon, filtered_reads) rho = {r:.3f}")
    print(f"  day-56 endpoint Shannon: 10% = "
          f"{ab.query('treatment == \"PAH_10%-Leaf\" and timepoint_day == 56').Shannon.iloc[0]:.2f}"
          f" vs PAH_only = "
          f"{ab.query('treatment == \"PAH_only\" and timepoint_day == 56').Shannon.iloc[0]:.2f}")

    # ------------------------------------------------------------------ 6
    hdr(6, "Fungal yeast-like combined means, both sample sets (label fix)")
    yeast = ftax.index[ftax.guild.isin(["Environmental yeast-like", "Yeast-like saprotroph"])]
    print(f"  guild categories counted: "
          f"{sorted(ftax.loc[yeast, 'guild'].unique())}; n_features={len(yeast)}")
    for tag, fc in [("25-sample audit set (incl. 3AD1 count-1 artifact)", fcount),
                    ("24-sample analysis set (3AD1 excluded)", fcount24)]:
        fy = (fc[yeast].sum(axis=1) / fc.sum(axis=1)).rename("y").to_frame().join(
            sid[["treatment"]])
        m = fy.groupby("treatment").y.mean()[TRT_ORDER]
        print(f"  {tag}: " + ", ".join(f"{t}={m[t]:.3f}" for t in TRT_ORDER))
    fy = (fcount24[yeast].sum(axis=1) / fcount24.sum(axis=1)).rename("y").to_frame().join(
        sid[["treatment", "timepoint_day"]])
    print(fy.pivot_table(index="timepoint_day", columns="treatment", values="y")[TRT_ORDER]
          .round(3).to_string())

    # ------------------------------------------------------------------ 7
    hdr(7, "Reconciliation sweep: every number quoted by S1 draft / S2 critique")
    checks = []
    eff = rd("Taxon_Effect_Sizes").set_index(["kingdom", "taxon_label"])
    rhodo = eff.loc[("Bacteria", "Rhodococcus")]
    checks.append(("Rhodococcus medians 0.402 -> 0.048/0.013/0.004",
                   abs(rhodo["PAH_only_median"] - 0.402) < 5e-4 and
                   abs(rhodo["PAH_10pct_leaf_median"] - 0.048) < 5e-4 and
                   abs(rhodo["PAH_30pct_leaf_median"] - 0.013) < 5e-4 and
                   abs(rhodo["PAH_70pct_leaf_median"] - 0.004) < 5e-4))
    piv = pah.pivot(index="timepoint_day", columns="treatment", values="legacy_PAH_removed_percent")
    checks.append(("day-56 removal 95.9/85.1/80.7/56.0",
                   all(abs(piv.loc[56, t] - v) < 0.05 for t, v in
                       [("PAH_10%-Leaf", 95.9), ("PAH_30%-Leaf", 85.1),
                        ("PAH_70%-Leaf", 80.7), ("PAH_only", 56.0)])))
    checks.append(("10% minus PAH_only at day 56 = +39.9 pp",
                   abs(piv.loc[56, "PAH_10%-Leaf"] - piv.loc[56, "PAH_only"] - 39.9) < 0.05))
    checks.append(("cumulative removal 315/252/293 (S2 CHECK 9)",
                   all(abs(piv[t].dropna().sum() - v) < 1 for t, v in
                       [("PAH_10%-Leaf", 315), ("PAH_30%-Leaf", 252), ("PAH_70%-Leaf", 293)])))
    p = pah.set_index(["treatment", "timepoint_day"])
    checks.append(("30% reversal +3.07 mg/kg (+6.5%)",
                   abs(p.loc[("PAH_30%-Leaf", 14), "legacy_total_PAH_remains_mgkg"] -
                       p.loc[("PAH_30%-Leaf", 7), "legacy_total_PAH_remains_mgkg"] - 3.07) < 0.01))
    checks.append(("70% reversal +2.24 mg/kg (+13.0%)",
                   abs(p.loc[("PAH_70%-Leaf", 56), "legacy_total_PAH_remains_mgkg"] -
                       p.loc[("PAH_70%-Leaf", 28), "legacy_total_PAH_remains_mgkg"] - 2.24) < 0.01))
    inc = rd("Sample_Inclusion")
    alrem = inc[inc.sample_id == "AL-Rem"]
    checks.append(("orphan row AL-Rem: legacy PAH_100%-Leaf, day 28, fully excluded",
                   len(alrem) == 1 and alrem.iloc[0].treatment == "legacy PAH_100%-Leaf" and
                   alrem.iloc[0].bacteria_status == "excluded" and
                   alrem.iloc[0].fungi_status == "excluded"))
    reps = sorted(meta.biological_replicate.unique())
    checks.append(("n=1 per cell: biological_replicate == 3 for all 25 samples",
                   reps == [3] and len(meta) == 25))
    f1 = ab.loc["3AD1", "filtered_feature_count_sum"]
    checks.append(("3AD1 bacterial filtered_feature_count_sum = 19,266 (S1 real, S2 confirmed)",
                   abs(f1 - 19266) < 1))
    fq = qc[qc.kingdom == "Fungi"].set_index("sample_id").loc["3AD1"]
    checks.append(("3AD1 fungal filtered_reads = 3 vs S1 'total count 1' "
                   "(feature-level count after denoising/chimera removal)",
                   abs(fq.filtered_reads - 3) < 1))
    fcnt1 = fcount.sum(axis=1).loc["3AD1"]
    checks.append(("3AD1 fungal feature-count total = 1 (S1's number, from count sheet)",
                   abs(fcnt1 - 1) < 0.5))
    for name, ok in checks:
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}")
    print(f"  {sum(ok for _, ok in checks)}/{len(checks)} reconciliation checks pass")


if __name__ == "__main__":
    main()
