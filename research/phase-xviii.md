# Phase XVIII — Can intelligence discover the means of discovery itself?

> Historical excerpt from the preserved conversation. Phases II–XV are summaries, not verbatim. This is not a new proof or independent verification.

The previous investigation established that an intermediate measurement can turn an exponentially difficult scientific discovery problem into a tractable sequence of experiments.

But that result concealed a major assumption: the scientist was given the right instrument.

I have now included the cost of discovering that instrument.

The result is a mathematical threshold separating environments where inventing a measurement mechanism is advantageous from environments where searching for that mechanism is as difficult as the original scientific problem.

1. The experimental bootstrapping problem

Consider an unknown scientific process requiring r successive operations, each selected from A alternatives.

The correct sequence is x*=(x₁,…,x_r).

Without intermediate measurements, a scientist can only determine whether the complete sequence succeeds. There are A^r candidate sequences.

Now suppose the scientist can construct K candidate instruments.

Exactly one instrument detects whether an intermediate experimental stage has succeeded. The others provide no useful response.

However, even the correct instrument cannot detect anything until the first d stages have been executed successfully.

This creates a circular experimental difficulty:
- To discover the useful instrument, the scientist needs a sufficiently successful experiment.
- To efficiently discover a successful experiment, the scientist needs the useful instrument.

The scientist must overcome both problems without initially knowing the solution to either.

I treat instrument construction and testing as available experimental operations in this model. Actual engineering costs are not yet included.

2. An exact theorem for discovering the first useful signal

Let T denote the number of experimental queries. Each query can either test a complete experimental sequence or test a candidate instrument on a partially completed sequence.

Define D=min(A^r, KA^d).

Then the maximum worst-case probability of obtaining a first positive experimental signal is exactly P_signal*(T)=min(1,T/D).

Consequently, the minimum number of queries necessary to guarantee probability 1−δ of obtaining a positive signal is T*=ceil((1−δ)min(A^r, KA^d)).

Under a uniform distribution over possible sequences and instrument identities, the minimum expected time to obtain that first signal is E[T]*=(D+1)/2.

Proof

There are KA^r possible worlds, each specified by the correct sequence and the identity of the useful instrument.

A complete experimental test succeeds in exactly K of those worlds.

An instrument test performed at depth d succeeds in exactly A^(r−d) worlds. Testing at a greater depth cannot increase this number.

Before observing a positive signal, every experimental response is identical. Therefore, even an adaptive scientist follows a sequence of queries determined by its initial assumptions and randomness, rather than by informative feedback.

Each query can eliminate or expose at most max(K,A^(r−d)) possible worlds through a positive response.

The union bound gives P_signal(T)≤T max(K,A^(r−d))/(KA^r)=T/D.

The bound is attained by randomly enumerating either complete experimental sequences or instrument–prefix combinations, whichever requires fewer possibilities.

The expected-time result follows from the corresponding uniform search distribution.

This establishes that the advantage of scientific instrument discovery depends on how early a useful instrument can begin producing informative feedback.

3. When does inventing an instrument actually pay off?

After discovering the useful instrument and a successful prefix of length d, the scientist can identify the remaining operations individually.

Each subsequent operation can be identified in at most A−1 queries because eliminating all but one alternative establishes the correct choice.

An explicit strategy for completing and verifying the scientific process therefore requires at most T_complete≤min{A^r, KA^d+(r−d)(A−1)+1}.

The leading-order condition favoring instrument development is KA^d<A^r, or equivalently, d<r−log_A K.

This is an important qualification to our previous theory. An instrument that makes a problem tractable once available might nevertheless be prohibitively difficult to discover.

[Interactive calculator: four alternatives per stage; direct cost 4^r; instrument cost K×4^d+3(r−d)+1. Defaults r=10,d=2,K=64.]

For a ten-stage experiment with four alternatives per stage and 64 candidate instruments:
First detectable stage | Instrument-first query cost | Direct search
1 | 284 | 1,048,576
2 | 1,049 | 1,048,576
4 | 16,403 | 1,048,576
6 | 262,157 | 1,048,576
7 | 1,048,586 | 1,048,576

The usefulness of the instrument after discovery is not sufficient to determine its overall scientific value.

Its discoverability must also be considered.

4. Actual computational investigation

I implemented an exact decision-tree optimizer rather than relying exclusively on the two strategies described above.

The optimizer considers every permitted query, maintains the set of possible physical worlds, and chooses the query minimizing the remaining identification cost.

For a set of possible worlds V, the worst-case recurrence is J(V)=1+min_q max(J(V_q,0),J(V_q,1)).

The terminal condition is reached when every remaining possible world contains the same successful experimental sequence, regardless of instrument identity.

I also implemented the corresponding expected-cost optimization using exact rational arithmetic.

Seven configurations completed both the decision-tree optimization and exhaustive first-signal coverage verification.
Alternatives | Stages | Instruments | First detectable stage | Optimal worst-case identification queries | Optimal mean
2 | 2 | 1 | 1 | 2 | 2.00
2 | 2 | 2 | 1 | 3 | 2.25
2 | 2 | 3 | 1 | 3 | 2.25
2 | 3 | 1 | 1 | 3 | 3.00
2 | 3 | 2 | 1 | 5 | 3.875
2 | 3 | 2 | 2 | 7 | 4.375
3 | 2 | 1 | 1 | 4 | 3.333

