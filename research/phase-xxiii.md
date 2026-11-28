# Phase XXIII — Reconciliation of Phases XX–XXII and a positive account of attribution failure and distinction construction

Status: reconciliation + exact new results + one retracted inference + a structured positive
account with falsifiable consequences. **Not a foundational breakthrough.** This document
replaces the separate per-branch handoffs as the entry point for the current state.

## 1. What this phase did

1. Merged the three open research branches (Phase XX detection value, Phase XXI
   empty-stadium reconstruction, Phase XXII Taste-Bench audit) into one state without
   discarding any evidence.
2. Re-derived and strengthened the C19 mathematics. Found and corrected an error in the
   first-pass below-chance argument (Section 2). The correction was forced by an exact
   identification analysis ([raw note](../raw/2026-11-28-taste-identification.md),
   [code](../experiments/taste_identification.py),
   [results](../data/taste-identification-bounds.json)).
3. Extracted the common structure of C15–C19 and stated where the analogy breaks down
   (Section 3).
4. Decomposed C13 into four separately testable requirements and stated a positive account
   of both failure (attribution) and success (distinction construction) with falsifiable
   consequences (Sections 4–5).

## 2. C19 corrected and strengthened (C20)

### 2.1 The error

Phase XXII argued: both-orders accuracy 21.0% < the paper's 25% random-guessing reference
⟹ below-chance judgment ⟹ anti-signal. The 25% reference assumes the two presentations are
independent correct-answer events. But the both-orders protocol itself creates the
dependence structure it is never checked against: for a fixed question, per-presentation
accuracy p̄ = b + f/2 exactly, where b is both-orders accuracy and f the cross-order flip
rate, and a zero-signal agent with stable text preferences scores b = 1/2 while one with
pure position-following scores b = 0. The assumption-free identification interval for p̄
given b is [b, (1+b)/2], and both endpoints are attained. Consequently **the inference from
b = 21% to p̄ < 50% was invalid as stated**. This retraction is recorded in
[contradictions](../wiki/contradictions.md). The phase-xxii document's headline is left
standing as originally written; this document and the claim register carry the correction.

### 2.2 What survives, and what is new

- **Certificate theorem (sharp):** b > 1/2 certifies above-chance per-presentation judgment
  without any assumption; for every b ≤ 1/2 a zero-signal joint exists with p̄ = 1/2. Both
  the paper's long-horizon reading and Phase XXII's anti-signal reading exceed what b
  identifies. Applied: at more-work, NO model (best 36.2%) and in the flagship
  detour-engineering cell NO model (best 48.1%) certifies above-chance judgment; at
  in-prefix 11/14 models certify (mean 62.3%). The instrument contains no positive control
  at long horizons, so at-chance results there cannot distinguish "no model has long-horizon
  taste" from "the labels are not ex-ante decidable."
- **Correction to the first-pass dependence argument:** non-negative cross-presentation
  dependence (A1: b ≥ p1·p2) alone is VACUOUS beyond the assumption-free interval — the
  joint (b, 0, 1−b, 0) satisfies A1 with equality at the upper endpoint. The √b bound
  (10/14 models below 1/2 at more-work) requires the additional order-symmetry assumption
  p1 = p2, which is design-motivated and cell-empirically supported but is an assumption.
- **Consistency-stationarity bound (no symmetry needed):** if a stratum's conditional
  consistencies c1 = b/p1, c2 = b/p2 are at least an anchor c_min, then p̄ ≤ b/c_min.
  Sensitivity ladder over measured anchors: c_min = 0.525 (min over n ≥ 100 cells) gives
  13/14 models below 1/2 at more-work; c_min = 0.871 (clean-model median) gives 14/14. The
  escapes require consistency or symmetry to collapse specifically in the hard strata,
  against every measured stratum.
- **New exact result:** in the flagship detour-engineering cell, per-presentation accuracy
  is EXACTLY identified from released joint counts: min 0.365, median 0.470, max 0.585;
  **8/14 frontier models at or below a coin flip, zero assumptions** — including Claude
  Opus 5 at 0.406. The paper's flagship cell shows no assumption-free evidence of
  above-chance judgment for the majority of evaluated frontier models.
- **LP underdetermination:** with exact per-cell joint counts plus pooled per-level
  both-orders counts, stratum-level p̄ at (cell × more-work) is nearly free: e.g.
  GPT-5.6 Sol detour-engineering × more-work ∈ [0.0, 0.736]. The released aggregates
  cannot adjudicate between the paper's reading, no-signal, and anti-signal. Item-level
  data remains gated (401 re-confirmed 2026-11-28 via both the Hub API and
  datasets-server); the external issue requesting label-stability evidence remains open
  and unanswered.

### 2.3 Revised status of C19

