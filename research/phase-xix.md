# Phase XIX — A mathematical threshold for cumulative scientific discovery

> Historical excerpt from the preserved conversation. Phases II–XV are summaries, not verbatim. This is not a new proof or independent verification.

I have obtained a general result explaining when a sequence of scientific inventions can transform an exponentially difficult discovery problem into a polynomially difficult one.

The important finding is that the number of capabilities an intelligence acquires is less important than where those capabilities occur within the structure of its unresolved problems.

An intelligence could continually acquire useful capabilities and still encounter an exponentially difficult barrier that prevents further progress.

1. A model of recursive capability expansion

Consider a scientific discovery requiring r successive experimental operations, with A alternatives at each stage.

Initially, the intelligence can verify only the final outcome. It must potentially investigate A^r experimental sequences.

However, it can discover instruments that verify intermediate stages.

Let those stages occur at depths 0=d₀<d₁<…<d_K<d_(K+1)=r.

Define the gaps between successive verification capabilities: g_i=d_i−d_(i−1).

Each acquired instrument allows the intelligence to establish a successful experimental prefix before investigating the next unresolved portion.

[Diagram: Without intermediate verification, one large, unresolved discovery problem. With cumulative verification capabilities, smaller, independently resolvable problems.]

The intelligence has not necessarily become better at reasoning. It has changed the structure of the discovery problem.

2. An exact complexity theorem

Suppose each verification query determines whether a proposed experimental prefix is correct.

Then the optimal deterministic worst-case number of queries needed to identify the complete experimental sequence is exactly T*=Σ_(i=1)^(K+1)(A^g_i−1).

This is an exact result, not merely an upper bound achieved by sequential experimentation.

No adaptive strategy combining queries at different depths can improve the worst-case query count.

The fundamental consequence

Let g_max=max_i g_i. Then A^g_max−1≤T*≤rA^g_max.

For fixed A, the discovery problem remains polynomially tractable as r increases if and only if g_max=O(log r).

The largest unresolved gap governs tractability.

Acquiring many scientific capabilities does not guarantee cumulative progress if those capabilities leave a sufficiently large unresolved region.

3. Two equally capable scientists can have radically different discovery prospects

Consider an experimental process containing 24 stages, four alternatives at each stage, and five intermediate verification instruments.

Both scientists possess the same number of instruments.

Scientist A has verification capabilities distributed approximately evenly throughout the process.

Scientist B has acquired all five capabilities near the beginning.

[Interactive calculator: defaults r=24,K=5,A=4. Balanced gaps [4,4,4,4,4,4]; clustered gaps [1,1,1,1,1,19]. Cost Σ(A^g−1); actual computation uses equal-cost model. Instrument fabrication and execution costs excluded.]

The scientists possess equal numbers of capabilities, but their discovery prospects differ by approximately 180 million times in the default example.

The distinction is structural rather than quantitative.

4. Extending the theorem to expensive scientific instruments

The previous result assumes every instrument costs the same amount to use.

That is unrealistic. Some measurements may require days of experimentation, expensive equipment or destructive specimen preparation.

Suppose a query at experimental depth d costs c_d.

Let D denote the available verification depths, including the final verification at depth r.

I obtain the following exact optimal worst-case cost:
C*=(A−1) Σ_(s=1)^r min_(d∈D,d≥s)(c_d A^(d−s)).

This characterizes the optimal use of intermediate capabilities even when the agent can adaptively mix experiments with different costs.

Constructive optimal strategy

Starting from a verified experimental prefix of length k, select the next verification depth according to d*=arg min_(d∈D,d>k) c_d A^d.

Resolve the corresponding experimental prefix, then repeat the procedure.

Surprisingly, the optimum does not necessarily involve using the earliest available instrument.

Skipping an intermediate instrument can be optimal if its experimental cost outweighs the reduction in uncertainty it provides.

For a binary four-stage process:
Cost of successive instruments | Optimal verification depths | Worst-case cost
1,1,1,1 | 1,2,3,4 | 4
100,1,1,1 | 2,3,4 | 5
1,100,1,1 | 1,3,4 | 5
1,2,4,8 | 1,2,3,4 | 15
10,10,10,1 | 4 only | 15

The final example demonstrates a situation where ignoring every intermediate scientific capability is optimal.

More observability is useful only insofar as its benefits justify its costs.

5. Proof of the weighted theorem

Represent every possible experimental sequence as a leaf of a complete A-ary tree of depth r.

Each permitted query determines whether the correct sequence belongs to a particular subtree.

Consider an adversary that always returns a negative response whenever doing so leaves at least one possible correct sequence.

At termination, one leaf remains.

Every other leaf must have been excluded by negative experimental responses.

Along the path to the surviving leaf, there are A−1 sibling subtrees at every depth s.

To eliminate one such subtree using measurements at depth d≥s, the scientist must exclude A^(d−s) subtrees, each costing c_d.

Even mixing measurements at different depths cannot reduce the covering cost below min_(d≥s) c_d A^(d−s).

Summing across the sibling subtrees establishes the lower bound.

