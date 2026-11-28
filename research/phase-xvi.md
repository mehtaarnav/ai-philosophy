# Phase XVI — Learning which evidence can be trusted

> Historical excerpt from the preserved conversation. Phases II–XV are summaries, not verbatim. This is not a new proof or independent verification.

The previous investigation assumed that an intelligence knows how systematic errors propagate through its verification mechanisms.

I have now removed that assumption within a finite mathematical model.

The result is constructive: an intelligence can discover a valid method of combining fallible measurements without knowing their individual error mechanisms, and without possessing a known error-free reference.

However, this requires a distinction between assumptions that can be corrected through experimentation and assumptions that cannot be validated using the same experimental system.

1. Learning the structure of systematic errors

Recall our previous three-reference system:
r₁=c⊕q₁; r₂=c⊕q₂; r₃=c⊕q₁⊕q₂.

Here, c represents a physical fact that the scientist wants to establish, while q₁,q₂ represent unknown systematic errors.

Previously, the scientist knew that combining the three measurements would eliminate both errors.

Now suppose the scientist does not know those equations.

It only knows that it can modify experimental conditions in ways that change the systematic errors while leaving the underlying physical fact unchanged.

More generally, let y_j=c1+Lq_j, where all operations occur over F₂.

The scientist does not know:
- The correct conclusion c.
- The sensitivity matrix L.
- The systematic error values q_j.
- Which references share particular systematic errors.

Can the scientist discover a reliable inference mechanism from the measurements alone?

2. Constructing knowledge through controlled variation

Suppose changing experimental conditions produces the following observations:
Experiment | Reference A | Reference B | Reference C
1 | 0 | 0 | 1
2 | 0 | 1 | 0
3 | 1 | 0 | 0
Every reference changes its answer across experimental conditions.
Combine the three experimental observations:
(0,0,1)⊕(0,1,0)⊕(1,0,0)=(1,1,1).
Inferred physical conclusion: c=1.

The scientist has not identified the individual error mechanisms. Nor has it demonstrated that any particular instrument is reliable.

Instead, it has found a combination of experimental observations that cancels the unknown systematic errors.

The mathematical object enabling this inference is the affine hull of the observations.

3. An exact theorem for discovering reliable conclusions

Let the unknown systematic-error subspace be U=im(L) ⊆ F₂^m, with dimension r. Assume that 1∉U.

This excludes systematic errors capable of perfectly mimicking a change in the physical conclusion across every reference.

Under randomized experimental conditions, suppose each observation is independently and uniformly distributed over c1+U.

Define the affine hull of the collected observations: A_k=aff(y₁,…,y_k).

The inference procedure is:
ĉ=0 if 0∈A_k; 1 if 1∈A_k; undetermined otherwise.

This procedure never returns an incorrect conclusion under the stated assumptions.

It does not require knowing U, L, or even the dimension r.

Exact minimax result

Let R_(r,k) be the rank of a uniformly random binary matrix with r rows and k−1 columns.

For an agent required to return a binary answer after k experiments, I obtain the exact minimax probability of error:
P_error* = 1/2(1−E[2^(R_(r,k)−r)]).

The optimal procedure returns the certified conclusion whenever possible and otherwise guesses uniformly.

This establishes the precise experimental cost of reaching a reliable physical conclusion without knowing the individual systematic-error dependencies.

4. Proof

The affine hull can be written as A_k=y₁+D_k, where D_k=span{y₂−y₁,…,y_k−y₁}.

Because the observations lie in c1+U, D_k⊆U.

Conditional on D_k having dimension R, its size is 2^R.

The unknown nuisance component of the first observation is uniformly distributed over U and independent of the differences. Consequently,
Pr[c1∈A_k | R]=2^(R−r).

The opposite conclusion cannot belong to the affine hull because 1∉U.

This establishes the probability of obtaining a correct certificate.

For optimality, place a uniform prior over admissible r-dimensional nuisance subspaces and over the two possible conclusions.

Whenever neither candidate conclusion belongs to the observed affine hull, both conclusions are compatible with the same number of admissible nuisance subspaces.

Their posterior probabilities are therefore identical.

No inference procedure can achieve conditional accuracy exceeding 50% on these ambiguous observations.

Averaging establishes the minimax formula.

5. Actual computational verification

I independently enumerated the admissible nuisance subspaces, physical conclusions and experimental observation sequences using Python and exact rational arithmetic.
Model configurations checked: 15
Observation-sequence cases: 15,280
Disagreements with minimax formula: 0

These checks cover systems containing three or four references, nuisance dimensions from one through three, and up to three experimental observations.

I then evaluated the exact error formula for larger systems.
[Chart data: experiments beyond r | r=4,8,16 error %]
0 | 29.972, 30.483, 30.516
1 | 18.776, 19.441, 19.484
3 | 5.546, 5.851, 5.871
6 | 0.727, 0.772, 0.775
7 | 0.365, 0.388, 0.389

A simpler analytical bound is P_error*≤(2^r−1)/2^(k+1).
Therefore, r+6 randomized experiments suffice for greater than 99% identification accuracy.

