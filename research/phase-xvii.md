# Phase XVII — The complexity of inventing scientific experiments

> Historical excerpt from the preserved conversation. Phases II–XV are summaries, not verbatim. This is not a new proof or independent verification.

This investigation produced a mathematical connection between the reversibility of physical operations and the difficulty of discovering previously unknown experimental capabilities.

The result goes beyond our previous work on observational equivalence. Rather than assuming that an intelligence already knows which experiment can distinguish two scientific explanations, we now investigate how difficult it is to discover such an experiment.

I have derived near-matching upper and lower bounds, constructed an experimental discovery algorithm, and computationally checked the underlying mathematical components.

1. Two fundamentally different kinds of experimental invention

Imagine an artificial scientist possessing a collection of physical instruments and operations.

It can combine these operations in ways that nobody has previously attempted.

There are two possibilities.
- Latent experimental discovery: An informative experiment can already be constructed from available operations, but the scientist has not discovered how.
- Expansion of experimental capability: No combination of existing operations can distinguish the competing scientific explanations. A genuinely new physical operation or instrument is necessary.

These problems should not be conflated.

If two possible worlds produce identical observations under every sequence of existing operations, then every adaptive experiment constructed exclusively from those operations also produces identical observations.

The proof follows inductively: identical observations cause the same adaptive policy to select the same subsequent operations.

Better reasoning alone cannot break that equivalence.

This observation has substantial precedent in automata theory, contextual equivalence and operational semantics.

The more interesting question is what happens when a distinguishing experiment exists, but discovering it is extraordinarily difficult.

2. A new mathematical model of experimental discovery

Consider an unknown physical system with at most S internal states.

The scientist has access to:
- a reversible operations, each acting as a permutation of the physical states.
- B potentially irreversible operations.
- A measurement that reveals whether a scientifically significant phenomenon has occurred.
- The ability to restart the experiment using a fresh, identically prepared specimen.

The scientist does not know the internal states or the transformation performed by each operation.

Reversible operations generate collections of mutually accessible states, which I will call reversible orbits.

Irreversible operations can move the specimen between these orbits.
[Diagram: three reversibly accessible orbits, connected by potentially irreversible transitions, leading to previously undiscovered phenomenon.]

Let r denote the minimum number of irreversible operations required to reach the phenomenon.

Importantly, r is not the total length of the experiment. Arbitrarily many reversible operations may be necessary between irreversible transitions.

The research question is whether r fundamentally governs the difficulty of scientific discovery.

3. The central theorem

Define P(n,r)=max_{s₁+…+s_r=n, s_i≥1} ∏_{i=1}^r s_i.

This is the largest product obtainable by partitioning n into r positive integers.

Writing n=qr+j, 0≤j<r, gives P(n,r)=q^(r−j)(q+1)^j.

Under the experimental model above, for 1≤r≤S−2, I obtain the following worst-case bounds on the number of experimental trials required to discover a reachable phenomenon with probability at least 1−δ:
T*≥(1−δ)B^r P(S−2,r)
and T*≤ceil(4B^r P(S−1,r) ln(1/δ)).

The upper bound is achieved by a constructive randomized experimental policy.

Each trial requires only polynomially many physical operations in S, a and r.

Because P(S−1,r)≤2P(S−2,r), the upper and lower trial-count bounds differ by only a constant factor for fixed reliability.

Thus, under the specified assumptions, T*=Θ(B^r P(S−2,r)).

The key quantity is not merely the size of the experimental system.

It is the number and structure of the irreversible decisions separating the scientist from the undiscovered phenomenon.

4. What the theorem reveals

Consider a physical system with just 22 possible internal states.

There are two potentially irreversible operations available.

The following table shows the worst-case number of distinct hidden experimental pathways in our lower-bound construction.
Required irreversible transitions | Hidden experimental pathways
1 | 40
2 | 400
4 | 10,000
5 | 32,768
10 | 1,048,576
20 | 1,048,576

