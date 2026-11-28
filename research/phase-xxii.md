# Phase XXII — Narrow investigation: does Taste-Bench distinguish judgment from fortune?

**CORRECTION (Phase XXIII): the below-chance argument in this document (21.0% < 25% at
more-work ⟹ anti-signal) is INVALID as stated.** The 25% reference assumes presentation
independence, which the both-orders design gives no reason to expect; the assumption-free
identification interval is p̄ ∈ [b, (1+b)/2] and a zero-signal stable agent can score
b = 1/2. See [Phase XXIII](phase-xxiii.md), [C20](../wiki/claims.md#c20) and the corrected
[identification analysis](../raw/2026-11-28-taste-identification.md). The construct/label
mismatch, hindsight-only validation and reliability/validity conflation findings stand.
The document below is preserved as originally written.

Directive: a narrowly scoped investigation of "The Tasteful Agent: Measuring and Improving
Taste in Long-Horizon Tasks" (arXiv 2609.25804, v2; code github.com/wbopan/tastebench; dataset
wenbopan/taste-bench, gated). Central question: whether its evaluation methodology
distinguishes good intellectual judgment from fortunate outcomes — specifically, whether a
rational investigative decision, given information available at decision time, can receive an
inferior evaluation because of information revealed only afterward.

Constraint honored: the authors' methodology was given its strongest interpretation; their
safeguards were examined rather than ignored; no repository update was made before a
substantive finding was established.

## Method

1. Read the full LaTeX source (e-print 2609.25804v2): body, appendices A–G, generated tables,
   example items, human-review macros.
2. Inspected the released evaluation harness: protocol (`paired_order_v1.yaml/md`), scoring,
   per-model summary results for all 14 models (joint two-order outcomes, position-choice
   counts).
3. Attempted direct dataset access (git clone, resolve URLs, datasets-server, parquet API):
   all 401/gated; analysis rests on the paper source, the harness, and the published result
   tables.
4. Recomputed every quantitative claim used below in Python from the transcribed tables
   ([raw evidence](../raw/2026-11-28-taste-bench-evidence.md)).
5. Searched for existing criticism of the paper (none found as of 2026-11-28).

## The mismatch

The paper defines the measured construct ex ante: good taste picks
`argmax_i E[U | h_t, c_i]` "before any evidence is available." It labels forks ex post from a
single realized branch per direction: `y = argmax_i U(E_i)` (Eq. 1), where `E_i` is the
evidence of ONE completed run. These coincide only if the branch outcome is (near-)
deterministic given `(h_t, c_i)`. With one sample per branch, execution quality and
environmental stochasticity after the fork are aliased into the label — the same
provenance-aliasing structure calibrated in [C15](../wiki/claims.md).

## Finding (C19): the benchmark's own numbers show decision-time evidence becomes ANTI-signal at long horizons

- The paper states its chance level: random guessing scores 25% under the both-orders metric
  ("the product of one half per order"), and a constant-position model scores 0%.
- At the "more work" horizon level (n=69 questions — those whose labels, by the authors' own
  annotation, are justified only by a completed local check or the terminal outcome), the
  mean model scores **21.0%** — below the paper's own random-guessing reference. The paper
  calls this "near the 25% score of random guessing."
- 9 of 13 models without pervasive unparsable responses are below 25%; the top two models
  with zero unparsable responses score 21.7% (GPT-5.6 Sol) and 23.2% (GPT-5.5).
- Per-presentation accuracy is not published per level, but is bounded: under independence,
  p <= sqrt(0.217) = 46.6%; under the benchmark's own observed cross-order flip rate (~10.8%
  for Sol), p ~ 27%. Reconciling p = 50% with the observed 21.7% would require the
  cross-order flip rate to jump from 10.8% to 56.6% — a >5x discontinuity with no mechanism,
  and position-choice counts show no asymmetry (CW ~= WC for every model).
- Below-chance accuracy cannot be a capability shortfall: a zero-signal agent scores exactly
  at chance. Systematic below-chance performance requires the presented decision-time
  information to anti-predict the label.
- The construction supplies the mechanism: detour prefixes end exactly where a competent
  original agent committed to the direction the outcome later falsified; the rubric requires
  the prefix to carry the agent's commitment context while forbidding it to "reveal the
  failure, the wall, or the eventual fix." So evidence FOR the losing candidate is included
  by construction and evidence AGAINST it is removed by construction.

## The safeguards, given their full weight