For the matching upper bound, select the available depth minimizing c_d A^d. Enumerate the possible experimental prefixes at that depth until the correct prefix is determined.

The maximum incurred cost is c_d(A^(d−k)−1).

Repeating this procedure achieves the lower bound exactly.

This proves optimality.

6. Removing knowledge of which instruments are useful

The preceding theorem still gives the scientist knowledge of what each instrument measures.

To investigate autonomous capability discovery, I removed that information.

Suppose:
- The scientist possesses K candidate instruments.
- Each instrument detects progress at an unknown intermediate depth.
- The instrument identities and detectable depths are unknown.
- Incorrect instrument–prefix combinations always produce a negative response.

The scientist progressively searches for a positive signal at increasing experimental depths.

If the actual gaps are g₁,…,g_(K+1), a constructive universal search strategy requires no more than T≤K Σ_(i=1)^(K+1) Σ_(h=1)^g_i A^h.

This implies T=O(Kr A^g_max) for fixed A.

Combining this with the previous lower bound yields an important conclusion:

Even when an intelligence does not know which available instruments are useful or where they become useful, cumulative capability discovery remains polynomially tractable if the largest unresolved gap grows only logarithmically.

The cost of learning the instrument identities introduces a polynomial overhead rather than necessarily restoring exponential difficulty.

This is a constructive result, although the candidate instruments themselves must already be available to test.

7. Actual computational verification

I implemented an independent minimax decision-tree optimizer that evaluates all informative queries and computes the exact optimal worst-case experimental cost.

The optimizer does not assume that the derived weighted formula is correct.

Weighted experimental configurations: 75
Decision-tree states evaluated across configurations: 18,561
Unknown-instrument experimental worlds tested: 439
Disagreements with derived bounds: 0

The exact weighted optimization covered small binary and ternary experimental trees. Larger decision-tree enumerations exceeded the execution time limit and were excluded. All reported checks completed successfully.

These calculations support the mathematical results. They do not establish their originality or demonstrate that the mechanism generalizes to actual scientific environments.

8. Comparison with established research

The literature investigation identified a particularly serious overlap that must be acknowledged.
- On the Tree Search Problem with Non-Uniform Costs (https://arxiv.org/abs/1404.4504): Direct mathematical precedent for finding optimal weighted experimental queries in tree-structured hypothesis spaces.
- Approximation Strategies for Generalized Binary Search in Weighted Trees (https://arxiv.org/abs/1702.08207): Establishes complexity and approximation results for broader weighted tree-search problems.
- Confidence-Based Progress-Driven Self-Generated Goals for Skill Acquisition (https://pmc.ncbi.nlm.nih.gov/articles/PMC3840616/): Explicitly investigates autonomous acquisition of skills that support subsequent skill acquisition.
- Necessary and Sufficient Oracles: Toward a Computational Taxonomy for Reinforcement Learning, COLT 2025 (https://proceedings.mlr.press/v291/rohatgi25b.html): Investigates how available computational oracles determine the difficulty of reinforcement learning.
- Active Learning of Parameterized Skills (https://proceedings.mlr.press/v32/silva14.html): Investigates selecting training tasks to acquire capabilities efficiently.

The weighted theorem derived here concerns a restricted, highly symmetric instance of an established mathematical problem.

I have not found the exact formula in the sources examined, but it should not be presented as a fundamentally new mathematical framework.

Likewise, recursively acquiring skills is already an explicit objective of developmental robotics and reinforcement learning.

9. A more ambitious hypothesis about intelligence

Our cumulative investigation suggests a distinction between three forms of progress.

Computational progress — Solve the same problem using fewer computational operations.
Informational progress — Acquire additional evidence about the same problem.
Structural progress — Change the available operations or observations so that the problem belongs to a more tractable class.

The third category is the most interesting for our original research objective.

A scientific instrument can transform the complexity of discovery. A mathematical representation can transform the complexity of reasoning. A new conceptual distinction can transform the complexity of explanation.

These may be different instances of a more general phenomenon: intelligence acting on the structure of its own problems.

But we still need to establish whether a common mathematical theory of these transformations exists, rather than merely observing their similarity.

10. The next decisive challenge

Every discovery model we have investigated still assumes that the intelligence possesses some initial structure specifying the available instruments, possible experiments or relevant hypotheses.

We have progressively relaxed those assumptions, but have not eliminated them.

The next substantive problem is whether an intelligence can discover useful problem decompositions without being supplied intermediate verification stages.

For a general unknown function f(x₁,…,x_n), can the intelligence determine whether there exists a representation in which the problem decomposes into smaller, independently tractable problems?

And can it discover that representation without first solving the original problem?

This connects scientific instrument invention with computational complexity, causal modularity, circuit decomposition and mathematical abstraction.

It is substantially closer to a general mechanism of intelligence than the current prefix-search model.

Current assessment: We have obtained an exact weighted complexity theorem, a constructive capability-discovery algorithm, a polynomial-versus-superpolynomial threshold and independently verified numerical results. The mathematics is promising but closely related to established tree-search and skill-acquisition research. We have not yet established the foundational breakthrough we are seeking.

----------------------------------------------------------------------
