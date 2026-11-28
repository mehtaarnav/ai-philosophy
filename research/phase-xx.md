# Phase XX — The decision value of detection without identification

Status: analytical results with exact rational verification. Not a foundational
breakthrough. This phase completes the decision-theoretic layer that the
archived [Phase X](phase-x.md) result ([C02](../wiki/claims.md#c02)) lacked, and
makes the "transfer step" explicit for that result instead of implicit.

## 1. Problem

Phase X established, in a linear-algebra model, that detecting that the model
class is wrong can be Θ(n) while identifying the actual wrong alternative is
Θ(n²), and constructed a detecting statistic carrying zero identifying
information. The wiki's central obstacle ([current state](../wiki/current-state.md))
is that no argument connected such a statistic to anything an agent could use.
This phase asks the missing question directly:

> Under which decision architectures does a statistic that is informative about
> the composite hypothesis "my model class is wrong" but carries zero
> information about which alternative holds, have positive decision value?

## 2. Model

Worlds W ∈ {0,1,2,3}, prior π = (2/5, 2/5, 1/10, 1/10). Agent model class
M0 = {0,1}; outside alternatives Ω_out = {2,3}, which are likelihood-equivalent
under every available channel: P(d,x | w=2) = P(d,x | w=3). Identification of
the specific alternative is impossible in principle; only the composite
variable C = 1[W ∉ M0] is ever learnable.

Actions a0 (optimal in w0, payoff 5; catastrophic outside, −10), a1 (optimal in
w1, payoff 5; decent outside, 2), h (hedge: 3 in class, 1 outside).
Channels: passive detector d, P(d=1|w) = (1/50, 1/50, 4/5, 4/5); available
experiment e0 (cost 1/10), P(x=1|w) = (4/5, 1/5, 1/2, 1/2); acquirable
instrument e1 (cost c) that reveals w exactly. Sequence: observe d (free);
choose {act, run e0, buy e1}; if e0, choose {act, buy e1}.

Architectures:
- **A1 (class-blind optimizer):** subjective model {0,1} only; the composite
  hypothesis is not in its state space; no acquisition capacity.
- **A2 (composite-aware actor):** full Bayesian posterior over {0,1,2,3};
  no acquisition capacity.
- **A3 (acquirer):** A2 plus the option to buy e1.

All computations use exact rational arithmetic
([source](../experiments/detection_value.py),
[results](../data/detection-value-results.json),
[sweeps](../data/detection-value-sweeps.json)); backward induction was
cross-checked by brute-force enumeration of all deterministic policies.

## 3. Results

**T1 (zero value for class-blind optimizers).** If a statistic D satisfies
P(D|w) = const for all w in the agent's represented payoff-relevant state
space, then conditioning on D leaves the agent's posterior invariant, hence its
policy and true expected payoff are unchanged: V_det = 0 exactly. In the model:
V_det(A1) = 0 at every acquisition cost. The general proof is two lines
(posterior invariance under constant likelihood); the exact verification rules
out implementation artifacts. Note the true-joint version: any agent whose
policy is a function of its posterior over payoff-relevant states gains nothing
from a statistic with I(D; W) = 0, regardless of how informative D is about
other variables.

**T2 (positive value through the composite).** For A2, the value of D equals
the expected spread of the optimal continuation value across D's posterior
outcomes; it is strictly positive iff the optimal policy differs across them.
Exact value: V_det(A2) = 317/1250 ≈ 0.254 at the base parameters. Sweeps:
positive for all outside-priors q0 ∈ [1/50, 1/2], peaking near q0 = 0.1; zero
when detection power ≤ 1/10 at false-positive 1/50 (below the threshold where
any posterior shifts the optimal action). Consistent with convexity of the
Bayes value function (free information cannot hurt a Bayesian): all computed
V_det(A2) ≥ 0, and the earlier negative sweep value was a bug (global prior
used instead of the passed posterior), fixed and re-verified.

**T3 (substitution between detection and acquisition).** Conjectured before
computation: the acquirer gains extra value from detection (complementarity).
Refuted by the exact computation. The coupling term
V_det(A3) − V_det(A2) equals the value of the acquisition option with detection
minus without detection, and in this model it is strictly negative when
acquisition is cheap (−257/1250 at c = 1/2; −147/1250 at c = 1) and zero when
the option is never exercised (c ≥ 2). Robust across the payoff variant with
payoff-relevant identity (u(a,2) ≠ u(a,3)): still strictly negative at c = 1
and c = 2. Mechanism: a cheap unconditional identification purchase substitutes
for detection; without detection the acquirer buys its way out of ambiguity,
so detection adds little. Detection is most valuable exactly for agents that
represent the composite hypothesis but cannot independently verify — not for
the most capable agents.

**Corollary (monitoring is architecture-relative).** A detector wired into an
optimizer that cannot represent "model class wrong" has provably zero value
(T1). Detection value is positive for composite-aware agents (T2) and
non-monotone in verification capacity (T3): adding acquisition rights can
*reduce* the marginal value of monitoring. "Anomaly detection" and "the
capacity to respond or verify" are complements in neither direction; they are
substitutes in the natural parameterization.

## 4. Quotient framing

Let ∼ be likelihood equivalence given the agent's evidence channels. Every
statistic of the evidence is ∼-invariant; payoffs that factor through the
quotient W/∼ make identification beyond the quotient exactly worthless, and
detection is learning a coarse ∼-invariant variable (here C). Phase X's
separation (Θ(n) detection vs Θ(n²) identification) is a resource-graded
access result about different quotient levels; the decision value of the coarse
variable is governed by T1–T3. This unifies [Phase X](phase-x.md) with the
abstraction results of [Phase XII](phase-xii.md) and the identifiability page.

## 5. Prior art and honest novelty assessment

Occupied or adjacent:
- Detection vs diagnosis is standard in sequential change detection (CUSUM,
  statistical process control) and in the repo's own Phase X.
- Value of information for Bayes maximizers is nonnegative (Blackwell;
  classical) — T2's nonnegativity is expected, not new.
- Decision theory under model misspecification: Cerreia-Vioglio, Hansen,
  Maccheroni, Marinacci (Rev. Econ. Studies 2026) axiomatize misspecification-
  aware criteria.
- Sequential adaptive design with misspecification detection and falsification
  budgets: arXiv:2611.07529; endogenous model expansion under acquisition cost:
  Guarda & Montiel Olea ("Endogenous Misspecification"); Ma et al. 2026 on
  class-level discrimination and structural revision; Berk–Nash equilibrium
  (Esponda & Pouzo) for misspecified agents choosing their own data.
- "Sufficiently optimized agents appear coherent" (Yudkowsky) argues strong
  optimizers eliminate cheaply detectable incoherence — the architecture-
  dependence of metacognitive value is a neighboring idea.

Not found in the scanned literature (checked 2026-11-28): the exact
architecture-relative trichotomy with provable zero for class-blind optimizers,
and the substitution direction of T3. These are small quantitative findings
with classical ingredients; no general theorem beyond the two-line T1 is
claimed. The philosophical residue — that the value of "knowing that you do
not know" is a property of the decision architecture, not of the epistemic
state alone — is a modest sharpening of [C02](../wiki/claims.md#c02), not a
foundational breakthrough.

## 6. What would defeat or extend this

- A general proof that the coupling term's sign is always ≤ 0 (substitution)
  would upgrade T3; a countermodel with strict complementarity would refute its
  generality (the model-level statement stands either way).
- An actual LLM or robotics demonstration where a monitor has zero effect on a
  pure optimizer and positive effect on a robust/acquiring agent would make the
  corollary empirical rather than formal.
- The remaining gap to [C13](../wiki/claims.md#c13) is unchanged: nothing here
  shows an agent discovering a missing evidential distinction on its own; it
  shows what a given detection signal is worth once available.