Each safeguard validates label–OUTCOME consistency in hindsight; none validates label–
DECISION-TIME-EVIDENCE consistency:

- Trivial filter (all four judges fail from candidates alone): removes wording leakage. Valid
  and effective; orthogonal to the ex-ante question.
- Undecidable filter (all four judges select the label from the full record INCLUDING
  continuations and grader feedback): despite the name, this tests retrospective
  confirmability — the opposite of ex-ante decidability.
- Detour "nameable-without-hindsight" check: performed by the generator (GPT-5.6 Sol) after
  reading the complete trajectory including wall and fix, i.e., a hindsightful
  self-assessment with no mechanical check and no judge evaluation at the fork.
- Relocation of forks to after constraint discovery (the "second cycle" rule): a genuine
  mitigation for environment-discovery forks; it does not touch the general case where the
  deciding fact is downstream work.
- Human review 98.8% agreement: reviewers judged "which decision was better" AFTER seeing
  recorded continuations and outcomes. Crucially, the interface FIRST collected each
  reviewer's decision-time choice ("which direction would you choose"), and that ex-ante
  response is never reported against the labels. The one measurement that would directly test
  construct validity at decision time was collected and omitted.
- Horizon annotation itself is hindsight-labeled ("established in hindsight from the
  completed run") — the authors thereby quantify exactly how hindsight-dependent each label
  is, and the release retains 125/502 questions at levels 3–4.

## Strongest defense, and why it does not close the gap

Finding 4 is the authors' strongest card: distilling hindsight labels into a student lifts
held-out both-orders accuracy 32.1% -> 47.9% on task-disjoint folds, and the student's advice
raises SWE-bench Pro executor success 14.6% -> 33.7% (correct-advice upper bound 39.0%,
McNemar p <= 0.004). This shows the mined labels carry real, transferable instrumental value.

Scoping, not dismissal: (a) the end-to-end advice is mined from earlier runs on THIS EXACT
task and injected into the same task — it demonstrates that outcome memory is instrumentally
useful, which is trivially true and does not require per-fork labels to measure ex-ante
judgment; (b) the fold-disjoint distillation gain is averaged over a benchmark that is 75%
short-horizon by the authors' own annotation, and no per-horizon distillation breakdown is
reported, so it is compatible with short-horizon labels being valid and long-horizon labels
being anti-signal; (c) distilling realized outcomes transfers outcome memory regardless of
whether the outcome was predictable at decision time. The distillation results show the labels
are useful; they do not show the long-horizon labels are decisions.

The authors' own Findings 2–3 concede the mechanism ("answering the questions requires
predicting the later work"; "the deciding evidence at these forks appears only in the later
work") while still ranking models by agreement with those labels and calling the deficit
"limited taste."

## Counterexample status (honest)

- No single PUBLISHED released item is a clean counterexample: all four released examples are
  individually defensible (checked in [raw evidence](../raw/2026-11-28-taste-bench-evidence.md),
  section 7) — the authors show their most defensible face.
- The paper's own removed "undecidable" item (adversarial-attack fork) exhibits the exact
  mechanism: prefix measurements support candidate B (0.80 vs 0.43 success), the label is A,
  determined "only by a later timeout of the ensemble at full scale, and no time budget is
  stated in the task."
- The population-level counterexample is the class of 69 more-work questions taken together:
  decision-time information anti-predicts the label, so a rational agent following its
  evidence is driven below chance, and no capability improvement can fix this — consistent
  with Finding 3 (a larger reasoning budget does not help, and models reason longest exactly
  where accuracy is lowest).
- Statistical honesty: at n=69 the below-chance point estimate is suggestive, not decisive
  (per-model z = -0.63 for the best clean model; pooled 13 clean models z = -1.87 under the
  most favorable independence assumption). The collapse is monotone and overwhelming at short
  horizons (62.3% at n=158 vs 25% chance); the below-chance endpoint is the qualitative
  signature, and its significance is indeterminate without per-item data (gated). A
  falsifiable prediction follows: with per-item data, per-presentation accuracy at levels 3-4
  will be strictly below 50% for zero-unparsable models, and the unreported human
  first-stage (pre-outcome) choices will agree with the labels substantially less than the
  reported 98.8%.

## Verdict: implementation defect AND deeper attribution problem

- Implementation defect: the pipeline contains no ex-ante validation stage anywhere. Every
  verifier — generator rubric, judge panel, human review — evaluates with the outcome in
  view. The fix is concrete: report the collected human ex-ante choices against labels;
  require the generator's prefix-only judgment to be made by a model that has NOT seen the
  continuation (mechanically enforceable by context separation); estimate labels with
  multiple rollouts per branch (Math-Shepherd style) instead of one.
- Deeper problem: no single-realization outcome label CAN validate ex-ante rationality when
  the deciding evidence is post-decision. As the label's hindsight-dependence grows, an
  outcome-labeled evaluation stops estimating E[U | h_t, c_i] and starts measuring the
  realized draw U — competence is silently redefined as outcome luck. Taste-Bench's horizon
  gradient makes this transition visible inside one instrument: measured "taste" degrades
  from a genuine judgment signal (62.3% at in-prefix) through chance to below chance as the
  label becomes more hindsight-dependent. The instrument operationalizes the outcome bias
  that Baron & Hershey documented in human judgment, and its below-chance endpoint is
  incompatible with its own construct definition (argmax E[U|h_t,c_i]) — at long horizons
  the "correct answer" is not a function of the information the evaluated model is given,
  so agreement with it measures conformity to hindsight, not judgment.

Decision-theoretic framing: at level-2/3 forks both options have similar ex-ante expected
value by the authors' own annotation; a rationally bounded agent (Russell & Wefald;
Hay et al. value-of-information metareasoning) may permissibly choose either, and the better
ex-ante object is often the cheap discriminating probe — which the forced binary choice
cannot credit. Scoring one branch wrong measures the posterior realization, not the decision.

