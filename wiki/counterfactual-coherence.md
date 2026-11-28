# Simultaneous maximal coupling and counterfactual coherence

Given categorical distributions p_i, pairwise maximal equality requires all events for a shared label to be nested by their probability. Threshold layers form a conflict graph: two layers conflict if they cover a common evidence context. Feasibility is membership of layer weights in the stable-set polytope. A three-colorability reduction gives NP-completeness even for uniform distributions on three labels; specified incidence-pair excess disagreement equals |E|-Max3Cut(G). See [C09](claims.md#c09).

When all threshold supports are connected on a given context tree, a root-ordered shared-interval allocation constructs a global coupling, with <=L+1 interval cells. Independent Markov gluing fails: p0=(1/2,1/2,0), p1=(0,1,0), p2=(0,1/2,1/2) gives endpoint agreement 1/4 rather than the attainable 1/2. See [C10](claims.md#c10).

Historical experimental checks: 220 LP comparisons (161 feasible, 59 infeasible), 1,099 graphs, 56 incidence LPs, 328 exact tree checks. Details and prior-art links are in the [recovered report](../raw/2026-11-28-counterfactual-coherence.md). No new Lean build for these statements. Angel–Spinka, hypergraph contextuality and multimarginal transport substantially overlap the mathematical topic; priority of the specific reduction is not established.

**Why the apparent foundational result stalls:** individually correct posteriors do not require a particular coupling of *samples* across mutually exclusive contexts. The additive-score invariance argument on [normative autonomy](normative-autonomy.md) shows why this additional objective is not justified by accuracy alone. It is therefore not a contradiction of Bayes or a fundamental cognitive limit. Future work must first establish a task-relevant reason to care about joint choices, not merely optimize a novel objective.

Related: [epistemic memory](epistemic-memory.md), [agent coupling](agent-coupling.md), [contradictions](contradictions.md).