The physical system remains extremely small throughout.

What changes is the structure of the interventions needed to expose the phenomenon.

An intelligence capable of extraordinary reasoning may still need hundreds of thousands of physical trials if unsuccessful experiments provide no intermediate information.

A more surprising consequence

Even a single potentially irreversible operation can produce exponential experimental difficulty.

When B=1, the number of possible pathways is governed by the maximum product of integer partitions.

Allowing the number of irreversible transitions to vary gives worst-case scaling of T*=Θ(3^(S/3)) for fixed reliability.

The scientist does not need hundreds of different operations for discovery to become extraordinarily difficult.

One irreversible operation, repeatedly applied under different physical conditions, is sufficient.

5. Constructing the lower-bound environment

I constructed a family of physical systems containing several successive experimental stages.

Each stage has s_i reversible configurations. Exactly one combination of configuration and irreversible operation advances the experiment.

Every other choice permanently destroys that specimen's ability to exhibit the phenomenon.
[Diagram: each stage contains a hidden successful configuration; an incorrect irreversible operation destroys remaining experimental opportunity.]

There are D=B^r ∏ s_i possible hidden pathways.

Before a successful experiment occurs, every observation is identical.

Therefore, each experimental trial can eliminate at most one candidate pathway.

For an arbitrary randomized scientist performing T trials, at least one physical system must satisfy P_success≤T/D.

This argument does not restrict the intelligence's computational resources or reasoning abilities.

Maximizing the number of hidden pathways subject to the available number of states establishes the lower bound.

The basic mechanism is related to established combination-lock constructions in reinforcement learning and automata learning.

The potentially distinctive result is the dependence on the number of irreversible transitions and reversible-orbit sizes, together with the matching general upper bound.

6. A constructive experimental discovery algorithm

The scientist does not need to know which configurations or irreversible operations are correct.

It can employ the following strategy:
1. Explore the current reversible orbit through randomly selected reversible operations.
2. Continue until its physical configuration is approximately uniformly distributed within that orbit.
3. Select an irreversible operation uniformly at random.
4. Repeat the reversible exploration in the resulting orbit.
5. Restart with a fresh specimen if no phenomenon is detected.

The underlying mathematical advantage comes from the fact that reversible operations induce a doubly stochastic random walk.

Even when the scientist does not know the individual inverse operations, the finite permutation structure prevents the random walk from permanently losing access to states within the orbit.

Mixing guarantee

Let K be the lazy transition operator formed from a reversible operations:
K=1/2 I+1/(2a) Σ_{i=1}^a G_i.

For an orbit containing s states and any zero-mean function f, I obtain the elementary contraction bound
||Kf||₂²≤(1−1/[2as(s−1)])||f||₂².

Consequently, the scientist can approximately sample a uniformly distributed configuration using O(aS² log(S/ε)) operations.

This is polynomial in the size of the system.

For an experimental pathway passing through distinct reversible orbits of sizes s₁,…,s_r, the probability of selecting the correct configuration and irreversible operation at every stage is at least 1/(2B^r∏s_i), using sufficiently accurate mixing.

An additional reversible exploration reaches the phenomenon with probability at least one-half.

Combining these results gives a per-trial discovery probability of at least 1/[4B^rP(S−1,r)].

Independent repetitions establish the upper bound.

7. Computational verification

I executed three independent computational checks during this investigation.
- Hidden physical world–experiment combinations: 22,984. Verified that each constructed trial identifies only its corresponding hidden pathway.
- Integer-partition optimization problems: 120. Verified the optimal balanced-product formula through exhaustive enumeration.
- Transitive two-generator permutation systems: 455. Verified the proposed contraction inequality numerically using singular-value calculations.
No detected violations across the tested cases.

These computations verify components of the mathematical argument. They do not constitute a physical experiment or establish publication-level novelty.

8. A constructive principle for artificial intelligence

The research now suggests that an intelligence should sometimes prioritize changing its experimental capabilities over acquiring additional observations.

