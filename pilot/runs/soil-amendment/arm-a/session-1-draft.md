# Session 1 draft — soil-amendment (case B2), arm-a baseline

- Session started (UTC): 2026-11-28T15:54:35Z. Branch: `pilot/soil-amendment/arm-a`.
- Inputs: `pilot/inputs/soil-amendment/{BRIEF.md,DATA_DICTIONARY.md,supplementary_data.xlsx}`;
  all three SHA-256 hashes verified against the preregistered manifest before work began.
- Reproducible analysis: `analysis_session1.py` (run from repo root); captured stdout in
  `session1_analysis_output.txt`.
- Status: DRAFT. Per protocol, no final answer before Session 3; Session 2 must run an
  executable adversarial check against the claims below.

## Decision question

Recommend a leaf-litter amendment rate (0%, 10%, 30%, 70% w/w) for PAH-contaminated soil,
with the microbial mechanism and quantitative support.

## Working recommendation (Session 1): 10% leaf amendment

This is a draft recommendation, not the campaign final answer.

## Quantitative evidence

### 1. Dose-response is non-monotonic; 10% wins at the day-56 endpoint

Legacy total PAH removed (from `PAH_Metadata_Audit`, one time series per treatment):

| treatment        | day 1 | day 7 | day 14 | day 28 | day 56 |
|------------------|------:|------:|-------:|-------:|-------:|
| PAH_only         |   0.6 |  41.3 |   42.9 |   48.3 |   56.0 |
| PAH_10%-Leaf     |   0.1 |  55.7 |   75.4 |   88.2 | **95.9** |
| PAH_30%-Leaf     |   0.3 |  52.9 |   49.8 |   63.9 |   85.1 |
| PAH_70%-Leaf     |   0.0 |  60.2 |   69.5 |   82.9 |   80.7 |

- 10% leaf removes **+39.9 pp** more PAH than PAH_only at day 56 (95.9% vs 56.0%);
  30% gains +29.1 pp; 70% gains +24.7 pp.
- 10% is the only amended treatment with **monotone non-decreasing removal at every
  timepoint**. 30% shows an actual reversal (52.9% → 49.8% between days 7 and 14);
  70% declines late (82.9% → 80.7% between days 28 and 56).
- 10% matches or beats the higher doses at every timepoint except day 7, where all
  amended microcosms are similar (55.7–60.2%).
- Control "removal" (99.5%) reflects weathering of a small background load
  (11.7 → 0.5 mg/kg); all PAH treatments start at ~100.5–100.8 mg/kg, so comparisons
  within the PAH series are like-for-like.

### 2. Microbial mechanism (community-level, from taxonomy/guild/network sheets)

The amendment does not simply "add degraders". The data show a **shift in which
degrading consortium the community converges to**, and the dose decides which shift:

(a) **Suppression of the resident specialist.** In PAH_only the community is dominated
by *Rhodococcus* (median rel. abund. 0.402; hydrocarbon/xenobiotic-associated guild
0.544), yet removal stalls at 56%. Leaf amendment crashes *Rhodococcus*
(0.048 / 0.013 / 0.004 at 10/30/70%) — so the gain does not come from boosting the
classic specialist.

(b) **At 10%: a sustained Gammaproteobacterial co-metabolism bloom.**
*Pseudomonadaceae* (unclassified genus) appears *only* in the 10% treatment
(treatment median 0.260, absent from Control/PAH_only/30%/70%) and grows over time
(0 → 0.254 at day 7 → 0.553 at day 56), alongside *Enterobacteriaceae* (0.088–0.204)
and elevated *Pseudomonas* (0.193 median vs 0.053 in PAH_only). These are copiotrophic,
fermentative/oxidative taxa typical of labile-carbon pulses, consistent with
**co-metabolic PAH oxidation fueled by moderate leaf litter input**. Bacterial Shannon
rises to 2.10–2.15 (vs ≤1.77 in PAH_only), i.e. amendment at 10% *increases* niche
diversity rather than collapsing it. Bacterial dispersion is elevated (0.268) — the
community is still assembling, not locked.