The first-signal theorem held in every completed configuration.

The full identification problem is more complicated: optimal decision trees can combine instrument tests and direct experiments rather than committing exclusively to either strategy.

The computation evaluated 136,201 decision-tree states across the seven completed configurations. A larger configuration exceeded the execution time limit and is not included.

The distinction between identifying a correct sequence by elimination and physically observing its success is important. The table measures the former.

5. A more interesting mechanism: Inventing instruments through simpler scientific problems

The mathematical model reveals another possible strategy.

Instead of developing an instrument while attempting to solve the original scientific problem, an intelligence could deliberately construct a simpler auxiliary problem in which the instrument becomes easier to discover.

For example, suppose the same instrument works across two experimental environments:
- The difficult environment requires six successful preliminary stages before the instrument responds.
- The simpler environment requires only one successful preliminary stage.

For four alternatives per stage and 64 candidate instruments, direct instrument calibration requires searching 64(4^6)=262,144 instrument–prefix combinations.

Calibration in the simpler environment requires only 64(4)=256.

Once identified, the instrument can be transferred back to the difficult environment.

This still leaves the problem of reaching the detectable stage in the difficult environment, which requires at most another 4^6=4096 prefix tests.

Nevertheless, the combined procedure can reduce the instrument-discovery and initial-activation cost from 262,144 to approximately 4,352 queries.

[Diagram: investigate directly at cost 262,144 queries, or simpler experiment at cost 256 queries, transfer instrument, resume discovery.]

This is an example of an intelligence solving an auxiliary problem not primarily to obtain knowledge about that problem, but to acquire an experimental capability that changes the difficulty of another problem.

The mechanism depends critically on the instrument transferring correctly between the two environments.

It connects our research to transfer learning, experimental model systems, calibration and scientific analogical reasoning.

6. The serious philosophical implication

Most of our previous work has investigated the limitations imposed by an intelligence's existing evidence and actions.

This result suggests a different objective.

An intelligence can choose to investigate one problem because the process of investigating it changes what the intelligence will subsequently be capable of investigating.

That creates a distinction between two kinds of experimental value:
Informational value — What an experiment reveals about the current problem
Capability value — What an experiment makes possible in subsequent investigations

A calibration experiment might provide almost no direct information about an important scientific question while dramatically reducing the cost of answering it later.

This principle is not new in scientific practice. Researchers routinely develop methods, instruments and simplified experimental systems for precisely this purpose.

The research challenge is establishing a formal account of when the capability value of an experiment can be inferred before the intelligence understands the eventual scientific discovery.

7. Adversarial literature comparison

I found four research programs that pose substantial threats to originality.
- Provably Efficient RL with Rich Observations via Latent State Decoding — Du et al., 2019 (https://proceedings.mlr.press/v97/du19b.html): Shows how decoding intermediate observations can overcome difficult exploration problems.
- Kinematic State Abstraction — Misra et al., 2020 (https://proceedings.mlr.press/v119/misra20a.html): Learns useful representations of unknown latent states.
- What Should Be Observed for Optimal Reward in POMDPs?, 2024 (https://doi.org/10.1007/978-3-031-65633-0_17): Formally investigates the design of an agent's observation capabilities.
- Scaling Observation-aware Planning in Uncertain Domains, 2026 (https://arxiv.org/abs/2605.22364): Investigates computational methods for designing observation functions and sensor configurations.

The last two are especially relevant. They already treat the modification of observation capabilities as a mathematical decision problem.

Our particular bootstrapping theorem explicitly couples an unknown successful experimental sequence with an unknown useful observation mechanism. However, its proof uses elementary search and covering arguments.

I have not established that it constitutes a novel mathematical contribution.

8. What I would change about the research program now

We have completed eighteen phases. There is a risk that we continue generating increasingly specialized mathematical examples without developing a theory that fundamentally changes our understanding of intelligence.

I would impose a stronger requirement on the next investigation.

Consider an intelligence with an initial set of capabilities A₀. It can use these capabilities to acquire new ones: A₀→A₁→A₂→…

Can the resulting expansion of capabilities produce a qualitative change in the class of problems the intelligence can solve?

For example:
- Can capability acquisition be self-accelerating?
- Are there fundamental thresholds below which an intelligence cannot initiate that process?
- Can an intelligence recognize which new capabilities are worth acquiring without already possessing those capabilities?
- Can it transform an exponentially difficult family of scientific problems into a tractable family through a sequence of independently discoverable experimental inventions?

The present theorem provides a small mathematical example of a capability-acquisition threshold.

The larger objective is a theory of recursive epistemic capability expansion—not recursive improvement of neural network intelligence, but improvement in the means through which an intelligence establishes knowledge.

This would connect our previous work on memory, experimentation, representation, verification and scientific self-correction into a single research problem.

We have made verifiable progress on the restricted search problem in this phase. We have not established a general mechanism of autonomous instrument invention or a foundational breakthrough. The next substantive advance needs to explain cumulative capability expansion rather than another isolated experimental advantage.

----------------------------------------------------------------------