The number of necessary experiments depends on the dimensionality of systematic uncertainty, rather than directly on the number of instruments.

6. Extending beyond uniformly randomized experiments

Uniformly manipulating systematic errors is an unrealistic assumption in many scientific environments.

Fortunately, a weaker guarantee is possible.

Suppose every nonzero linear functional ℓ on U satisfies Pr[ℓ(q)=0]≥η, where q now represents the effective nuisance vector in U.

This means that experimental variation can escape every affine hyperplane that excludes the nuisance origin.

The probability of failing to obtain a certificate after k independent experiments satisfies P_undetermined≤(2^r−1)(1−η)^k.

The proof follows because an affine hull excluding the origin must lie inside at least one hyperplane of the form ℓ(q)=1.

A union bound over those hyperplanes establishes the result.

The constructive implication is that a scientist does not need to know precisely how its experiments perturb every systematic error. But its experimental repertoire must be sufficiently expressive to avoid permanently preserving an unknown error.

7. The fundamental obstacle: A scientist cannot certify everything

There is still a major unresolved assumption.

What if the measurement system contains an additional unknown, invariant systematic bias? y_j=c1+b+Lq_j.

Consider these two physical worlds:
Physical conclusion: World A c=0; World B c=1
Invariant bias: World A b=0; World B b=1
Variable systematic errors: both Lq_j
Observable measurements: both Lq_j

Every possible experiment produces identical observations.

The true physical conclusion differs.

No quantity of experimental variation, computation, internal debate or additional measurements can resolve this ambiguity within the available experimental system.

This creates an important separation.
[Diagram: Variable systematic errors — learn and cancel experimentally. Invariant common-mode error — requires a new kind of experimental access.]

An intelligence can learn the structure of errors that its actions can expose. It cannot generally learn the structure of errors that remain invariant under all those actions.

This is not a limitation of the particular inference algorithm. It is an identifiability limitation.

8. The connection to the epistemological regress problem

Classical epistemology asks how a justification can itself be justified.

Our construction gives a restricted operational account of that problem.

The agent begins with fallible instruments. By varying experimental conditions, it discovers combinations of measurements that remain reliable despite unknown errors.

It does not require complete knowledge of every intermediate mechanism.

However, the inference still depends on an assumption about the permissible structure of systematic uncertainty.

This is closely related to Hasok Chang's account of epistemic iteration in Inventing Temperature: Measurement and Scientific Progress (https://academic.oup.com/book/5530), published in 2004. Chang describes how scientific systems can progressively correct and enrich initially accepted knowledge without first establishing an absolutely certain foundation.

Our model gives a mathematical example of such progress—and identifies a specific kind of error that the process cannot correct.

9. Originality assessment

The closest existing research is more technically developed than general AI philosophy.
- Fault Diagnosis in Dynamical Systems (https://doi.org/10.1146/annurev-control-030123-015422): Learning unknown fault signatures and constructing diagnostic filters.
- Data-Driven Fault Isolation in Linear Time-Invariant Systems (https://arxiv.org/abs/2509.01347): Learning nullspace-based diagnostic mechanisms from experimental data.
- Causal Inference Using Invariant Prediction (https://doi.org/10.1111/rssb.12167): Exploiting changes across experimental environments to identify invariant relationships.
- Calibration: Modelling the Measurement Process (https://www.sciencedirect.com/science/article/abs/pii/S0039368117302108): Iterative correction of measurement models and their supporting assumptions.

The broader mathematical mechanisms are established. I have not identified the exact finite minimax formula above in the literature searched, but this is not sufficient evidence of novelty.

10. The larger research opportunity: Intelligence as the ability to break observational equivalence

Our investigations increasingly point toward a common structural problem.

Two fundamentally different worlds can appear identical to an intelligence because its existing concepts, measurements and actions do not distinguish them.

Represent that relationship by w₁∼_A w₂ whenever every experiment available through the agent's action repertoire A produces indistinguishable evidence in the two worlds.

Ordinary learning operates within that constraint.

A more ambitious capability would involve inventing new actions that break previously unavoidable observational equivalences.

This gives us a concrete hierarchy:
Reasoning — Extract conclusions from existing evidence
Learning — Acquire evidence through existing actions
Scientific discovery — Identify previously unknown relationships
Conceptual revision — Introduce new distinctions
Experimental invention — Create actions that make previously inaccessible distinctions empirically accessible

The fifth capability is the one I now consider most important.

Instead of assuming an intelligence possesses a fixed set of experiments, we should investigate whether it can construct new experimental operations from physical components, and whether those operations systematically expand the class of truths it can establish.

That would connect intelligence with the invention of instruments, scientific revolutions, causal discovery and the physical limits of knowledge.

We have established an exact result for learning reliable inference mechanisms under unknown systematic-error dependencies. We have not established a foundational breakthrough. The more ambitious problem now is understanding the mechanism by which intelligence expands its own experimental capabilities, rather than merely optimizing capabilities supplied to it.

----------------------------------------------------------------------
