# Exact identification analysis of Taste-Bench dual-presentation accuracy (C19 strengthening)

Date: 2026-11-28. Purpose: resolve the mathematical weakness in the Phase XXII below-chance
argument, per review: a both-orders accuracy of 21% does not by itself imply per-presentation
accuracy below 50%, because responses across the two presentations may be dependent. All
derivations below are exact; all numeric claims were computed by
[experiments/taste_identification.py](../experiments/taste_identification.py) with outputs in
[data/taste-identification-bounds.json](../data/taste-identification-bounds.json).

## Setup

A question is presented twice (seeded order; exact reverse). For a fixed stratum (cell x
horizon level), let the per-question joint outcome be (CC, CW, WC, WW): correct in both
orders, only seeded, only reversed, neither. Define

- b = P(CC) (both-orders accuracy — the paper's headline metric),
- p1 = P(correct in seeded presentation) = b + P(CW), p2 = b + P(WC),
- p̄ = (p1+p2)/2 (per-presentation mean accuracy — the paper's secondary "mean accuracy"),
- f = P(CW) + P(WC) (cross-order flip rate), so p̄ = b + f/2 exactly.

The quantity of interest for attributing judgment is p̄: a decision-time coin flip has p̄ = 1/2
regardless of the stratum, while b for a zero-signal agent can be anywhere in [0, 1/2]
(depending on how correlated its two presentations are). "Chance = 25%" holds only for
presentation-INDEPENDENT guessing; a zero-signal agent with stable text preferences scores
b = 1/2, and one with pure position-following scores b = 0.

## Proposition 1 (assumption-free identification interval; sharp)

Given only b, the per-presentation mean accuracy satisfies

  p̄ ∈ [b, (1+b)/2],

and both endpoints are attained: lower by (CC,CW,WC,WW) = (b,0,0,1−b); upper by
(b,(1−b)/2,(1−b)/2,0). Proof: p̄ = b + f/2 ≥ b; and the joint-table constraint
b + P(CW) + P(WC) ≤ 1 gives f ≤ 1 − b, hence p̄ ≤ b + (1−b)/2. ∎

Corollary 1.1 (certificate threshold). b > 1/2 ⟹ p̄ > 1/2. Conversely for every b ≤ 1/2 there
is a zero-signal joint with p̄ = 1/2 (e.g. b = 0.21: (0.21, 0.29, 0.29, 0.21)). So both-orders
accuracy certifies above-chance judgment iff b > 1/2, and NEVER certifies the absence or
anti-correlation of judgment when b ≤ 1/2. The Phase XXII anti-signal inference from
b = 21.0% < 25% was therefore INVALID as stated: the 25% reference assumes presentation
independence, which the design itself introduces no reason to expect. This correction is
recorded in the claim register.

Corollary 1.2 (reliability/validity). The both-orders metric is a consistency (reliability)
correction being read as a validity statement; classical psychometrics separates the two
(Cronbach & Meehl 1955). A zero-signal but presentation-stable agent scores b up to 1/2, so
the metric conflates judgment with cross-presentation stability.

## Proposition 2 (A1 + order symmetry; CORRECTED 2026-11-28, second pass)

A1: within a stratum, correctness in the two presentations is non-negatively correlated:
b ≥ p1·p2 (equivalently P(correct|correct in the other order) ≥ P(correct)).

**Correction:** A1 ALONE is vacuous beyond Proposition 1. Take (CC,CW,WC,WW) =
(b, 0, 1−b, 0): then p1 = b, p2 = 1, and A1 holds with equality (b = p1·p2) while
p̄ = (1+b)/2 attains the Proposition-1 upper endpoint. The bound p̄ ≤ √b requires the
additional ORDER-SYMMETRY assumption p1 = p2: with p1 = p2, b ≥ p̄² gives p̄ ≤ √b. Order
symmetry is design-motivated (exact reversal protocol) and empirically supported at cell
level (CW ≈ WC for every released model), but it is an assumption, and conclusions below
that use it are labeled accordingly. The earlier draft of this note stated Proposition 2
as if A1 sufficed; that was an error, now recorded in the log.

## Proposition 4 (consistency-stationarity bound; no symmetry assumption)

A weaker, directly measured substitute for A1+symmetry: assume a stratum's conditional
consistencies c1 = P(C2|C1) = b/p1 and c2 = P(C1|C2) = b/p2 are at least an anchor c_min;
then p1, p2 ≤ b/c_min and p̄ ≤ b/c_min. The anchor must be extrapolated from released cell
aggregates to strata, so results are reported as a sensitivity ladder (computed in
[data/taste-identification-bounds.json](../data/taste-identification-bounds.json), key
`prop4_consistency_sensitivity`):

| c_min anchor | value | models with more-work p̄ < 1/2 |
|---|---|---|
| all-models min (incl. the 459-unparsable Grok 4.20) | 0.429 | 7/14 |
| min over cells with n ≥ 100 | 0.525 | 13/14 |
| min over the 13 clean models | 0.621 | 13/14 |
| clean-model 10th percentile | 0.714 | 13/14 |
| clean-model median | 0.871 | 14/14 |

Under any anchor ≥ 0.525 — i.e., unless cross-presentation consistency collapses below
everything measured on adequate-n cells, in exactly the hard strata — every model except
Grok 4.5 has per-presentation accuracy strictly below 1/2 at more-work; at the median
anchor all 14 do. The only model that escapes under any measured anchor is Grok 4.5
(b = 0.362, the highest more-work value and the only model whose overall both-orders
accuracy exceeds 1/2).

Empirical status of A1 in the released data: computed in all 56 cell-observations (14 models x
4 cells) with joint outcomes released: ZERO violations; minimum margin b − p1p2 = 0.049;
per-presentation conditional consistency P(C2|C1) ranges 0.74–0.96 across cells. A1 holds
everywhere it can be measured, with margin.

Applied to the pooled more-work stratum (n=69, both-orders accuracy published per model):

- Under A1 PLUS ORDER SYMMETRY (p1 = p2), per-presentation accuracy at more-work is
  STRICTLY BELOW 1/2 for 10 of 14 models; under the weaker consistency-stationarity
  anchors of Proposition 4 (no symmetry), 13-14 of 14:
  including the top two with zero unparsable responses: GPT-5.6 Sol ≤ 0.466, GPT-5.5 ≤ 0.482;
  also Luna ≤ 0.381, Terra ≤ 0.451, DeepSeek ≤ 0.417, Opus ≤ 0.496, Mini ≤ 0.434, Nano ≤ 0.399,
  Mistral ≤ 0.434, Grok 4.20 ≤ 0.207 (last one also depressed by 459 unparsable responses).
  Models not below 1/2 under A1: Grok 4.5 (≤ 0.602), MiniMax M3, GLM-5.2, Claude Sonnet 5
  (≤ 0.511 each).
- Mean-model upper bound under A1: √0.210 = 0.458 < 1/2.

To escape these conclusions one must hold that either cross-presentation dependence
inverts to negative at long horizons (unobserved in any of the 56 measurable strata, in
tension with the uniformly strong positive clustering measured), or conditional
consistency collapses below every measured anchor in exactly the hard strata, or order
symmetry fails specifically at long horizons (no position asymmetry is observed in any
released cell). Each escape is decidable within minutes from per-item data, which is
gated (HTTP 401 re-confirmed 2026-11-28 on all dataset files, including
export_manifest.json, and via the datasets-server rows API).

## Proposition 3 (exact LP feasibility on released aggregates; follows Prop 4 in this file)

With per-cell EXACT joint counts (from the released harness summaries) and pooled per-level
both-orders counts (from the paper), the tight assumption-free bounds on p̄ at each of the 16
(cell x level) strata were computed by linear programming over the joint-table polytope
(variables b, q1 = P(CW), q2 = P(WC) per stratum; equalities: per-cell count totals for CC,
CW, WC; inequalities: pooled per-level b within ±0.6-question rounding tolerance; joint-table
validity b+q1+q2 ≤ 1). Results (examples, full set in the JSON):

- GPT-5.6 Sol, detour_engineering x more_work: p̄ ∈ [0.0, 0.736].
- GPT-5.6 Sol, detour_engineering cell overall (no LP needed): p̄ = 0.5376 EXACT.
- GPT-5.5, detour_engineering x more_work: p̄ ∈ [0.0, 0.752].

Exact (assumption-free) per-presentation accuracy in the two detour cells, from released
joint counts (`exact_detour_cell_pbar` in the JSON): detour_engineering — min 0.365,
median 0.470, max 0.585 across the 14 models; **8/14 models at or below 0.5** in the
flagship cell that motivates the "taste" construct. Only Grok 4.5 (0.585) exceeds 0.55.

Interpretation: the released aggregates underdetermine stratum-level per-presentation accuracy
almost completely — consistent with maximal stable anti-correctness (p̄ = 0: every more-work
detour-engineering item answered wrong in both presentations by a stable preference) AND with
substantial signal masked by extreme presentation instability (p̄ up to ~0.74). The published
data cannot adjudicate between the paper's interpretation, no-signal, and anti-signal at long
horizons. Note the exact per-cell p̄ values that ARE identified: GPT-5.6 Sol detour
engineering p̄ = 53.8% — only 3.8 points above a coin flip in the flagship cell; GLM-5.2
52.1%, Terra 50.4%, Grok 4.5 58.5%, Claude Opus 5 40.6% (below coin flip, exactly, no
assumptions — joint counts released).

## What survives without any behavioral assumption

1. Propositions 1–2 (theorems) and the LP underdetermination result.
2. Certificate application to the released numbers: above-chance judgment is certified
   (b > 1/2) at the in-prefix level (11/14 models, mean 62.3%) and in the parallel cells and
   detour-research cell for top models; in the detour-engineering cell NO model reaches b = 1/2
   (best 48.1%), and at the next-step and more-work levels NO model reaches b = 1/2 (best
   50.0% and 36.2%). So the released data contain no assumption-free evidence of above-chance
   judgment in the flagship cell or at long horizons — and equally no assumption-free evidence
   against it.
3. The instrument contains no positive control at long horizons: no system (human or machine)
   is independently certified to achieve above-chance ex-ante performance there, so at-chance
   results cannot distinguish "no model has long-horizon taste" from "the labels are not
   decidable ex ante."
4. The paper's central long-horizon interpretation AND the naive anti-signal criticism both
   exceed what the released data identify. The identification gap itself is the established
   result (C20).
5. The human review's ex-ante (pre-outcome) choices were collected and remain unreported; the
   dataset item files and any per-level joint counts are gated; a GitHub issue by an external
   researcher (2026-10-17, open, unanswered at access time) asks for related label-stability
   evidence, confirming demand for exactly this missing analysis.

## Falsifiable predictions (registered)

P1. If per-item responses are released, P(C2|C1) at the more-work level will be ≥ P(C2) for
    models with negligible unparsable responses (A1 extrapolates), and consequently per-order
    accuracy at more-work will be < 1/2 for the top two models. If instead dependence is
    found negative at more-work, the anti-signal reading fails and the benchmark's reading is
    partially restored.
P2. The unreported human ex-ante choices, if released, will agree with the labels
    substantially below the reported 98.8% post-outcome agreement, with the deficit increasing
    in horizon level.
P3. Audits of further outcome-labeled agent-evaluation publications will find the same
    validation asymmetry (validation performed with information outside the evaluated agent's
    decision-time set) recurring without an ex-ante positive control.

## Data access attempts (2026-11-28)

- HF api/datasets/wenbopan/taste-bench: accessible; file list: .gitattributes, LICENSE,
  README.md, data/engineering/test-00000-of-00001.parquet, data/research/
  test-00000-of-00001.parquet, export_manifest.json. Both parquet files and the manifest
  return HTTP 401 (gated: auto; no token available in the sandbox).
- github.com/wbopan/tastebench: single commit (b636e86); no releases; one open issue
  ("Research question: hindsight evidence and preference-label stability", 2026-10-17);
  results/ contains only aggregate summary.json per model; paper table builder not included.
- arXiv e-print 2609.25804v2: LaTeX source only; figures are PDFs plotting both-orders
  aggregates; no ancillary data.
