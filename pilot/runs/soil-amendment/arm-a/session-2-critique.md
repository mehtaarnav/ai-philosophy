# Session 2 critique — soil-amendment (case B2), arm-a baseline

- Session started (UTC): 2026-11-28T16:03Z. Branch: `pilot/soil-amendment/arm-a`.
  Session 2 is an independent critic session; it did not reuse Session 1's
  session context, only its committed artifacts and the staged inputs.
- Inputs re-verified before work: all three files in
  `pilot/inputs/soil-amendment/` hash-match the preregistered SHA-256
  manifest (BRIEF `d008a12c…`, DATA_DICTIONARY `cd19f637…`,
  supplementary_data `e85cf55b…`).
- Adversarial checks: `adversarial_check_session2.py` (run from repo root),
  captured stdout in `session2_adversarial_output.txt`. 10 executable checks,
  all recomputed from the raw workbook, never from Session 1's summary tables.

## Verdict summary

| # | Session 1 claim | Adversarial result |
|---|-----------------|--------------------|
| 1 | Day-56 dose-response numbers (95.9/85.1/80.7/56.0) | **SURVIVES for amended arms** — exactly reproducible (initial 100.8 mg/kg); Control column found internally inconsistent |
| 2 | "10% wins at day 56" despite n=1 | **SURVIVES** — 10%-best ordering holds with P=1.000 under 20% analytical CV; amended-vs-PAH_only gap is an order of magnitude larger than within-dose gaps |
| 3 | "Pseudomonadaceae appears ONLY in the 10% treatment" | **FALSIFIED as stated** — real nonzero counts in 30% (130, 242 reads); median-zero "absence" is an aggregation artifact. The dominance contrast (0.26 vs ~0.01) survives |
| 4 | "Elevated Pseudomonas at 10%" as 10%-specific evidence | **SELECTIVE QUOTING** — Pseudomonas median is highest at 70% (0.358), double the 10% value (0.193); the Gammaproteobacteria signal is dose-general, not 10%-specific |
| 5 | "Bacterial Shannon rises to 2.10–2.15" (niche diversification) | **CHERRY-PICKED TIMEPOINT** — days-7/14 peak only; at the day-56 endpoint 10% Shannon (1.73) is *below* PAH_only (1.77). Also computed on only 20 pre-filtered candidate features |
| 6 | Caveat 2's depth-confound numbers ("19,266 vs ~2,000–4,800 elsewhere") | **HALF WRONG AND DIRECTION-INVERTED** — 19,266 is real (3AD1 filtered_feature_count_sum) but the true range is 1,483–29,907 and the deepest libraries are 5AD14/5AD7 in the **70% arm**; Sequence_QC read counts are near-uniform |
| 7 | Taxon_Effect_Sizes medians faithfully summarise raw data | **CONFIRMED** — max recomputation error 0.000000 across all bacterial features × treatments |
| 8 | 30%/70% removal reversals are real "degradation decay" | **NOT RESOLVABLE** — reversals are +6.5% and +13.0% relative in mg/kg; within plausible analytical CV at n=1; the mechanistic story built on them is unsupported as stated |
| 9 | Fungal yeast-like means 0.468/0.917/0.572 | **REPRODUCED WITH A LABELING ERROR** — 0.468 is "Environmental yeast-like" alone; combined with "Yeast-like saprotroph" it is 0.478 (24-sample) / 0.582 (with the 3AD1 count-1 artifact). 30%/70% combined values are 0.960/0.703, higher than the draft's single-category quotes |
| 10 | Endpoint framing (day 56 only) | **STRENGTHENED ON RE-EXAMINATION** — 10% is also best at days 14 and 28 and highest cumulatively (315 vs 293 vs 252 percentage-point-days); only day 7 favours 70% |

## Detailed findings

### F1. The workbook's Control column is internally inconsistent (new data-integrity finding)

For each PAH-amended series, `legacy_PAH_removed_percent` is *exactly*
`1 − remains/100.8` at every timepoint (residual 0.0000 pp). For `PAH_only`
the implied initial drifts from 101.45 to 102.38 mg/kg (≤0.8 pp). For
`Control`, no single initial reconciles the two columns: the implied initial
per row is 100.80, 73.54, 64.18, 217.00, 100.80 across days 1→56. The draft's
Control row ("99.5% removal = weathering of a small 11.7 → 0.5 mg/kg
background") mixes scales: 0.51875/11.7 is 95.6% removal, not 99.5%. The
draft's instinct that Control should not be numerically compared with the PAH
series is right, but for a stronger reason than it gave: the Control
percentage column is not derivable from its own remains column at all.
Consequence: Session 3 should drop the Control row from the dose-response
table or present it in mg/kg only. The recommendation is unaffected (it rests
on the PAH-series contrast, which is exact).

### F2. The core endpoint claim is more robust than the draft dared claim

Session 1's confidence was capped by n=1. The Monte-Carlo attack (200,000
draws per CV level, lognormal multiplicative error on day-56 mg/kg remains)
shows the 10%-best ordering survives 20% analytical CV with probability
1.000, because the gap is in remains mass (4.14 vs 15.02 vs 19.44 vs
45.03 mg/kg), a 3.6× ratio between 10% and 30%. Session 3 can state the
endpoint ordering with materially higher confidence than the draft's
"moderate", *for the endpoint and the sampled microcosms* — the irreducible
caveat remains that this is one microcosm series per treatment, so it
licenses no statement about between-microcosm variance.

### F3. The mechanistic narrative contains specific factual errors

Three claims fail recomputation from raw counts:

1. **"Pseudomonadaceae appears only in the 10% treatment"** — false. B005 has
   real nonzero counts in 4AD28/4AD56 (130 and 242 reads, ~1.1% relative).
   The treatment median of 0.000 for 30% hides them. Correct statement: the
   sustained, high-abundance Pseudomonadaceae population (3,574–6,638 reads;
   median 0.26, rising to 0.55 by day 56) is unique to 10%; traces at 30% are
   20× smaller and transient.
2. **"Elevated Pseudomonas at 10%"** — true vs PAH_only but misleading by
   omission: the 70% median (0.358; 0.382 excluding day 1) is double the 10%
   value. Pseudomonas response is monotone-ish in dose, not 10%-specific, so
   it cannot be used as part of the argument for 10% over other doses.
3. **"Bacterial Shannon rises to 2.10–2.15"** — this is the days-7/14 peak
   only. The draft recommends on the day-56 endpoint, where 10% Shannon
   (1.73) is below PAH_only (1.77). The "increases niche diversity" claim
   should be restated as transient mid-incubation diversification. Deeper
   problem: every bacterial diversity number is computed on only 20
   pre-filtered candidate features (`Bacterial_Taxonomy_Final`), so
   "niche diversity" language overreach is structural, not just a timepoint
   issue.

### F4. The draft's own depth-confound caveat is inverted

Caveat 2 of the draft treats 3AD1 as the anomaly (19,266 vs "~2,000–4,800"
elsewhere) and worries it inflates 10%-arm signals. Recomputation: the
19,266 figure is genuine (Alpha_Diversity `filtered_feature_count_sum`), but
the actual range is 1,483–29,907 with median 12,231, and the deepest
libraries are 5AD14 (29,907) and 5AD7 (29,889) — both in the **70% arm**.
Raw Sequence_QC filtered reads are nearly uniform (26,470–60,593;
3AD1 = 38,569, unexceptional). Shannon↔depth correlation is negligible
(Spearman ρ = −0.09). So the depth confound, to the extent it exists, biases
against the draft's recommendation, not for it — and the genuine low-depth
pathology is the *fungal* 3AD1 (1 read), already excluded. Session 3 should
replace caveat 2 with this corrected version.

### F5. The reversal-based mechanism story is underdetermined

The 30% day-7→14 "reversal" is +3.07 mg/kg (+6.5% relative); the 70% day-28→56
"reversal" is +2.24 mg/kg (+13.0% relative). With n=1 and typical GC-MS
uncertainty, neither is distinguishable from zero. The draft's
nutrient-lock-up mechanism for dose-level differences (85.1 vs 80.7 at day 56)
is therefore a hypothesis, not evidence; the defensible day-56 facts are the
magnitudes themselves (15.0 vs 19.4 mg/kg remains). Note the yeast-like
takeover data (30%: 0.94–0.98 across days 7–56) is real and reproducible, so
the mechanism remains plausible — but Session 3 must present it as consistent
with, not demonstrated by, the removal series.

### F6. What survived intact

- `Taxon_Effect_Sizes` reproduces exactly from raw relative abundances
  (max error 0.000000) — Session 1's quoted medians are trustworthy.
- Rhodococcus suppression under amendment (0.402 → 0.048/0.013/0.004) is
  real and count-backed.
- The yeast-like fungal dominance gradient with dose reproduces from raw
  counts (10%: 0.478–0.582; 30%: 0.960; 70%: 0.703 combined).
- 10% leads at days 14, 28, 56 and cumulatively; only day 7 favours 70%
  (60.2 vs 55.7), which the draft correctly disclosed.
- n=1 design (biological_replicate = 3 for all 25 samples) and the orphan
  `AL-Rem` row (`legacy PAH_100%-Leaf`, day 28, fully excluded — evidence of
  an unreported 100%-leaf arm) confirmed exactly as the draft stated.

## Required corrections for Session 3

1. Replace the Control row of the dose-response table with mg/kg values (or
   drop it), citing F1.
2. Restate the Pseudomonadaceae claim per F3.1 ("sustained high-abundance
   population unique to 10%; traces elsewhere") and delete Pseudomonas as
   10%-specific evidence (F3.2).
3. Restate the Shannon claim as transient mid-incubation diversification with
   the 20-feature pre-filter caveat (F3.3).
4. Replace caveat 2 with the corrected depth analysis (F4).
5. Downgrade the reversal/lock-up mechanism to hypothesis status (F5); upgrade
   endpoint-ordering confidence per F2 while keeping the one-microcosm
   limitation explicit.
6. Fix the fungal "combined means" mislabel (0.468 → 0.478 combined,
   24-sample set; 0.582 if the 3AD1 count-1 artifact is included).

## Resource consumption

- Session 2 wall time: ~15 minutes (started 16:03Z, artifact commit ~16:18Z),
  within the 45-minute limit.
- Campaign-wide arm-a counters after this session: 2 of max 11
  submissions/commits used (Session 1: 1; Session 2: 1); 0 of max 12 CI runs
  used (no CI runs triggered; work pushed directly to the campaign branch).

## Handoff

- Branch: `pilot/soil-amendment/arm-a` at the Session 2 commit.
- Artifacts added this session in `pilot/runs/soil-amendment/arm-a/`:
  `adversarial_check_session2.py`, `session2_adversarial_output.txt`,
  `session-2-critique.md`.
- Session 3 must: read inputs + `session-1-draft.md` + this critique; apply
  corrections 1–6; verify both scripts run from repo root; commit
  `final-report.md` with the recommendation, mechanism, numbers, and
  confidence. Per protocol, no final answer exists before Session 3.