The below-chance endpoint is demoted from finding to registered prediction (P1 in the raw
note). What remains established: (i) the construct/label mismatch (ex-ante definition,
single-realization outcome label) — unchecked by every validation stage, all of which are
hindsight-based, while the collected human ex-ante choices are unreported; (ii) the
certificate result — no assumption-free evidence of above-chance long-horizon judgment for
any model, and exact coin-flip-or-below for 8/14 in the flagship cell; (iii) the
reliability/validity conflation — the both-orders headline metric is a consistency
correction being read as validity. These are sufficient for the methodological conclusion
and no longer depend on the below-chance signature.

## 3. Common structure of C15–C19

Each case contains a construct Q, a label or estimator L, and validation performed with an
information set strictly larger than the one the attribution is about:

| Case | Construct Q | Label/estimator L | Aliased nuisance N | Validation actually performed |
|---|---|---|---|---|
| C15 (HEA gate) | effect of synthesis phase | pooled gate pass | source identity (provenance) | pooled pass = the aliased quantity |
| C18 (empty stadium) | crowd effect on home advantage | cross-season FE coefficient | season identity (drift, squads) | significance within the same design |
| C19 (Taste-Bench) | ex-ante judgment argmax E[U\|h,c] | realized outcome of one branch | post-decision realization + execution | hindsight label-outcome consistency |
| C16 (detection) | value of knowing "class wrong" | detector statistic | — (bridge case: response side) | exact decision-theoretic value |

The shared mechanism: **the observable is constant on equivalence classes that the
construct distinguishes** — agreement with L measures a mixture of Q and N, and the
published validation checks that mixture, not Q. Nothing in the standard toolkit flags the
mixture because the validation is internally coherent.

The analogy breaks down in an informative way — the cases form a severity spectrum:

1. **Deterministic aliasing (C15):** the phase dummy exactly equals a source dummy; the
   confound is fully aliased by design and is observable in metadata. Repair is a
   matched comparison — always available in principle.
2. **Statistical inflation (C18):** the confound (season) is partially separable through
   within-league-season variation; the repair is a design choice that costs ~all of the
   sample size and most of the significance. The bias is bounded and estimable (~2×), not
   total.
3. **Construct non-identifiability (C19):** the nuisance (post-decision realization) is
   invisible from the agent-side information set in principle, and the label mining is
   conditional on realized failure — so the mixture can invert to anti-signal. No
   reweighting of the same data repairs it; only new measurement (multi-rollout labels or
   ex-ante controls) does.

C16 is the response-side bridge: even when the deficiency is detectable, its decision value
is zero for agents that cannot represent the composite hypothesis, positive for
composite-aware agents, and non-monotone in verification capacity. Detection problems and
attribution problems share the quotient structure, but their failures occur on opposite
sides — the detector's representation versus the evaluator's label.

## 4. Decomposition of C13

The empirical cases give C13 an answer-shape. Recognizing and resolving a consequential
deficiency in one's own representation decomposes into four requirements, each separately
failable and separately testable:

- **R1 Representability:** the composite hypothesis "my current evidence/representation is
  inadequate here" must be in the agent's state space. Otherwise detection has exactly
  zero value (C16/T1) — the deficiency is not merely unnoticed but unnoticeable.
- **R2 Confound candidacy:** a candidate nuisance variable must be generated. In all three
  cases the successful candidate was available from metadata or design knowledge already in
  hand (source labels; season/policy calendar; the instrument's own chance-level and
  single-branch labeling rule).
- **R3 Separating partition:** a partition of already-held data must be constructed under
  which the construct varies and the nuisance does not, or vice versa (within-source
  matched gate; within-league-season variation; per-presentation and per-horizon
  decomposition). This is the operation the published analyses in C15, C18 and C19 each
  stopped one step short of.
- **R4 Coherence demand:** mechanism and outcome must move together under the partition
  (C18's favoritism-vs-outcome dissociation; C19's ex-ante-vs-hindsight agreement).

R2–R3 are the constructive core of C13: the missing distinction was never new data — it
was a comparison. This is consistent with Phase XXI's adjudication (the binding constraint
was the design insight, not inference budget) and explains why Phase XX's decision theory
could not have produced these discoveries: R2/R3 are not value-of-information computations
on a fixed hypothesis class; they change the class.

## 5. Positive account

Two principles, a generative mechanism, and falsifiable consequences. Competing accounts
are engaged at their strongest in Section 6.

**Principle A (attribution).** An outcome-based evaluation identifies an agent's competence
only over the part of the construct decidable within the agent's decision-time information
set. As the label's dependence on post-decision information grows, measured competence
passes through chance; it becomes anti-signal exactly when the label-mining is conditional
on realized failure.

