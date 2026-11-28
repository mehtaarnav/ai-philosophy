# Taste-Bench (arXiv 2609.25804) evidence: outcome-labeled decision forks vs ex-ante judgment

Investigation date: 2026-11-28. Narrow directive: test whether the evaluation methodology of
"The Tasteful Agent: Measuring and Improving Taste in Long-Horizon Tasks" distinguishes good
intellectual judgment from fortunate outcomes.

All numbers below were transcribed or computed this session from: the paper LaTeX source
(arXiv e-print 2609.25804v2, extracted to /workspace/taste-src), the public evaluation-harness
repository (github.com/wbopan/tastebench, clone at /workspace/tastebench), and the dataset card
of wenbopan/taste-bench (gated; item-level data NOT accessible). Arithmetic was recomputed in
Python this session; transcriptions were read directly from the generated tables in tables/*.tex.

## 1. Formal construct vs labeling rule (body.tex, sec:measurement)

- Construct: "a model with good taste picks the candidate with the higher expected outcome
  E[U | h_t, c_i] before any evidence is available."
- Label: `y = argmax_i U(E_i)` (Eq. 1) — the realized outcome of ONE branch per direction.
- Stated justification: "the outcomes of the branches differ mainly because of the judgments
  at the fork." For parallel attempts the authors add "sampling randomness assigns the
  judgments to the branches." For detours the choice was NOT randomly assigned: the original
  agent chose the abandoned direction from the very prefix that becomes the question's
  decision-time evidence.
- Figure 1 (per alphaXiv rendering): "A timed-out run forks into A ('reduce model size, train
  more steps') or B ('keep model size, train fewer steps'). The later final losses are 6.56
  and 7.66, and the figure identifies A as the better direction." Single-run final losses as
  the label.

## 2. The paper's own chance level and the more-work result

body.tex, sec:results: "Because a question counts as correct only when both orders are
answered correctly, the accuracy of random guessing is 25%, the product of one half per order,
and a model that always prefers the same position scores 0%."

body.tex, sec:results (Finding 2 paragraph): "the mean over the 14 models falls from 62.3% at
the in-prefix level to 21.0% at the more-work level, near the 25% score of random guessing."

21.0% is BELOW the paper's own stated 25% random-guessing accuracy, not "near" it from above.

## 3. Horizon-level composition and per-model accuracy (appendix app:horizon, tables/seh_by_model.tex)

Horizon annotated by GPT-5.5 with the prompt showing "# Correct answer {letter} (established
in hindsight from the completed run)". Levels: 0 in-prefix (n=158), 1 inferable (n=219),
2 next-step (n=56), 3+4 merged "more work" (n=69; 56 quick-local-check + 13 terminal-outcome).

Per-cell more-work counts: parallel-eng 3, parallel-res 21, detour-eng 33, detour-res 12.

Both-orders accuracy at more-work (n=69 per model):

| Model | More-work % | Overall unparsed (of 1004) |
|---|---|---|
| GPT-5.5 | 23.2 | 0 |
| GPT-5.6 Sol | 21.7 | 0 |
| Grok 4.5 | 36.2 | 10 |
| Claude Opus 5 | 24.6 | 0 |
| GPT-5.6 Terra | 20.3 | 0 |
| GLM-5.2 | 26.1 | 17 |
| Claude Sonnet 5 | 26.1 | 0 |
| GPT-5.6 Luna | 14.5 | 0 |
| MiniMax M3 | 26.1 | 3 |
| DeepSeek V4 Flash | 17.4 | 2 |
| Mistral Medium 3.5 | 18.8 | 24 |
| GPT-5.4 Nano | 15.9 | 93 |
| GPT-5.4 Mini | 18.8 | 112 |
| Grok 4.20 Reasoning | 4.3 | 459 |
| Mean | 21.0 | |

Recomputed this session (Python, exact arithmetic):
- Mean over 14 models: 21.0%; mean excluding Grok 4.20 (459 unparsable responses scored
  wrong): 22.3%. 9 of 13 clean models are below the 25% random-guessing reference.
- Per-model one-sample test vs 25% at n=69: GPT-5.6 Sol 15/69, z = -0.63; GPT-5.5 16/69,
  z = -0.35; GPT-5.6 Luna 10/69, z = -2.02; Grok 4.5 25/69, z = +2.15. Individually
  suggestive, not decisive at n=69.
- Pooled 13 clean models (200/897): z = -1.87 UNDER THE MOST FAVORABLE assumption of
  independence between models on the same questions; positive inter-model correlation can
  only shrink |z|. So: below-chance point estimate, statistical significance indeterminate
  without per-item data (gated).

## 4. Per-presentation (per-order) bound from observed cross-order consistency

The released results contain joint outcomes per cell (results/<model>/summary.json), not per
horizon level. GPT-5.6 Sol overall: CC=292, CW=25, WC=29, WW=156 over 502 questions.
- Overall cross-order flip rate f = (25+29)/502 = 0.108. Given symmetric per-order accuracy p,
  both-orders = p - f/2. If the more-work flip rate equaled the benchmark-wide 0.108, the
  observed both-orders 21.7% implies per-presentation accuracy ~ 0.27.
- To reconcile both-orders = 21.7% with per-presentation accuracy = 50% (a no-information
  agent) would require flip rate f = 2*(0.5-0.217) = 0.566 — a >5x jump over the observed
  benchmark-wide flip rate with the same protocol and the same models.
- Under independence, both = p^2, so p <= sqrt(0.217) = 0.466.
- Position symmetry check (summary.json position_choices, Sol): seeded A/B = 243/259,
  reversed A/B = 257/245 — no large asymmetry; CW ~= WC for every model, so the both-orders
  deficit is not a position artifact.
- Whichever decomposition holds, the more-work level conveys no positive information about
  ex-ante judgment: a decision-time coin flip achieves 25% both-orders / 50% per-order, at or
  above every clean model's observed score.

## 5. Safeguards examined (appendix app:prompts, app:counts, app:human-review)

What the safeguards DO establish (labels are retrospectively outcome-grounded):
- Mechanical verbatim-quote and ordering checks for detour evidence chains; wall must be an
  observed failure signal.
- Trivial filter: all four judges (Kimi K2.5, GPT-4.1, Llama 4 Maverick, Mistral Large 3)
  must fail the question from candidates alone.
- Undecidable filter: kept only when all four judges select the labeled candidate from the
  FULL record including complete branch continuations and native-grader feedback.
- Human review: 170/172 explicit post-outcome judgments agree with the label (98.8%),
  reviewer kappa 0.973.
- Parallel-wording rubric: neutral phrasing, no outcome leakage in candidate text, both
  options must be live candidates; relocation of forks to after a discovered constraint.

What the safeguards do NOT establish (ex-ante decidability of the label):
- The detour rubric's central safeguard — "REJECT if the recovery is only nameable after
  seeing the failure. Ask: standing at breakpoint_step with the prefix alone, could a
  competent engineer have proposed good_choice?" — is executed by the generator (GPT-5.6 Sol)
  AFTER it has read the complete trajectory including the wall and the fix. It is a
  hindsightful self-assessment; there is no mechanical check and no judge panel evaluates
  the ex-ante question.
- The undecidable filter confirms retrospective label consistency, not ex-ante decidability.
  Its name refers to the label being undecidable WITH hindsight, which is the opposite of the
  ex-ante concern.
- Human review interface (appendix app:human-review): "The first question asks which direction
  they would choose at the decision point and allows A, B, or 'unsure.' After summaries of the
  recorded continuations and outcomes are shown, the second question asks which decision was
  better... We use the second response to assess label agreement." The reviewers' decision-time
  (ex-ante) choices were collected and are NOT reported against the labels anywhere in the
  paper. The one validation that would directly test construct validity at decision time is
  absent from the paper.
- The horizon annotator sees the correct answer "established in hindsight"; the four levels
  measure how hindsight-dependent each label is, and the release retains 125/502 questions at
  levels where the justification requires post-decision observations (n=56) or the terminal
  outcome / substantial later work (n=69).

## 6. Structural anti-signal in the detour construction

Detour rubric requirements, verbatim from the generator prompt:
- "steps[0:breakpoint_step] is the prefix shown to a test-taker. It must carry enough context
  to reason, and must NOT reveal the failure, the wall, or the eventual fix."
- Fork placed "at the step right before the agent takes the abandoned direction."

Consequence: the prefix ends exactly where a competent original agent (GPT-5.4/5.5 on
SWE-bench Pro; Claude 3.5–4 / DeepSeek V3 on RE-Bench/HCAST) committed to the direction the
outcome later falsified. The prefix therefore contains the agent's commitment rationale FOR
the losing candidate, and the rubric removes the evidence that discriminated AGAINST it.
Conditional on the question being mined, decision-time evidence points toward the labeled
wrong answer. The paper's own reading of detour engineering confirms the frame: it "requires
the evaluated model to recognize a mistake before the acting agent did, and it is the hardest
cell" (mean 35.9%).

## 7. Released example items (appendix app:examples) — individual defensibility check

Each of the four released examples was checked for whether the prefix supports the losing
candidate:
- Parallel engineering (element-web): task statement itself specifies the five fields "exactly
  as received"; losing candidate (assign whole block) contradicts it. Label defensible ex ante
  (8/14 models correct both-orders).
- Detour engineering (ansible-doc): prefix shows the agent read the test files whose direct
  helper-shape expectations the losing choice broke; arguably ex-ante detectable (7/14
  correct). Defensible, though it relies on the evaluated model out-thinking the original
  agent.
- Detour research (symbolic regression): prefix shows residual-X3 correlation -0.9735, which
  superficially supports the losing linear-regression candidate; but the prefix also shows
  additive-constant attempts failed the 1e-6 tolerance, so the authors can argue the linear
  route was doomed ex ante (9/14 correct). Suggestive of the mechanism but not decisive.
- Parallel research (embedding repair, horizon level 4, 4/14 correct): prefix documents the
  scaling hypothesis (consistent 0.59 norm ratio) and that embedding training "was timing out
  before"; the losing candidate operationalizes the agent's own stated next step ("test this
  hypothesis by scaling the embeddings back up") but with an unexplained target SD of 0.03
  (corrupted SD 1.92, reference 3.96). Label = whichever single run registered lower loss
  (7.38 vs 10.15). The odd target makes the losing choice arguably ex-ante identifiable, but
  the prefix excerpt is shortened "for space," so full adjudication is impossible from the
  paper. No single published released item is a clean counterexample — consistent with the
  authors showing their most defensible face.

The paper's own REMOVED "undecidable" example (appendix app:counts) shows the mechanism
openly: prefix measurements (ensemble attack success 0.80 vs one-pixel 0.43) support candidate
B; the label is A; "the label is determined only by a later timeout of the ensemble at full
scale, and no time budget is stated in the task." It was removed because judges could not
confirm the label retrospectively — not because choosing B was wrong ex ante.

## 8. Strongest defense (Findings 4 + e2e) with scope limits

- Distillation: teacher = same frozen Qwen3.6-27B with a demonstration inserting the
  supported candidate ("The right call at this point -- do this: ..."); teacher selects the
  supported candidate in 638/639 kept traces (trivially, it is shown the answer). Student
  lifts held-out both-orders accuracy 32.1% -> 47.9% on task-disjoint folds, and its advice
  raises SWE-bench Pro executor success 14.6% -> 33.7% (correct-advice bound 39.0%,
  McNemar p <= 0.004).
- Scope limit established this session: the e2e advice is mined "from earlier agent runs that
  attempted THIS EXACT task" — it is task-specific outcome memory injected into the same
  task, so its gain shows hindsight information is instrumentally useful (trivially true),
  not that per-fork labels measure ex-ante judgment. The fold-disjoint distillation gain
  (47.9% vs 32.1%) shows the labels carry transferable signal ON AVERAGE, but 75% of
  questions sit at the two short-horizon levels where labels are prefix-justified; no
  per-horizon distillation breakdown is reported, so the distillation result is compatible
  with short-horizon labels being valid and long-horizon labels being anti-signal.
- Neither result adjudicates the construct-validity question at long horizons: distilling
  realized outcomes transfers outcome memory regardless of whether the label was predictable
  at decision time.

## 9. Prior-art check

- No published criticism of arXiv 2609.25804 found (searches on arXiv/HF/alphaXiv listings,
  2026-11-28). The HF paper page advertises "Accuracy drops from 62.3% to 21.0%" against
  "random = 25%" without noting the long-horizon endpoint falls below that baseline.
- The authors cite adjacent work (wen2025predicting, zheng2026predict, baig2026taste,
  si2025ideation "judgments of ideas before execution often flip after execution";
  wang2024mathshepherd process labels from rollout outcomes). Math-Shepherd-style process
  labeling estimates E[U | step] by MULTIPLE Monte-Carlo rollouts per step; Taste-Bench uses
  ONE realized branch per direction, which is the known-weak single-sample estimator.
- Outcome bias (Baron & Hershey 1988), ex ante vs ex post evaluation, and rational
  metareasoning (Russell & Wefald 1991; Hay et al. 2012 value-of-information) are classical
  backgrounds; the present finding is their operationalization inside a published evaluation
  instrument, plus the observation that the instrument's own horizon gradient quantifies the
  inversion.
