# Metacognitive value and the architecture of detection

Phase XX completed the decision-theoretic layer missing from [Phase X](../research/phase-x.md) ([C02](claims.md#c02)). The question: when does a statistic that detects "my model class is wrong" without identifying which alternative holds — the exact Phase X structure of likelihood-equivalent alternatives — have positive decision value?

**T1.** A statistic whose law is constant over the agent's represented payoff-relevant states has exactly zero decision value: posterior invariance, hence policy invariance. Verified exactly at all acquisition costs ([computation](../experiments/detection_value.py), [results](../data/detection-value-results.json)). Consequence: a detector wired into a class-blind optimizer is provably dead weight.

**T2.** For composite-aware agents the value of detection equals the expected spread of optimal continuation values across detector outcomes; strictly positive in the model (317/1250), zero below a detection-power threshold. Nonnegativity for a Bayesian is classical convexity, not a discovery.

**T3 (refuted conjecture, then corrected).** The natural guess was that detection and acquisition of identification instruments are complementary. Exact computation refutes this: the coupling term is strictly negative when acquisition is cheap and zero when the option is unused — detection and acquisition are *substitutes* in the natural parameterization, robust across a payoff variant where identity is payoff-relevant. Monitoring is most valuable for agents that represent the composite hypothesis but cannot independently verify.

**Quotient view.** Every evidence statistic is invariant on likelihood-equivalence classes; payoffs factoring through the quotient make beyond-quotient identification worthless, and detection is learning a coarse quotient variable. This connects Phase X (resource-graded access: Θ(n) vs Θ(n²)), [Phase XII](../research/phase-xii.md) abstraction limits, and the "known unknowns" of [identifiability](identifiability.md).

**Honest scope.** General T1 is a two-line posterior-invariance argument; T2 is a definition plus computed instance; T3 is a model-level quantitative finding whose sign is not proved universal. Prior art (change detection, value of information, decision theory under misspecification, endogenous model expansion, adaptive-design detection limits) covers the ingredients; the architecture-relative trichotomy and substitution direction were not found in a 2026-11-28 scan. No foundational breakthrough; see [Phase XX](../research/phase-xx.md) for the full assessment and reopening criteria.

Related: [identifiability](identifiability.md), [experimental invention](experimental-invention.md), [normative autonomy](normative-autonomy.md), [current state](current-state.md).