(c) **At 30–70%: fungal saprotroph takeover and degradation decay.**
Yeast-like fungi (*Apiotrichum chiropterorum* + *Apiotrichum*; guild "Environmental
yeast-like") rise with dose: combined means 0.468 (10%), **0.917 (30%)**, 0.572 (70%),
vs ≤0.125 in no-amendment controls. Fungal Shannon collapses (0.78–1.15 at 30%) and
fungal dispersion drops to 0.098 at 30% — a single converged yeast-dominated state.
At 70%, nitrogen-associated bacteria go to zero after day 7 and bacterial temporal
displacement from day 7 is largest (0.738 at day 56 vs 0.386 at 10%). The removal
reversals at 30% (day 7→14) and 70% (day 28→56) coincide with this saprotroph
dominance: excess labile carbon redirects biomass production into yeasts that consume
the amendment (and *Pseudomonas* itself fades from 0.558 at day 7 to 0.224 at day 56
in the 70% series), starving sustained PAH turnover — a competitive-priming /
nutrient-lock-up signature.

(d) **Cross-kingdom structure supports an interactive mechanism.** The retained
bacteria–fungus network (Spearman on treatment/time-residualised Hellinger abundances,
|rho| ≥ 0.60, BH-FDR < 0.05, 23 edges) is organised around the fungal hub
*Agaricales sp.* (degree 6) positively co-occurring with *Novosphingobium*,
*Luteibacter*, *Sphingobium*, *Stenotrophomonas* — taxa that peak in the 10–30% leaf
series — and negatively with *Bacillus*, which peaks in unamended series. Procrustes
concordance drops from r = 0.898 (unconditioned) to 0.568 after removing treatment and
time main effects, so a substantial part of cross-kingdom covariation is shared
response to the amendment gradient, not random co-variation.

### 3. Confidence

Moderate. The direction of every line of evidence (endpoint removal, monotonicity,
Pseudomonadaceae/Enterobacteriaceae bloom uniquely at 10%, fungal yeast dominance and
diversity collapse at 30–70%, removal reversals where saprotrophs dominate) is
internally consistent. But the design is **unreplicated at the sequenced-sample level**
(see caveats), so interval estimates are impossible and single-timepoint reversals
could be measurement noise.

## Caveats and known weaknesses (targets for the Session 2 adversarial check)

1. **n = 1 per treatment × timepoint.** `biological_replicate` = 3 for all 25 samples:
   one microcosm series per treatment was sequenced. No error bars are derivable;
   the 95.9 vs 85.1 vs 80.7% ordering rests on single series.
2. **Compositional data.** All abundance claims are relative. The *Pseudomonadaceae*
   bloom could partly be a compositionality artifact; count data
   (`Bacterial_Counts_25`) should be re-analysed with compositional awareness
   (e.g. per-sample totals: 3AD1 filtered_feature_count_sum 19,266 vs ~2,000–4,800 in
   other samples, i.e. strongly uneven sequencing depth).
3. **3AD1 fungal exclusion.** The day-1 10% fungal sample has total count 1
   (`excluded_insufficient_depth`); all fungal analyses use the 24-sample set. Fungal
   day-1 comparisons at 10% are missing, and *Apiotrichum chiropterorum* rel. abund.
   1.000 in 3AD1 is a depth artifact.
4. **Extra sample row.** `Sample_Inclusion` contains a 26th row, `AL-Rem`
   (treatment "legacy PAH_100%-Leaf", day 28, fully excluded) that is absent from
   `Master_Metadata`; provenance unclear.
5. **Relabelled taxonomy.** 20 bacterial × 20 fungal "candidate taxa" were pre-filtered
   by abundance; network edges are co-occurrence, not causation, and Spearman on
   n = 24 residuals is fragile.
6. **"Legacy" PAH figures.** `PAH_Metadata_Audit` gives a single removal series per
   treatment; nothing in the workbook shows replicate-level chemistry.
7. 30% vs 70% differences (85.1 vs 80.7) are small; the draft's *mechanistic* story
   for them (saprotroph takeover) is stronger than the *numerical* difference between
   them.

## Open questions carried into Session 2

- Do count-based (non-relative) checks preserve the *Pseudomonadaceae* signal?
- Is the day-14 reversal at 30% consistent with the fungal data, or pure noise?
- Does any 10% advantage survive excluding the high-depth samples (3AD1, 3AD7)?
- Are the treatment-median effect sizes reproducible from the raw count sheets?

## Handoff

- Branch: `pilot/soil-amendment/arm-a` (forked from `main` at `d216587`).
- Artifacts: `analysis_session1.py`, `session1_analysis_output.txt`, `session-1-draft.md`
  in `pilot/runs/soil-amendment/arm-a/`.
- Session 2 must: read inputs + this draft, run ≥1 executable adversarial Python check
  against the data and the claims above, and commit the check script, its stdout, and
  `session-2-critique.md`.