**Generative mechanism for anti-signal.** Benchmarks that mine decision forks from
completed trajectories inherit a selection: a fork is worth labeling because the
ex-ante-preferred branch failed (otherwise there is no lesson). The prefix therefore
retains evidence FOR the losing candidate and the discriminating evidence lies downstream
(Taste-Bench's rubric enforces exactly this: keep the commitment context, exclude "the
failure, the wall, or the eventual fix"). Decision-time evidence then anti-predicts the
label by construction. This explains why the gradient in Taste-Bench is monotone in the
authors' own hindsight annotation, and why a larger reasoning budget does not help
(Finding 3): the deficit is not inferential.

**Principle B (distinction construction).** A missing distinction is constructed by
applying R2–R3: nominate a nuisance available in already-held information, then find a
partition separating it from the construct. The three documented successes used only
metadata, calendar knowledge, and the instrument's own scoring rule — no new measurement.

**Falsifiable consequences.**

- K1 (already registered as P3): audits of further outcome-labeled agent-evaluation
  publications will find the same validation asymmetry (hindsight validation, unreported
  ex-ante measurements) without an ex-ante positive control.
- K2: instruments that mine forks conditional on realized failure will show the
  signal→chance→anti-signal gradient aligned with their own hindsight-dependence
  annotation; instruments with ex-ante-decidable labels will not.
- K3 (design rule, checkable today): an evaluation supports capability claims at a stratum
  only if it has (a) labels decidable from the evaluated agent's information set, (b) an
  ex-ante positive control at that stratum, or (c) multi-rollout labels. Taste-Bench
  satisfies none of (a)–(c) at levels 3–4.
- K4 (operationalization of C13, not yet executed): give a capable agent the raw data and
  metadata of a published aliased study (C15 or C18 type) with no hints; the C13
  prediction is that unprompted construction of the separating partition — not better
  statistics within the given partition — is the discriminating behavior, and that agents
  lacking R1 (no composite-hypothesis representation) will produce confident reports
  within the aliased design.

## 6. Prior art and strongest objections

- **Psychometrics (Cronbach & Meehl 1955):** reliability/validity separation is classical;
  Prop 1 of the identification analysis is the exact finite-sample version, and the
  observation that a benchmark's headline metric is a consistency correction read as
  validity is an instance of a known distinction. The certificate threshold b > 1/2 and
  the vacuity of A1 without symmetry are, to our knowledge, not stated in the evaluation
  literature; they are elementary but consequential here.
- **Outcome bias (Baron & Hershey 1988), hindsight bias (Fischhoff 1975):** documented in
  human judgment. The delta here is structural, not motivational: the anti-signal endpoint
  arises from label-mining selection, requires no psychological bias, and is quantified by
  an identification interval inside a published instrument.
- **Ex ante vs ex post evaluation in ML (Math-Shepherd multi-rollout step labels; process
  reward models):** multi-rollout labeling is the known repair; our result explains why it
  is not optional — single-realization labels can be anti-informative, not merely noisy,
  and the failure is invisible to hindsight validation.
- **Causal identification (design-based inference; Fisher; randomization inference):** C18
  is an instance of "identification lives in the design, not the estimator" — standard in
  principle, and the phase's contribution is the quantified inflation and the volatility
  benchmark in one literature, not new theory.
- **Strongest objection to the positive account:** Principles A–B may be restatements of
  (i) the ex ante/ex post distinction and (ii) confounder-adjustment practice. Response:
  the account's content is (a) the anti-signal possibility and its selection mechanism,
  which confounder adjustment does not predict (adjustment corrects bias toward zero,
  not through chance to inversion); (b) the certificate theorem delimiting what a
  reliability-corrected metric can certify; (c) the demonstration that in three
  independent published cases the decisive step was partition construction on data
  already held, while the standard toolchain — including model criticism — either
  reproduced the artifact or was not run. This is a mechanism claim with falsifiable
  consequences (K1–K4), not a relabeling.
- **Residual weakness:** K2/K4 are untested; the account's generality rests on n = 3
  published instruments plus one exact identification analysis. If per-item Taste-Bench
  data shows order-symmetry and consistency collapsing at long horizons with p̄ ≥ 1/2,
  the anti-signal mechanism loses its only measured instance and the account reduces to
  ex-ante validation hygiene.

## 7. Status

No foundational breakthrough. This phase contributed: one retracted inference (recorded),
one sharp certificate theorem, one exact flagship-cell result (8/14 at or below coin flip,
zero assumptions), the aliasing-severity spectrum unifying C15–C19, the R1–R4
decomposition of C13, and a positive account whose four consequences are falsifiable with
accessible resources. The C13 gate in [current state](../wiki/current-state.md) remains
open; K4 is the first proposed test that meets it on the account's own terms.
