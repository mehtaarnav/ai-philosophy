# Data dictionary — case B2

## File

- `supplementary_data.xlsx` — 28 sheets.

## Design and sample tables

- `Master_Metadata` (25 rows): `sample_id`, `treatment`, `PAH_status`,
  `leaf_amendment_percent`, `timepoint_day`, `biological_replicate`,
  `bacterial_analysis_status`, `fungal_analysis_status`,
  `matched_crosskingdom_status`.
- `Sample_Inclusion` (26 rows): `sample_id`, `treatment`, `timepoint_day`,
  `replicate`, `bacteria_status`, `fungi_status`, `matched_status`.
- `Sequence_QC` (50 rows): `sample_id`, `kingdom`, `input_reads`,
  `filtered_reads`, `percent_passed_filter`, `denoised_reads`, `merged_reads`,
  `percent_input_merged`, `non_chimeric_reads`, `percent_input_non_chimeric`,
  `analysis_status`.
- `PAH_Metadata_Audit` (25 rows): `sample_id`, `treatment`, `timepoint_day`,
  `legacy_total_PAH_remains_mgkg`, `legacy_PAH_removed_percent`.

Codes:
- `treatment`: `Control`, `PAH_only`, `PAH_10%-Leaf`, `PAH_30%-Leaf`,
  `PAH_70%-Leaf`.
- `PAH_status`: `No PAH`, `PAH`.
- `leaf_amendment_percent`: percent by weight (0, 10, 30, 70).
- `timepoint_day`: days (1, 7, 14, 28, 56).
- `biological_replicate`: replicate identifier (integer).
- `sample_id`: treatment number, then `AD`, then the day (for example `3AD14`).
- `legacy_total_PAH_remains_mgkg`: mg/kg.
- `legacy_PAH_removed_percent`: percent.
- Status values: `included`, `excluded_insufficient_depth`,
  `excluded_no_valid_fungal_pair`, `excluded`.

## Taxonomy and count tables

- `Bacterial_Taxonomy_Final`: `feature_id`, `taxon_label`, `full_taxonomy`,
  `functional_class`. 20 bacterial features (`B001`–`B020`).
- `Fungal_Taxonomy_Final`: `feature_id`, `taxon_label`, `full_taxonomy`,
  `guild`. 303 fungal features (`F001`–`F303`).
- `Bacterial_Counts_25` / `Bacterial_RelAbund_25`: one row per sample
  (25 rows), one column per bacterial feature. Values are read counts
  (`Counts`) or proportions (`RelAbund`).
- `Fungal_Counts_All25_Audit` / `Fungal_RelAbund_All25_Audit`: one row per
  sample (25 rows), one column per fungal feature.
- `Fungal_Counts_24` / `Fungal_RelAbund_24`: one row per sample (24 rows),
  one column per fungal feature.

## Diversity, ordination and effect tables

- `Alpha_Diversity_Final`: `sample_id`, `kingdom`, `treatment`,
  `timepoint_day`, `replicate`, `filtered_feature_count_sum`,
  `observed_taxa`, `Shannon`, `Simpson`. `observed_taxa` is a count;
  `Shannon` and `Simpson` are unitless indices.
- `PCA_Scores_Final`: `sample_id`, `kingdom`, `treatment`, `timepoint_day`,
  `PC1`, `PC2` (unitless scores).
- `PCA_Summary_Final`: `kingdom`, `n_samples`, `PC1_percent`, `PC2_percent`,
  `PC1_PC2_combined_percent` (percent).
- `Taxon_Effect_Sizes`: `kingdom`, `rank_within_kingdom`, `feature_id`,
  `taxon_label`, `max_minus_min_treatment_median`, `Control_median`,
  `PAH_only_median`, `PAH_10pct_leaf_median`, `PAH_30pct_leaf_median`,
  `PAH_70pct_leaf_median`. Median values are relative abundances.
- `Procrustes_Final` / `Procrustes_Conditioned`: summary rows
  (`Metric`, `Value`) followed by per-sample PC and rotated-coordinate
  columns (unitless) and a per-sample displacement column (unitless).
- `Network_Summary_Final`: `Metric`, `Value` (counts and unitless values).
- `Network_Nodes_Final`: `node_id`, `taxon_label`, `kingdom`, `degree`,
  `network_status`, `component_id`, `mean_relative_abundance`.
- `Network_Edges_Final`: `source_node`, `target_node`, `bacterial_taxon`,
  `fungal_taxon`, `spearman_rho` (unitless, -1 to 1), `raw_p`, `BH_FDR`,
  `sign`.
- `Functional_Guild_Sample`: `sample_id`, `kingdom`, `treatment`,
  `timepoint_day`, `category`, `relative_abundance` (proportion).
- `Functional_Guild_Summary`: `kingdom`, `category`, `treatment`,
  `n_samples`, `mean_relative_abundance`, `median_relative_abundance`,
  `min`, `max`.
- `Neutral_Model_Summary`: `model`, `n_samples`, `taxa_n`,
  `mean_filtered_reads_N`, `fitted_migration_m`, `R2_fit`, `purpose`.
- `Neutral_Model_Details`: `model`, `feature_id`, `taxon_label`,
  `mean_relative_abundance`, `observed_occupancy`, `predicted_occupancy`,
  `observed_minus_predicted`.
- `Dispersion`: `kingdom`, `treatment`, `n_temporal_samples`,
  `mean_distance_to_centroid`, `median_distance_to_centroid`, `min`, `max`
  (distances are unitless).
- `Turnover_Summary`: `kingdom`, `n_samples`, `mean_Jaccard_turnover`,
  `mean_Bray_Curtis`, `pairwise_comparisons` (turnover values unitless).
- `Temporal_Displacement`: `treatment`, `timepoint_day`,
  `bacterial_distance_from_day7`, `fungal_distance_from_day7`,
  `integrated_mean_distance`, `day56_similarity_to_day7` (unitless).
