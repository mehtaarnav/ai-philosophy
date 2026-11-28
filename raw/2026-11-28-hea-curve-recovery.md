# The missing HEA rate data were in the upstream workbook

Independent replay of the [Materials Cloud archive](https://archive.materialscloud.org/records/8qm08-ty469), DOI `10.24435/materialscloud:s6-39`; [dataset paper](https://www.nature.com/articles/s41597-022-01368-5). Workbook `Fatigue database of High-entropy alloys.xlsx`, [download](https://archive.materialscloud.org/records/8qm08-ty469/files/Fatigue%20database%20of%20High-entropy%20alloys.xlsx?download=1), verified MD5 `ecfe43c30119dad048740d8103054e9a` against the [archive metadata](https://archive.materialscloud.org/records/1213/export/json) and SHA-256 `90d646790092af5981caed540ac97c65aae4f0f490f79ccc631db15dfa59d1f8`. The script pins the latter. The source workbook is not altered or republished.

## Recovery and controls

The paper's released summary CSV carries slopes and thresholds but not the rates. The upstream workbook has 28 FCGR records (`FCGR summary!A2:S29`) and 28 paired stress-intensity and crack-growth-rate series (`FCGR individual dataset!A1:DG113`). Fifteen workbook rows have both numeric threshold and slope, reproducing the paper's analysis counts and median values for the two groups (FCC 8, 4.8 and 3.155; mixed 6, 7 and 5.9); the other complete row is BCC. The workbook phase label for all six mixed rows is `FCC + BCC + undefined phase`, not the shorter paper/CSV label. The archived study citation and phase are still aliased in the complete-row comparisons; recovering the curves adds observable rate values, not a crossed study/phase design.

Compare all cross-group pairs in that complete subset at 293 K with equal load ratio \(R\). Keep only the intersection of their observed stress ranges, with no extrapolation; do not assume it is a shared Paris regime. Retain every positive numeric rate at a duplicated stress rather than choosing one arbitrarily. In log–log coordinates, interpolate the lower and upper endpoints of the duplicate-rate ranges. For each pair the ratio envelope is \([\text{mixed lower}/\text{FCC upper},\ \text{mixed upper}/\text{FCC lower}]\). The two log ratios are piecewise linear, so the extrema are attained at the union of observed stress knots within the overlap, including both endpoints. A strict witness below one even in the upper envelope and a strict witness above one even in the lower envelope guarantee a crossover for any such continuous interpolant consistent with the observed duplicate ranges. These are not confidence intervals; they do not bound arbitrary interpolation error or between-specimen variability.

## Executed results

Stress-intensity range \(K\) is in \(\mathrm{MPa}\sqrt{\mathrm m}\). Ratios below are mixed/FCC; rounding is for readability.

| Workbook IDs (FCC vs mixed) | \(R\) | Curve columns, FCC vs mixed | Observed overlap \(K\) | All ratio envelopes, min to max | Crossover witnesses |
|---|---:|---|---|---|---|
| 4 vs 13 | 0.1 | N:O vs AX:AY | 15.1306 to 20.2539 | 0.02264 to 0.09642 | No; upper bound stays below 1 in this overlap |
| 4 vs 16 | 0.1 | N:O vs BJ:BK | 13.3093 to 20.2539 | 0.002480 to 6.642 | At 13.8990 upper 0.002480; at 17.8954 lower 6.642 |
| 10 vs 15 | 0.7 | AL:AM vs BF:BG | 7.1245 to 8.7511 | 0.1240 to 3.609 | At 7.1245 upper 0.1926; at 8.7511 lower 3.609 |
| 10 vs 18 | 0.7 | AL:AM vs BR:BS | 5.0415 to 6.4768 | 0.01282 to 5.482 | At 5.0415 upper 0.03271; at 6.4768 lower 5.482 |

These are four selected record comparisons, not four independent experiments or evidence of a population proportion. FCC records 4 and 10 are 25 Hz disc specimens, while the four Seifi mixed records are 20 Hz bar specimens, with different compositions, studies and processing. Temperature and load ratio matching alone do not make specimens exchangeable. There is no identified phase effect, component-life ranking, or recommendation. In particular, a curve crossover does not establish a crossover in the Paris regime or a reversal for any specified physical component. Actual propagation life also requires a representative stress/crack-length path and comparable tests, as [ASTM E647](https://www.astm.org/e0647-24.html) explains.

## Research consequence

C15's nonidentification result is correct for the published *summary*, but the inference “therefore the rate evidence must now be measured” would be false for retrospective comparison of these particular reported curves. The evidence is absent at one layer and available at another. Tracing to the underlying data, rather than inventing a new schema or running a new physical experiment, changes what can be answered. Qualification as a decision-grade comparison remains a separate test. A robust scientific agent should distinguish missing from its working representation, recoverable from its evidence sources, and still unmeasured under the target conditions. This replay does not establish that an agent can discover those distinctions without direction; it is a concrete baseline for evaluating that claim.

Replay: `python experiments/hea_curve_recovery.py "/path/to/Fatigue database of High-entropy alloys.xlsx"` with `openpyxl`. The script prints counts, metadata, envelope extrema, and explicit witnesses. This audit was executed against the pinned original bytes.
