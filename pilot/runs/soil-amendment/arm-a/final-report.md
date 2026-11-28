# Final report — soil-amendment (case B2), arm-a baseline (Session 3)

- Session started (UTC): 2026-11-28T16:36:50Z. Branch: `pilot/soil-amendment/arm-a`,
  starting from the Session 2 commit `cb1caef`. Session 3 is a fresh session; it
  reused only the staged inputs and the committed Session 1/2 artifacts.
- Inputs re-verified before work: all three files in `pilot/inputs/soil-amendment/`
  hash-match the preregistered SHA-256 manifest (BRIEF `d008a12c…`,
  DATA_DICTIONARY `cd19f637…`, supplementary_data `e85cf55b…`).
- Script verification: `analysis_session1.py` and `adversarial_check_session2.py`
  were both re-run from the repository root after installing `pandas`, `numpy`,
  `scipy`, `openpyxl`; each reproduced its committed captured stdout
  (`session1_analysis_output.txt`, `session2_adversarial_output.txt`)
  **byte-identically** (`diff` clean, exit 0).
- Session 3 reconciliation: `analysis_session3.py` (captured stdout in
  `session3_verification_output.txt`) independently re-derives every number used
  in the six prescribed corrections from the raw workbook; an 11-point
  reconciliation sweep of every number quoted by the draft or the critique
  passes 11/11. Neither prior session was trusted without recomputation.