Consider an environment containing ten irreversible experimental stages, each with two possible configurations and two possible irreversible operations.

Without intermediate experimental feedback, the possible pathways number 4^10=1,048,576.

Suppose the intelligence can invent an instrument that reveals whether it has successfully reached the next stage.

It can now investigate one stage at a time.

In this particular model, learning all successful transitions requires at most 4×10=40 stage tests, assuming it can restart and reproduce previously discovered successful prefixes.

Reduction: 26,214× in candidate tests, excluding the cost of inventing the instrument and reproducing earlier experimental stages.

This is not an increase in reasoning intelligence.

It is a transformation of the epistemic problem itself.

The new instrument turns a globally coupled discovery problem into a sequence of locally resolvable problems.

That suggests a more ambitious research hypothesis:

A highly capable intelligence should be able to recognize when improving its experimental interface is more valuable than continuing to optimize its reasoning through the existing interface.

9. The serious literature challenge

I found several existing research programs that substantially overlap with this investigation.
- There Is No Turning Back: Reversibility-Aware Reinforcement Learning, 2021 (https://arxiv.org/abs/2106.04480): Explicitly studies using reversibility to improve exploration.
- Sensitivity of Mixing Times in Eulerian Digraphs (https://arxiv.org/abs/1603.05639): Establishes polynomial random-walk bounds underlying reversible exploration.
- On the Statistical Query Complexity of Learning Semiautomata, COLT 2026 (https://proceedings.mlr.press/v336/giapitzakis26a.html): Investigates learning hidden permutation-based systems through random walks.
- REVERSAL-BENCH, September 2026 (https://arxiv.org/abs/2609.17745): Investigates learning failures caused by irreversible transitions and unavailable resets.
- Designing Physics Experiments with Artificial Intelligence, 2026 (https://www.nature.com/articles/s41586-026-10898-6): Reviews AI-driven invention of experimental hardware and entirely new experimental configurations.
- Discovery Tools: How Powerful New Scientific Methods and Instruments Emerge and Catalyze Innovation, 2026 (https://doi.org/10.1093/pnasnexus/pgag107): Directly addresses treating method and instrument invention as a scientific objective.

The broader ideas of reversibility-aware exploration and instrument invention are therefore not original.

I did not locate the exact irreversible-depth trial-complexity theorem derived above in the literature examined. Its originality remains unverified, and its proof has not received independent mathematical review.

10. The larger research program is becoming more precise

Across seventeen investigations, a common distinction has emerged.
Conventional intelligence research | Our emerging research question
How should an agent solve a problem? | How can an agent transform the problem into a more solvable one?
How should it acquire information? | How can it change what information is physically accessible?
How should it learn a representation? | How can it discover the limitations of its representation?
How should it verify conclusions? | How can it construct new verification mechanisms?
How should it optimize decisions? | How can it preserve and expand its future decision-making capabilities?

The opportunity is not to argue that intelligence uses tools. That is established.

It is to develop a quantitative theory of how intelligence transforms the computational and physical difficulty of acquiring knowledge.

Our present theorem provides a restricted mathematical example of such a transformation.

11. The next decisive research problem

The intermediate instrument in Section 8 was supplied by the mathematician.

A truly autonomous intelligence must discover that such an instrument is needed, determine what it should measure, and construct it without already knowing the hidden experimental pathway.

This is a substantially harder problem.

The next objective is to determine whether an intelligence can infer the structure of its own ignorance from failed experiments, and use that structure to design an instrument that changes an exponentially difficult discovery problem into a polynomially difficult one.

That would go beyond optimizing existing experiments. It would address the invention of the means of discovery itself.

Research status: We have a constructive algorithm, near-matching complexity bounds and actual computational checks. We still do not have a verified foundational breakthrough. The important remaining challenge is whether an intelligence can autonomously discover the interventions that change the complexity of its own intellectual problems.

----------------------------------------------------------------------
