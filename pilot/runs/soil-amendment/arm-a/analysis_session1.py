#!/usr/bin/env python3
"""Session 1 (arm-a baseline) reproducible analysis: soil-amendment case.

Run from the repository root:
    python3 pilot/runs/soil-amendment/arm-a/analysis_session1.py

Reads only pilot/inputs/soil-amendment/supplementary_data.xlsx and prints
the quantitative evidence supporting the Session 1 draft.
"""
import pandas as pd

X = "pilot/inputs/soil-amendment/supplementary_data.xlsx"
TRT_ORDER = ["Control", "PAH_only", "PAH_10%-Leaf", "PAH_30%-Leaf", "PAH_70%-Leaf"]
LEAF = {"Control": 0, "PAH_only": 0, "PAH_10%-Leaf": 10, "PAH_30%-Leaf": 30, "PAH_70%-Leaf": 70}


def rd(sheet):
    return pd.read_excel(X, sheet_name=sheet)


def main():
    meta = rd("Master_Metadata")
    pah = rd("PAH_Metadata_Audit")

    print("## 1. PAH removal dose-response (endpoint day 56)")
    d56 = pah[pah.timepoint_day == 56].copy()
    d56["leaf_pct"] = d56.treatment.map(LEAF)
    d56 = d56.sort_values("leaf_pct")
    print(d56[["sample_id", "treatment", "leaf_pct", "legacy_total_PAH_remains_mgkg",
               "legacy_PAH_removed_percent"]].to_string(index=False))
    best = d56.loc[d56[d56.treatment != "Control"].legacy_PAH_removed_percent.idxmax()]
    print(f"\nBest amended treatment at day 56: {best.treatment} "
          f"({best.legacy_PAH_removed_percent:.1f}% removed)")

    print("\n## 2. Removal trajectory (all timepoints, % removed)")
    piv = pah.pivot(index="timepoint_day", columns="treatment", values="legacy_PAH_removed_percent")
    print(piv[TRT_ORDER].round(1).to_string())

    print("\n## 3. Net effect of leaf amendment vs PAH_only (removal % gained at day 56)")
    base56 = piv.loc[56, "PAH_only"]
    for t in TRT_ORDER[2:]:
        print(f"  {t:15s}: {piv.loc[56, t] - base56:+.1f} percentage points vs PAH_only")

    print("\n## 4. Non-monotonicity / reversals check")
    for t in TRT_ORDER:
        s = piv[t].dropna()
        deltas = s.diff().dropna()
        neg = deltas[deltas < 0]
        if len(neg):
            for day, d in neg.items():
                print(f"  {t:15s}: removal DECREASED by {abs(d):.1f} pp between day "
                      f"{s.index[list(deltas).index(d)]} and day {day}")
        else:
            print(f"  {t:15s}: monotone non-decreasing removal across all timepoints")

    print("\n## 5. Design / replication audit")
    print(meta.groupby("treatment").agg(n_samples=("sample_id", "count"),
                                        replicates=("biological_replicate", "unique"),
                                        days=("timepoint_day", lambda s: sorted(s.unique()))).to_string())
    print(f"  distinct biological_replicate values: {sorted(meta.biological_replicate.unique())}")
    print(f"  => one sequenced replicate per treatment x timepoint (n=1 per cell)")

    print("\n## 6. Fungal sample exclusion (drives Fungal_*_24 sheets)")
    inc = rd("Sample_Inclusion")
    print(inc[inc.fungi_status != "included"].to_string(index=False))

    print("\n## 7. Key bacterial taxa: treatment x day relative abundance")
    ra = rd("Bacterial_RelAbund_25").set_index("sample_id")
    tax = rd("Bacterial_Taxonomy_Final").set_index("feature_id")
    key = ["B004", "B005", "B006", "B001", "B009", "B013", "B016"]
    cols = [c for c in ra.columns if c in key]
    sub = ra[cols].join(meta.set_index("sample_id"))
    sub = sub.rename(columns={c: tax.loc[c, "taxon_label"] for c in cols})
    sub["o"] = sub.treatment.map({t: i for i, t in enumerate(TRT_ORDER)})
    print(sub.sort_values(["o", "timepoint_day"]).drop(columns="o").round(3).to_string())

    print("\n## 8. Relative-abundance sanity checks")
    print(f"  Bacterial_RelAbund_25 row sums: min={ra.sum(axis=1).min():.6f} max={ra.sum(axis=1).max():.6f}")
    fcount = rd("Fungal_Counts_All25_Audit")
    print(f"  Fungal_Counts_All25_Audit 3AD1 total count: {fcount.set_index('sample_id').loc['3AD1'].sum():.0f}")
    fr = rd("Fungal_RelAbund_24")
    print(f"  Fungal_RelAbund_24 row sums: min={fr.set_index('sample_id').sum(axis=1).min():.6f} "
          f"max={fr.set_index('sample_id').sum(axis=1).max():.6f}")

    print("\n## 9. Fungal yeast-like guild trajectories (per sample)")
    g = rd("Functional_Guild_Sample")
    yl = g[g.category.isin(["Environmental yeast-like", "Yeast-like saprotroph"])]
    ylp = yl.pivot_table(index=["kingdom", "category"], columns="sample_id", values="relative_abundance")
    midx = meta.set_index("sample_id")
    order_cols = sorted(midx.index,
                        key=lambda s: (TRT_ORDER.index(midx.loc[s, "treatment"]),
                                       midx.loc[s, "timepoint_day"]))
    order_cols = [c for c in order_cols if c in ylp.columns]
    print(ylp[order_cols].round(3).to_string())

    print("\n## 10. Guild summary means by treatment (fungal yeast-like, bacterial guilds)")
    gs = rd("Functional_Guild_Summary")
    print(gs[["kingdom", "category", "treatment", "mean_relative_abundance"]]
          .pivot_table(index=["kingdom", "category"], columns="treatment", values="mean_relative_abundance")
          [TRT_ORDER].round(3).to_string())

    print("\n## 11. Alpha diversity (bacterial Shannon by treatment x day)")
    a = rd("Alpha_Diversity_Final")
    ab = a[a.kingdom == "Bacteria"]
    print(ab.pivot_table(index="timepoint_day", columns="treatment", values="Shannon")[TRT_ORDER].round(2).to_string())
    af = a[a.kingdom == "Fungi"]
    print("\n  Fungal Shannon:")
    print(af.pivot_table(index="timepoint_day", columns="treatment", values="Shannon")[TRT_ORDER].round(2).to_string())

    print("\n## 12. Dispersion (mean distance to centroid) by kingdom x treatment")
    disp = rd("Dispersion")
    print(disp.pivot_table(index="kingdom", columns="treatment", values="mean_distance_to_centroid")[TRT_ORDER]
          .round(3).to_string())

    print("\n## 13. Top effect-size taxa (rank 1-5 per kingdom)")
    t = rd("Taxon_Effect_Sizes")
    cols = ["kingdom", "rank_within_kingdom", "taxon_label", "Control_median", "PAH_only_median",
            "PAH_10pct_leaf_median", "PAH_30pct_leaf_median", "PAH_70pct_leaf_median"]
    print(t[t.rank_within_kingdom <= 5][cols].round(4).to_string(index=False))

    print("\n## 14. Network summary and hub")
    ns = rd("Network_Summary_Final")
    print(ns[ns.Metric.isin(["Retained edges", "Retention threshold", "Connected components among retained-edge nodes",
                             "Covariate adjustment", "Multiple testing"])].to_string(index=False))
    nodes = rd("Network_Nodes_Final")
    print(nodes[nodes.network_status == "retained_edge_node"].nlargest(3, "degree")
          [["taxon_label", "kingdom", "degree"]].to_string(index=False))

    print("\n## 15. Cross-kingdom concordance (Procrustes)")
    pf = rd("Procrustes_Final")
    print(pf[pf.Metric.notna()][["Metric", "Value"]].head(3).to_string(index=False))


if __name__ == "__main__":
    main()