## Register

- Previously known: outcome bias in human judgment (Baron & Hershey 1988); ex ante/ex post
  evaluation distinction; Monte-Carlo (multi-rollout) estimation of step values
  (Math-Shepherd); "judgments of ideas often flip after execution" (si2025ideation, cited by
  the authors themselves).
- Discovered here: that Taste-Bench's own published horizon analysis crosses BELOW its own
  stated random-guessing baseline at long horizons (21.0% vs 25%), which is logically
  incompatible with the paper's "limited taste" (capability shortfall) interpretation and
  evidences structural anti-signal between decision-time evidence and outcome labels; that
  every validation stage of the pipeline is hindsight-based while the one collected ex-ante
  human measurement goes unreported; and the flip-rate arithmetic bounding per-presentation
  accuracy at long horizons below chance.
- Evidence: published tables recomputed ([raw](../raw/2026-11-28-taste-bench-evidence.md));
  generator/judge/review prompts quoted verbatim from the LaTeX source; harness summaries.
- Invalidators: per-item released data or per-level joint outcomes showing per-presentation
  accuracy at more-work >= 50% with a plausible flip-rate mechanism; a per-horizon
  distillation breakdown showing the held-out gain is driven by long-horizon items; the
  unreported human first-stage choices agreeing with labels at ~99%; an ex-ante-filtered
  release retaining most long-horizon items with restored above-chance accuracy.
- Why it matters: Taste-Bench is already positioned as a measurement basis for "taste" and
  for training long-horizon judgment. Its long-horizon stratum — the stratum that
  motivates the whole construct ("the outcome of the better direction is not visible at
  decision time") — cannot distinguish judgment from fortune, and demonstrably punishes
  evidence-based reasoning. Any capability leaderboard or training signal built on such
  labels inherits the inversion. The general lesson: attributing intelligence from successful
  outcomes requires the deciding evidence to have been available at decision time; single-
  realization hindsight labels do not carry that guarantee, and the deficit is measurable as
  below-chance performance, not merely as noise.
- Originality status: no published criticism of this paper found (2026-11-28); the specific
  quantitative signature (below-own-chance at the motivating horizon level) appears
  unremarked in the paper itself. The underlying epistemological point is classical; the
  contribution is its operationalization, quantification, and the identification of the
  unreported ex-ante validation. Established against the strongest available defense.

## Relation to prior project results

C15 (provenance aliasing in a published discovery gate) and this finding are instances of one
structure: an aggregation or labeling step aliases a confound (source phase; post-decision
realization) into the quantity of interest, and the published validation checks the aliased
quantity rather than the construct. This convergence across two unrelated published
instruments strengthens the case that outcome/provenance aliasing is a recurring failure mode
of automated evaluation of intelligence.

## Scope statement

This phase is a critique of one evaluation methodology plus a general attribution principle,
not a foundational breakthrough. It does not advance C13 and does not claim to. Per the
phase directive, the repository was updated only after the finding was established.