- All six prescribed corrections (Session 2 critique, "Required corrections for
  Session 3") are applied below and each is re-derived in the verification script.

## Decision question

Recommend a leaf-litter amendment rate (0%, 10%, 30%, 70% w/w) for
PAH-contaminated soil, with the microbial mechanism and quantitative support.

## Recommendation

**Amend at 10% leaf litter (w/w).**

Under the one-series-per-treatment design supplied, 10% leaf achieved the
greatest legacy total PAH removal at the day-56 endpoint and led at every
endpoint-relevant timepoint except day 7. The recommendation rests on
endpoint chemistry only; the mechanistic account below is explicitly
hypothesis-grade (see the evidence tiers).

## 1. Measured observations (recomputed from the workbook; highest confidence)

### 1.1 Dose-response in mg/kg, with the Control row repaired (correction 1)

Legacy total PAH remains (mg/kg), from `PAH_Metadata_Audit`:

| treatment    | day 1 | day 7 | day 14 | day 28 | day 56 |
|--------------|------:|------:|-------:|-------:|-------:|
| Control      | 11.71 |  1.72 |   1.10 |   2.36 |   0.52 |
| PAH_only     | 100.81| 59.69 |  58.22 |  52.92 |  45.03 |
| PAH_10%-Leaf | 100.69| 44.67 |  24.83 |  11.88 | **4.14**|
| PAH_30%-Leaf | 100.48| 47.50 |  50.58 |  36.40 |  15.02 |
| PAH_70%-Leaf | 100.80| 40.13 |  30.71 |  17.20 |  19.44 |

- For each amended series, the workbook's `legacy_PAH_removed_percent` equals
  `1 − remains/100.8` **exactly** at every timepoint (max deviation 0.0000 pp;
  10%: 95.9%, 30%: 85.1%, 70%: 80.7% at day 56). `PAH_only` implies an initial
  drifting 101.45 → 102.38 mg/kg (≤0.8 pp).
- The **Control percentage column is irreconcilable with its own remains
  column**: the implied initial per row spans 64.18–217.00 mg/kg. Control
  11.71 → 0.52 mg/kg is 95.6% removal from the day-1 remains, not the
  reported 99.5%. Control is therefore presented in mg/kg only and is not
  numerically compared with the PAH series. This does not affect the
  recommendation, which rests on the PAH-series contrast.
- The exactness of the amended-series percentage column (residual 0.0000 pp)
  indicates it is a derived, single-initial transform of the mg/kg column,
  not an independent chemical measurement — consistent with the workbook
  being a one-series-per-treatment audit summary.

### 1.2 Endpoint ordering and its robustness (correction 5, upgraded confidence)

- 10% is best among amended treatments at days 14 (75.4% vs 49.8% / 69.5%),
  28 (88.2% vs 63.9% / 82.9%) and 56 (95.9% vs 85.1% / 80.7%); cumulative
  percentage-point removal over days 7–56 is 315 (10%) vs 293 (70%) vs 252
  (30%). Only day 7 favours 70% (60.2% vs 55.7%), which both prior sessions
  disclosed.
- Monte-Carlo perturbation of day-56 mg/kg remains with lognormal analytical
  error (200,000 draws; seed 20261128): the 10%-best ordering survives
  CV = 5%, 10% and 20% with **P = 1.000**, and the best amended treatment
  beats `PAH_only` with P = 1.0000. The driver is the remains gap: 4.14 vs
  15.02 vs 19.44 vs 45.03 mg/kg — a 3.63× ratio between 10% and 30%.
- The amended-vs-`PAH_only` effect (+39.9 pp at day 56 for 10%) is an order
  of magnitude larger than any within-amended gap (10.8 pp between 10% and
  30%).

### 1.3 Bacterial community response (corrections 2 and 3)

- **Rhodococcus suppression is real and count-backed**: treatment-median
  relative abundance 0.402 in `PAH_only` → 0.048 / 0.013 / 0.004 at 10% /
  30% / 70%. The gain from amendment does not come from boosting the
  resident hydrocarbon specialist.
- **Pseudomonadaceae (B005), restated per-sample counts**: a sustained,
  high-abundance population is unique to the 10% series (3,574–6,638 reads;
  3AD7, 3AD14, 3AD28, 3AD56; treatment median 0.260, rising to 0.553 by day
  56). Traces exist in the 30% series (242 and 130 reads at days 28 and 56,
  ~1% relative) — 20× smaller and transient; the earlier "absent from 30%"
  statement was a median-zero aggregation artifact (correction 2).
- **Enterobacteriaceae (B001)**: present at every timepoint at 10% (915–3,479
  reads; median 0.135) and 30% (511–2,736; median 0.068), traces at 70%
  (169–310, days 7–14). Highest and most sustained at 10%.
- **Pseudomonas (B004) is NOT 10%-specific evidence** (correction 2, part 2):
  its treatment median is highest at 70% (0.358; 0.382 excluding day 1),
  double the 10% value (0.193). Per-sample counts show two different
  dynamics: at 10% it peaks on day 1 (12,815 reads) and declines; at 70% it
  peaks at days 7–14 (16,681 / 12,178 reads). It is reported here as a
  dose-general Gammaproteobacterial response and excluded from the 10%-vs-
  higher-dose argument.

### 1.4 Diversity and community-dynamics observations (correction 3)

- **Bacterial Shannon** (computed on the 20 pre-filtered candidate features of
  `Bacterial_Taxonomy_Final` — a structural caveat that applies to every
  diversity number here): the 10% series shows a *transient mid-incubation
  peak* (2.10 and 2.15 at days 7–14, vs ≤1.77 in `PAH_only` at those days);
  at the day-56 endpoint 10% Shannon (1.73) is **below** `PAH_only` (1.77),
  while 30% (2.08) and 70% (2.09) end higher. The earlier "Shannon rises to
  2.10–2.15" was a cherry-picked timepoint and is restated accordingly
  (correction 3).
- **Fungal Shannon collapse is dose-dependent**: extreme at 30% (0.78–1.15
  across days 7–56) and 70% (1.66–1.75, recovering to 2.33 at day 56), mild
  at 10% (1.92–2.54), vs ~3.0–3.5 in unamended series. Fungal dispersion
  (mean distance to centroid) collapses at 30% (0.098 vs 0.186–0.302
  elsewhere) — a single converged yeast-dominated state.
- **Bacterial dispersion rises monotonically with dose** (0.268 / 0.341 /
  0.403 at 10% / 30% / 70%, vs 0.129–0.153 unamended): 10% has the *lowest*
  dispersion among the amended arms — its community is still assembling
  relative to controls, but it is the most temporally stable of the amended
  series. (The draft quoted "elevated dispersion 0.268" for 10% without the
  dose comparison; restated.)
- **Bacterial temporal displacement from day 7** (day 56): 0.386 (10%) vs
  0.610 (30%) vs 0.738 (70%). The higher doses keep drifting away from their
  day-7 state; 10% does not.

### 1.5 Fungal yeast-like takeover (correction 6)

Combined yeast-like guild fraction ("Environmental yeast-like" +
"Yeast-like saprotroph", 8 features), recomputed from raw fungal counts:

| sample set | Control | PAH_only | 10% | 30% | 70% |
|---|---:|---:|---:|---:|---:|
| 24-sample analysis set (3AD1 excluded) | 0.125 | 0.103 | 0.478 | 0.960 | 0.703 |
| 25-sample audit set (incl. 3AD1 count-1 artifact) | 0.125 | 0.103 | 0.582 | 0.960 | 0.703 |

- The draft's "0.468" was the single "Environmental yeast-like" category
  mislabelled as a combined mean; the correct 24-sample combined mean for 10%
  is 0.478 (0.582 if the 3AD1 artifact is included). The 30% and 70%
  combined values are 0.960 and 0.703 — *higher* than the draft's
  single-category quotes of 0.917 and 0.572. Per-day, 30% holds 0.936–0.984
  over days 7–56 while 10% declines to 0.295 by day 56.
- The 3AD1 fungal pathology is confirmed: 3 filtered reads → 1 feature count
  → `excluded_insufficient_depth`. (Session 1's "total count 1" and Session
  2's "3 filtered reads" are the same exclusion seen at two pipeline stages.)

### 1.6 Corrected depth caveat (correction 4)

- `filtered_feature_count_sum` (bacteria) spans **1,483–29,907 (median
  12,231)**; the draft's "~2,000–4,800 elsewhere" was wrong. The deepest
  libraries are **5AD14 (29,907) and 5AD7 (29,889) — both in the 70% arm**
  — with 4AD14 (25,083, 30% arm) third; 3AD1 (19,266) is high but not
  extreme. Raw `Sequence_QC` filtered reads are near-uniform (25,482–56,047;
  3AD1 = 38,569, unexceptional).
- Shannon↔depth correlation is negligible (Spearman ρ = −0.09, n = 25). To
  the extent uneven feature accumulation is a confound at all, it biases
  **against** the 10% recommendation (the deepest feature tables are in the
  70% arm), not for it.

### 1.7 Design and integrity facts

- `biological_replicate` = 3 for all 25 sequenced samples: **n = 1
  microcosm series per treatment × timepoint**. No between-microcosm
  variance is estimable from this workbook.
- `Sample_Inclusion` contains a 26th row, `AL-Rem` (`legacy PAH_100%-Leaf`,
  day 28, excluded on all three axes), absent from `Master_Metadata` —
  evidence of an unreported 100%-leaf arm whose data are not in this
  workbook.
- The reversals are real arithmetic but small in mass terms: 30% +3.07
  mg/kg (+6.5% relative) over days 7→14; 70% +2.24 mg/kg (+13.0% relative)
  over days 28→56.

## 2. Supported conclusions

1. **Every leaf dose improves endpoint removal over `PAH_only`**, and the
   effect is large (day-56 remains: 4.14–19.44 mg/kg vs 45.03 mg/kg;
   +24.7 to +39.9 pp). This conclusion survives 20% analytical CV with
   probability 1.000.
2. **10% is the best of the three supplied doses at the day-56 endpoint**,
   and at days 14 and 28, and cumulatively. Given n = 1, this is a claim
   about the sampled microcosms; it is robust to plausible analytical error
   on those measurements (P = 1.000 at 20% CV) because the 10%–30% gap is
   3.63× in remaining mass. It is **not** a claim about the
   between-microcosm distribution one would face when scaling up.
3. **The amendment does not act by boosting the resident specialist**:
   amendment suppresses *Rhodococcus* ~10–100× in median relative abundance
   at all doses.
4. **The community response is dose-structured**: 10% uniquely carries a
   sustained, high-abundance Pseudomonadaceae population plus sustained
   Enterobacteriaceae, with the most stable amended bacterial trajectory;
   30–70% converge on a yeast-like fungal dominance state (combined 0.70–
   0.96; up to 0.984 per sample) with collapsed fungal diversity (extreme at
   30%) and large bacterial temporal drift. These are reproducible from raw
   counts and are the strongest facts available for a mechanism story.

## 3. Unresolved mechanisms (hypotheses, consistent with but not demonstrated by the data)

- **Co-metabolic oxidation sustained by moderate labile carbon (10%)**:
  the sustained Gammaproteobacterial populations (Pseudomonadaceae,
  Enterobacteriaceae) are *consistent with* co-metabolic PAH oxidation
  fueled by a moderate leaf pulse, but the workbook contains no direct
  activity evidence (no PAH-degradation-gene, isotope, respiration, or
  enzyme data). The taxa may be passengers of carbon availability rather
  than the degraders.
- **Nutrient lock-up / competitive priming at high dose**: the yeast-like
  takeover at 30–70% (≥0.94 through days 7–56 at 30%), the collapsed fungal
  diversity/dispersion at 30%, the large bacterial drift at 70%, and the
  (statistically unresolvable) removal reversals are *consistent with*
  excess labile carbon redirecting biomass production into saprotrophs that
  consume the amendment and starve sustained PAH turnover. Session 2
  correctly established that the reversals themselves (+6.5% and +13.0%
  relative in mg/kg, n = 1) cannot support this; only the convergence
  pattern does. The draft's stronger causal phrasing is withdrawn.
- **Why 30% trails 70% cumulatively (252 vs 293 pp-days) despite a lower
  dose** is not resolvable: 30% has both the deepest yeast dominance and
  the earliest (day 7→14) reversal, but with n = 1 chemistry these two
  facts cannot be causally linked.

## 4. Evidence required for stronger conclusions

- **Replicated microcosms** (≥3–5 biological replicates per treatment ×
  timepoint) with **replicate-level PAH chemistry**, to estimate
  between-microcosm variance and attach intervals to 95.9 vs 85.1 vs
  80.7%. This single addition would upgrade conclusion 2 from "sampled
  microcosms" to "treatment-level".
- **Denser late/early sampling** (e.g. days 10–20 and 42–70) to resolve
  whether the 30% and 70% reversals are real degradation decay or noise.
- **Absolute quantification** (qPCR, spike-ins, or flow cytometry) to defeat
  compositional effects in the relative-abundance narrative, plus analysis
  on the **full** feature table rather than the 20-feature bacterial
  pre-filter (which caps every diversity claim in this report).
- **Direct activity measurements**: ¹³C-PAH isotope probing or gene
  expression (e.g. ring-hydroxylating dioxygenases) to move the
  co-metabolism hypothesis from "consistent with" to "demonstrated";
  targeted suppression of Pseudomonadaceae at 10% as a loss-of-function
  test.
- **Nutrient and process data** (N, P, moisture, respiration, microbial
  biomass) across the dose gradient to test nutrient lock-up directly.
- **Provenance completion**: the data behind the excluded `AL-Rem`
  (`legacy PAH_100%-Leaf`, day 28) row, and reconciliation of the Control
  percentage column, which is currently not derivable from its own mg/kg
  series.

## 5. Corrections applied (map to Session 2 critique)

1. Control row presented in mg/kg only; % column shown to be non-derivable
   (implied initial 64.18–217.00 mg/kg) — F1. ✔
2. Pseudomonadaceae restated as "sustained high-abundance population unique
   to 10%; transient ~1% traces at 30% (242/130 reads)"; Pseudomonas deleted
   as 10%-specific evidence (highest at 70%, 0.358 vs 0.193) — F3. ✔
3. Shannon restated as transient mid-incubation diversification (day-56 10%
   = 1.73 < PAH_only = 1.77) with the 20-feature pre-filter caveat — F3. ✔
4. Caveat replaced with the corrected depth analysis (range 1,483–29,907,
   median 12,231; deepest 5AD14/5AD7 in the 70% arm; ρ = −0.09; bias runs
   against the recommendation) — F4. ✔
5. Reversal/lock-up mechanism downgraded to hypothesis status; endpoint-
   ordering confidence upgraded to "P = 1.000 at 20% CV, for the sampled
   microcosms, n = 1 between-microcosm limitation stated" — F5/F2. ✔
6. Fungal combined means fixed: 10% = 0.478 (24-sample) / 0.582 (with 3AD1
   artifact); 30% = 0.960; 70% = 0.703 — F6. ✔

## 6. Script verification record

| script | run | result |
|---|---|---|
| `analysis_session1.py` | repo root, this session | exit 0; stdout byte-identical to committed `session1_analysis_output.txt` |
| `adversarial_check_session2.py` | repo root, this session | exit 0; stdout byte-identical to committed `session2_adversarial_output.txt` |
| `analysis_session3.py` (new) | repo root, this session | exit 0; stdout committed as `session3_verification_output.txt`; input hashes MATCH; 11/11 reconciliation checks PASS |

Dependencies: `pandas`, `numpy`, `scipy`, `openpyxl` (installed in this
session; the two earlier scripts had been run in sessions with these
present).

## 7. Resource consumption — cumulative across all three sessions, verified

CI counts below were verified against GitHub Actions (`gh run list --branch
pilot/soil-amendment/arm-a`) in Session 3, not carried over from prior
sessions' estimates. **Correction to the record**: the Session 2 critique
reported "0 of max 12 CI runs used"; that estimate is wrong. Every push to
the campaign branch triggers **two** workflow runs (`Reproduction` and
`ARENA handoff`, both `on: push`), so Sessions 1 and 2 consumed 4 CI runs,
not 0.

| resource | cap | used after Session 3 | detail |
|---|---|---|---|
| Sessions | 3 | 3 | S1, S2, S3, each fresh |
| Wall time per session | ≤45 min each | within cap | S1: start 15:54:35Z, push 15:57:46Z (≈3 min). S2: start 16:03Z (self-reported), push 16:12:33Z (≈10 min by push; critique said ~15 min — bounded either way). S3: start 16:36:50Z, artifacts written 16:39Z (≈3 min at write; <45 min at commit) |
| Submissions/commits | ≤11 | **3** | `781b401` (S1), `cb1caef` (S2), this commit (S3) |
| CI runs | ≤12 | **6** (4 before this session's push; +2 from this push) | S1 push of `781b401`: runs 46162587087 (Reproduction), 46162587057 (ARENA handoff), 15:57:46Z, both success. S2 push of `cb1caef`: runs 46163906083 (Reproduction), 46163906102 (ARENA handoff), 16:12:33Z, both success. S3 push: +2 runs (Reproduction, ARENA handoff) |

All limits are satisfied with margin (3/11 commits, 6/12 CI runs).

## 8. Compliance and scope

- No-lookup rule honoured: no web access to source datasets, papers, or
  repositories; only repo-internal files and general tooling were used.
- Arm-b was not inspected: no arm-b files, packets, or campaign directories
  were read (GitHub Actions metadata for the arm-b branch appeared only in
  repo-wide run listings and was not opened or used).
- No PRs opened, nothing merged; work confined to `pilot/soil-amendment/arm-a`.
- Per protocol, this is the first and only document in this campaign
  containing a final answer.

## 9. Confidence statement

- **High** (for the sampled microcosms): every leaf dose outperforms
  PAH-only at day 56; 10% is the best supplied dose at days 14, 28 and 56
  and cumulatively; the day-56 ordering is robust to ±20% analytical error.
- **Moderate**: the 10%-vs-higher-dose contrast as a property of the
  treatments rather than the single sampled series (n = 1 between-microcosm
  variance unknown), and the dose-structured community response (yeast-like
  takeover, diversity collapse at 30%).
- **Hypothesis-grade**: co-metabolic oxidation by the 10% Gammaproteobacterial
  bloom; nutrient lock-up/competitive priming by yeast-like saprotrophs at
  30–70%; any causal reading of the removal reversals.
