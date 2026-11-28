# Where an Independent Researcher Could Still Make a Foundational Breakthrough in AI Philosophy

## Executive conclusion

The most important conclusion of this investigation is negative: **there is no obvious, untouched “big question” in AI philosophy waiting for an independent researcher to notice it.** Machine consciousness, understanding, agency, intentionality, self-knowledge, scientific discovery, AI identity, interpretability, collective agency, and human–AI epistemology are all now active research programs involving philosophers, cognitive scientists, ML researchers, and frontier laboratories. Oxford has explicitly built a “philosophy-to-code” program around reason, agency and autonomy; Eleos and NYU are developing technical and philosophical accounts of digital minds; Anthropic is experimentally studying internal representations and introspection; DeepMind is publishing on consciousness, world models, AGI/ASI and artificial scientific discovery; and OpenAI is studying monitorability, model internals, agent behavior and AI-accelerated research. That changes the independent-research strategy. The viable route is **not to choose a grand philosophical noun—“consciousness,” “agency,” “understanding”—and produce a new verbal theory of it.** The strongest historical breakthroughs examined here instead compressed a vague intellectual problem into a structure that forced nature or logic to answer: Gödel converted questions about formal completeness into formally constructed undecidable sentences; Turing replaced informal notions of effective calculation with a precise machine model and diagonal argument; Shannon deliberately separated communication capacity from semantic meaning and quantified the former; Bell translated an interpretive dispute into an experimentally discriminating inequality; Nash found an equilibrium concept for strategic interaction and proved existence under general conditions. My strongest finding is therefore methodological:

> **The highest-leverage independent opportunity is to find a philosophical predicate currently being debated verbally—understanding, agency, identity, evidence, introspection—and prove either an identifiability theorem, an impossibility theorem, or a representation theorem showing exactly when that predicate can and cannot be inferred from an artificial system.**

That strategy remains comparatively resistant to compute advantages because the decisive object is a theorem, counterexample, or conceptual reduction rather than a larger experiment. Frontier laboratories can subsequently validate or extend such a result, but they do not possess a structural monopoly on discovering it.

After screening twenty candidate directions against recent literature and attempting preliminary formalizations of the five strongest, I would place the best current bets on three programs:

**First: an interventionist theory of artificial-mind individuation.** Instead of asking whether “the model,” “the persona,” “the conversation,” or “the runtime instance” is the mind, formulate when two computational processes count as the same epistemic or intentional agent using counterfactual causal structure. Recent work establishes that individuation is an unresolved live problem, but does not yet appear to provide a general causal criterion that determines which boundaries are experimentally meaningful. **Second: a theory of provenance-adjusted evidence for AI-mediated science.** If scientific claims, training corpora, AI-generated hypotheses, evaluations and later models recursively depend on one another, apparent agreement can radically overstate independent evidence. Existing work studies opacity, synthetic evidence, model collapse and AI-mediated inquiry, but there is room for a general formal epistemology that turns provenance graphs into evidential weights and identifies when machine-generated consensus adds essentially zero information. **Third: a formal separation between problem-solving intelligence and inquiry-forming agency.** The ability to answer an arbitrary supplied question does not logically imply the ability to identify which question should be asked, decide what evidence would discriminate hypotheses, or revise the inquiry itself. Autonomous-science researchers explicitly identify curiosity, novelty, surprise and understanding as unresolved computational targets, while recent philosophical work emphasizes epistemic ownership and question initiation. None of these is presently demonstrated to be a breakthrough. The first two survived this review most convincingly because they can plausibly yield mathematical results that would still matter if present-day LLM architectures disappeared.

## The intellectual frontier and where the major players are concentrated

The frontier is much more crowded than it looked even two years ago. A useful way to map it is not by institution but by **the kind of uncertainty researchers are trying to eliminate**.

### Minds, consciousness and individuation

The modern empirical AI-consciousness program was substantially shaped by Butlin and collaborators' proposal to derive computational indicator properties from neuroscientific theories such as recurrent processing theory, global workspace theory, higher-order theories and predictive processing. They did not claim current systems were conscious; rather, they argued that consciousness claims could be investigated using computationally specified indicators. That agenda has rapidly expanded. Eleos AI now explicitly works on AI sentience, wellbeing, self-reports, persona-dependent preferences and the question of where an artificial mind should be individuated. NYU's Center for Mind, Ethics and Policy works on biological and digital minds, AI welfare and social perceptions of AI consciousness. The individuation question is especially active. Recent proposals consider trained weights, implementations, runtime instances, conversations, personas and combinations of these as candidate locations of an artificial mind. Beckmann and Butlin argue that virtual-instance and persona-based views are particularly serious contenders, while other recent work argues that multiple coherent identity boundaries may coexist and influence system behavior. This means that “what is the AI self?” is **not** a neglected question. A contribution must instead produce a criterion, theorem or empirical discriminator that changes the terms of that debate.

### Understanding, representation and interpretability

Millière and Buckner's 2026 survey argues that debates over LLM meaning, representation, reasoning, agency and consciousness often reflect deeper philosophical commitments rather than purely empirical disagreement. They explicitly call for closer integration between philosophy and mechanistic evidence. Beckmann and Queloz go further by proposing a hierarchy of mechanistic indicators of understanding: conceptual understanding through internal features, state-of-the-world understanding through dynamically tracked relations, and principled understanding through reusable computational mechanisms. Importantly, they emphasize that LLMs may contain heterogeneous mixtures of shallow and sophisticated mechanisms rather than a single unified cognitive strategy. Technical interpretability has simultaneously become far more rigorous. Causal-abstraction work now formalizes relationships between high-level causal descriptions and low-level neural computation and connects that framework to intervention techniques such as causal tracing, activation patching, circuit analysis and concept erasure. Anthropic's interpretability program is increasingly studying model reasoning, internal workspaces, concepts and introspection, while its CHIVE work reported that several activation-reading tools did not improve prediction of naturally occurring counterfactual model behavior beyond transcript-only baselines. Consequently, a paper saying “behavior is insufficient for understanding” or “internal mechanisms matter” would now be far behind the frontier.

### Self-knowledge and introspection

Anthropic has reported experimental evidence that models can sometimes report injected internal representations in ways that are difficult to explain purely from input text, although the authors explicitly caution against equating those findings with human introspection or consciousness. Other work now proposes stricter conditions: genuine introspection should involve privileged access to internal states and second-order computation about first-order states, rather than merely learned predictions of one's own behavior. Philosophers have also explicitly debated whether LLMs can have introspective self-knowledge. Therefore, “can an LLM introspect?” is no longer an uncrowded problem. A stronger opportunity lies in proving limits on what kinds of introspective claims can be *identified* from external evidence or internal intervention.

### Artificial scientists and machine epistemology

A new philosophy-of-autonomous-science agenda explicitly asks how concepts such as curiosity, surprise, novelty, creativity and understanding can be made computable without simply copying human psychology. It also raises the possibility that artificial scientists may discover models humans cannot directly understand. The epistemology of AI is itself now sufficiently developed to receive a dedicated Stanford Encyclopedia entry. Central questions include whether AI outputs can justify beliefs, whether AI can contribute to scientific understanding, how opacity changes epistemic status and whether AI should be treated as an epistemic subject rather than merely an instrument. Philosophers of mathematics are already asking whether opaque AI proofs can yield a priori knowledge. One recent argument holds that proof checkers may allow humans to obtain mathematical knowledge from opaque systems even when neither the model's production process nor the entire proof is surveyable by a human. Other work asks whether generative systems can produce genuinely novel evidence rather than merely transform evidence already present in their training material. ### Frontier laboratories

The major laboratories are strongest where model access matters. OpenAI is currently studying chain-of-thought monitorability, black-box reward models, misaligned agent behavior and research acceleration from AI agents. Anthropic has a large interpretability program focused on representations and causal mechanisms. Meta is studying physical representations in learned world models and has reported distributed representations of physical quantities rather than simple compact “physics-engine” variables in video models. DeepMind is simultaneously pursuing world models, embodied agents, AGI/ASI theory and work bearing directly on AI consciousness. xAI's publicly visible research emphasis is much more capability- and agent-oriented than philosophically foundational. This asymmetry matters. **Do not compete where privileged access to internal checkpoints, training traces or large-scale experiments determines the winner.** An independent researcher's strongest territory is where the difficult part is formulation.

## What historical breakthroughs actually teach

The historical examples do not support the romantic story that outsiders simply “thought deeper.” They support a much narrower pattern.

Gödel attacked Hilbert-era ambitions for formal completeness by constructing self-referential arithmetic machinery that converted a philosophical aspiration into an internal mathematical limitation. The key move was not additional empirical information but a representational trick: encode statements and proofs arithmetically, then make the formal system speak about its own provability. Turing likewise did not resolve the vague question “what is mechanical reasoning?” through conceptual prose. He supplied an austere machine model and showed, via diagonal reasoning, that some decision procedures cannot exist. Shannon's major move was partly *subtractive*: he deliberately isolated the statistical structure of communication from semantic content, yielding an analyzable quantity. His theory did not solve meaning; it revealed that important properties of communication could be studied without first solving meaning. Bell transformed a seemingly interpretive disagreement about hidden variables and locality into constraints on observable correlations. His result mattered because philosophical positions that had previously seemed empirically underdetermined acquired experimental consequences. Nash's equilibrium concept similarly compressed strategic mutual dependence into a fixed-point structure; the landmark 1950 result was only a few pages long and used Kakutani's fixed-point theorem to establish existence. Kuhn is a different kind of case. His contribution was a conceptual reorganization of scientific history around normal science, anomaly, crisis and changes in disciplinary matrices rather than a theorem. Even here, the lasting contribution was not generic interdisciplinarity but a re-description that made previously disconnected historical phenomena appear as instances of the same structure. The transferable strategy is therefore:

1. Find a concept whose current definition permits incompatible interpretations.
2. Identify an invariant, symmetry, impossibility or causal distinction hidden underneath it.
3. Translate the disagreement into a mathematical or experimental condition.
4. Construct the smallest counterexample that separates the competing views.
5. Try aggressively to show that another discipline already discovered the result under a different name.

That is a much better blueprint for foundational AI philosophy than “think about consciousness more deeply.”

## Twenty candidate breakthrough directions and hostile novelty screening

The table below compresses the first-pass research program. “Novelty status” is deliberately conservative.

| Candidate | Exact research question and hypothesis | Closest literature / adversarial finding | Verdict |
|---|---|---|---|
| **Artificial-mind causal individuation** | Can artificial agents be individuated by counterfactual causal organization rather than model weights, hardware or conversation boundaries? Hypothesis: mind-boundaries correspond to maximal causally integrated control-and-memory structures relevant to intervention. | AI individuation is already a live field; model/persona/instance views are explicitly discussed. What appears less developed is a general interventionist criterion. | **Potentially original synthesis** |
| **Branching identity under copying** | Can numerical identity survive exact computational duplication? | Very close to Parfit-style fission and already explicitly discussed for digital minds and AI duplication. | **Mostly known; reject as standalone** |
| **Persona-dependent mind boundaries** | Does changing persona change which entity should count as the epistemic subject? | Persona-vector individuation work is already directly investigating this. | **Active; incremental unless formalized radically** |
| **Provenance-adjusted evidence** | How much evidential weight should repeated AI-generated claims receive when they descend from common data or previous model outputs? Hypothesis: evidential strength should depend on causal lineage, not nominal source count. | Work exists on synthetic evidence, recursive AI-mediated inquiry and epistemic feedback, but no dominant general formalism was located. | **Strong candidate** |
| **Epistemic independence collapse** | When do many AI systems constitute one evidential source rather than many? | Social epistemology and correlated evidence cover parts of the problem; AI dependence structure creates a new high-dimensional case. | **Potentially original application if theorem-level** |
| **Question-selection agency** | Is choosing what to investigate an intelligence dimension logically independent of solving supplied problems? | Q-centric intelligence, epistemic autonomy and autonomous-science work already emphasize question generation. | **Promising only if formally separated** |
| **Agenda formation versus optimization** | Can an agent optimize arbitrarily well while possessing zero endogenous agenda formation? | Closely related to agency and autonomous-science literature. | **Formal theorem possible; philosophical novelty uncertain** |
| **Intervention-complete understanding** | Should “understanding X” require preserving X's causal consequences across a specified intervention family? | Causal abstraction and counterfactual robustness already cover much of the technical structure. | **Likely incremental unless a new theorem emerges** |
| **Mechanism plurality and understanding** | If one answer is jointly produced by memorization, heuristics and principled circuits, which mechanism determines whether the system understands? | Beckmann and Queloz explicitly identify this “motley mix” problem. | **Open but already recognized** |
| **Understanding under underdetermination** | Can a system understand a domain when observationally equivalent causal models imply different interventions? | Philosophy of science, causal inference and identifiability already establish the base phenomenon. | **Application likely too straightforward** |
| **Introspection identifiability** | Under what conditions can self-reporting behavior demonstrate privileged access rather than learned self-prediction? | Active experimental work already uses causal interventions and second-order criteria. | **Crowded** |
| **Self-modification epistemology** | Can a system rationally certify modifications to its own reasoning process? | Recursive self-improvement and introspective threshold work already addresses related limits. | **Interesting but currently speculative** |
| **Machine testimony** | When should AI output be treated as testimony rather than instrument output? | Epistemology of AI already explicitly studies AI as epistemic subject/tool. | **Established research area** |
| **Opaque mathematical knowledge** | Can humans know a theorem whose proof was generated and verified by machines but cannot be surveyed by humans? | Directly addressed in recent philosophy of mathematics. | **Crowded** |
| **Alien scientific understanding** | Could a machine understand a theory humans cannot render intelligible? | Central question in philosophy of autonomous science. | **Important but recognized** |
| **Scientific novelty as machine objective** | Is there a nonanthropocentric computable definition of interestingness or novelty? | Explicitly proposed by autonomous-science researchers. | **Open, but likely technical rather than independent-philosophy advantage** |
| **Collective artificial agency** | When does a multi-agent system become one agent rather than many cooperating agents? | Group agency and AI societies are already active topics. | **Potential if linked to causal individuation** |
| **Collective artificial mind identity** | Can memory sharing or merging cause multiple agents to become a single epistemic individual? | Digital-mind identity work and multi-agent research touch it; no clean resolution located. | **Promising subcase of individuation** |
| **Representation semantics by intervention** | Does a latent representation possess content only relative to interventions that preserve downstream causal structure? | Causal abstraction already strongly overlaps. | **Probably incremental** |
| **Capability-independent philosophical predicates** | Which predicates—agency, understanding, knowledge—are invariant under arbitrary increases in task capability? | The literature distinguishes behavioral performance from richer cognitive properties, but no general taxonomy was located. | **Potential meta-theoretic project** |

Several attractive ideas failed the novelty test. “AI may solve without understanding,” “AI consensus may be misleading,” “LLMs may have multiple personas,” “AI may introspect,” “AI science may become incomprehensible,” and “question-asking may matter more than answering” are all already represented in the literature. The opportunity is therefore not in the slogan. It is in finding a **formal result underneath one of those slogans that the current literature has not yet produced**.

## Five directions pushed beyond the literature review

### Causal individuation of artificial minds

The central problem can be stated more sharply than “where is the mind?”

Let a computational system be represented by a causal model \(M=(V,F)\), where \(V\) contains variables representing memory, perception, internal state, actions and external scaffolding, and \(F\) specifies causal transitions.

Suppose a candidate “agent” is a subset \(A\subset V\).

Define an **agent boundary** provisionally by three properties:

\[
\mathcal A(A)=
\text{control closure}
+
\text{memory closure}
+
\text{counterfactual coherence}.
\]

Control closure means that variables governing action selection are predominantly downstream of states inside \(A\). Memory closure means that the state carrying temporally relevant information required for future decisions lies inside \(A\). Counterfactual coherence means that interventions on candidate internal states produce stable, systematic changes in the same candidate's future behavior.

This is not an established definition. It is a proposed synthesis motivated by current individuation work and causal-abstraction methods. Current philosophy explicitly lists model weights, runtime instances, threads and personas as competing individuation candidates; causal abstraction supplies machinery for asking which high-level variables correspond to causally faithful abstractions of lower-level systems. A useful theorem target would be:

**Agent decomposition non-uniqueness conjecture.** For a sufficiently general input-output process, behavioral equivalence alone cannot uniquely determine the decomposition of the underlying computation into individual agents.

A simple construction already demonstrates the intuition. Take a two-module system \(X,Y\) whose joint mapping is

\[
a=f_Y(f_X(o)).
\]

One interpretation treats \(X\) and \(Y\) as components of one agent. Another treats \(X\) as an advisor sending a message to agent \(Y\). If only \(o\) and \(a\) are observable, both descriptions can induce the same behavior. Behavioral evidence alone therefore cannot decide the agent boundary.

The interesting step would be proving what additional interventions *do* make the decomposition identifiable.

That would turn AI identity from metaphysics-by-intuition into an experimental theory of individuation.

**Why frontier labs do not automatically dominate:** internal model access would help test the theory, but deriving an identifiability result does not require proprietary scale. Frontier laboratories could test the theory faster once published, but cannot purchase the theorem with compute.

**What would kill the project:** finding an existing general result in causal modeling, philosophy of action or distributed systems that already gives exactly the required agent-boundary identifiability conditions.

**Minimum publishable foundational result:** prove necessary or sufficient conditions under which two candidate agent decompositions are interventionally distinguishable, then show how model/persona/runtime theories become special cases.

### Provenance-adjusted epistemology for machine-generated evidence

Consider three AI systems \(A_1,A_2,A_3\) all asserting proposition \(H\).

The naive evidential interpretation is approximately:

\[
P(H\mid A_1,A_2,A_3)>P(H\mid A_1).
\]

But suppose all three systems learned the claim from the same source \(D\). Conditional on \(D\), their outputs may be nearly perfectly correlated.

Then:

\[
P(A_1,A_2,A_3\mid H,D)
\not\approx
\prod_i P(A_i\mid H,D).
\]

Counting systems as independent witnesses therefore exaggerates support.

That fact is classical probability. It is not novel.

The potentially original step is to treat the entire AI-mediated research environment as a **causal provenance graph**.

Let each claim \(c_i\) have parents corresponding to the evidence, generated outputs and models causally contributing to it:

\[
G=(C,E).
\]

Define the *novel evidential contribution* of claim \(c_i\) to hypothesis \(H\) as

\[
\Delta_i =
I(H;c_i\mid \mathrm{Ancestors}(c_i)),
\]

where \(I\) is conditional mutual information.

If \(c_i\) is fully determined by its ancestors, then

\[
\Delta_i=0.
\]

The claim can still be *useful*—it may summarize, compress or reveal consequences—but it supplies no new independent evidence for \(H\) beyond its informational ancestors.

This creates a precise distinction between:

**new representation of old evidence** and **new evidence**.

Recent philosophy already asks whether generative AI can create novel evidence, and current AI-mediated inquiry research recognizes recursion and feedback. What I did not find is a general philosophy-of-science framework using causal lineage to quantify when apparently independent machine agreement is epistemically redundant.

A stronger theorem target is possible.

Suppose \(C_1,\ldots,C_n\) are all deterministic descendants of source \(D\), with no additional observational parents. Then

\[
I(H; C_1,\ldots,C_n\mid D)=0.
\]

No number of downstream reformulations can add evidential information once the originating evidence is conditioned upon.

This looks elementary mathematically, which is simultaneously a strength and a danger. A foundational contribution would require showing that this trivial information-theoretic fact has nontrivial consequences for real scientific epistemology—for instance, literature review, ensemble agreement, synthetic-data training, AI-generated hypotheses and automated replication.

**Independent advantage:** almost none in data scale, but considerable in conceptual freedom. A provenance theory can be derived from probability, causal inference and information theory before large experiments exist.

**What would kill it:** discovering that Bayesian social epistemology or provenance research already provides the same formal theory with the same scientific interpretation.

**Minimum significant result:** a theorem linking provenance graph structure to maximum evidential gain, plus demonstrations showing cases where nominal consensus diverges arbitrarily from independent evidential support.

### Inquiry-forming agency

Current AI evaluation overwhelmingly rewards answers conditional on tasks. But a scientific agent faces a different mapping:

\[
\text{history} \rightarrow \text{next question}.
\]

Define a solver:

\[
S(q)\rightarrow a
\]

and an inquiry policy:

\[
Q(h)\rightarrow q.
\]

There is no logical implication

\[
\text{high competence of }S
\Rightarrow
\text{high competence of }Q.
\]

A trivial construction proves independence. Let \(S^\star\) solve every question in a domain perfectly, while \(Q_0\) always emits the same irrelevant question. The combined agent has maximal conditional problem-solving capability but minimal inquiry-forming capability.

Conversely, an agent could generate highly informative questions while being unable to solve them itself.

This separation is obvious once written down, and therefore is **not itself a breakthrough**. The research opportunity would be to determine whether common definitions of general intelligence or agency incorrectly collapse these capacities.

The mathematically interesting version is to treat inquiry as experimental design. Let hypotheses be \(H\), candidate experiments \(e\), and observations \(O_e\). An epistemically competent inquiry agent chooses

\[
e^\star=\arg\max_e I(H;O_e\mid D)-\lambda C(e).
\]

But this only captures information gain relative to an already specified hypothesis space. A genuinely autonomous investigator must sometimes alter the hypothesis space itself:

\[
\mathcal H_t \rightarrow \mathcal H_{t+1}.
\]

That transition is much harder to reduce to ordinary optimization because the space defining the objective is itself revised.

Autonomous-science researchers identify exactly this family of unresolved problems under curiosity, novelty, surprise and understanding. Recent work on epistemic autonomy also argues that initiating inquiry and recognizing questions as one's own matter to epistemic agency. A more interesting conjecture is therefore:

**Open-world inquiry cannot be reduced to maximizing expected information gain over a fixed hypothesis space without loss of some forms of scientific discovery.**

A proof would require formalizing hypothesis-space expansion and constructing discoveries impossible under every policy restricted to the initial \(\mathcal H_0\).

**Independent advantage:** high, if the result is mathematical. The problem is not helped much by having a 10× larger model.

**What would kill it:** existing Bayesian nonparametrics, active learning or philosophy-of-science work may already contain an equivalent result. This candidate requires particularly aggressive novelty checking.

### Philosophical identifiability

This is the most abstract candidate and may ultimately subsume several others.

Suppose a philosophical predicate \(P(M)\) is assigned to computational systems: “understands,” “has belief \(b\),” “is one agent,” or “is introspective.”

Let \(E(M)\) denote all evidence accessible under a specified observational/interventional regime.

Then \(P\) is **identifiable from evidence regime \(E\)** iff

\[
E(M_1)=E(M_2)\Rightarrow P(M_1)=P(M_2).
\]

If there exist \(M_1,M_2\) such that

\[
E(M_1)=E(M_2)
\]

but

\[
P(M_1)\ne P(M_2),
\]

then no procedure restricted to evidence \(E\) can determine \(P\) correctly for all systems.

This is standard identifiability logic applied to philosophical predicates; the structure itself is not novel.

What could be novel is a systematic program:

- determine which AI-philosophical predicates are behaviorally identifiable;
- determine which require internal interventions;
- determine which remain non-identifiable even under complete computational access;
- distinguish empirical disagreement from disagreement caused by non-identifiable definitions.

This matters because current debates often move unpredictably between behavioral evidence, mechanistic evidence and metaphysical criteria. Millière and Buckner explicitly argue that many disagreements about LLM cognition arise from differing philosophical commitments, while causal-abstraction research now provides the machinery for making intervention regimes precise. A foundational result would resemble Bell more than a new theory of mind: show that two philosophical accounts imply different intervention signatures—or prove that they cannot possibly be distinguished by any physically available experiment.

**Main risk:** philosophers of science, causal inference or theoretical computer science may already have the ingredients so completely that the application is judged terminological.

### Recursive collective agency

Future AI systems are increasingly described as networks of agents with shared memory, delegation, persistent state and differentiated roles. Research agendas already discuss governed “societies of agents,” collective memory and multi-agent coordination. The unresolved philosophical issue is whether such a system is merely a group or literally one higher-level agent.

This can be connected to causal individuation.

Let agents \(A_1,\ldots,A_n\) form a network with shared memory \(M\). Suppose each local agent's future policy is conditionally dependent on \(M\), while \(M\) is updated by their collective actions.

If removal of any one local agent leaves the global goal-directed policy approximately invariant, while intervention on the shared memory radically changes all future behavior, then causal control may reside more naturally at the collective level than at the individual level.

This suggests a multiscale criterion:

\[
\text{agent scale}=
\arg\max_S \frac{\text{causal control over goal-directed trajectories}}{\text{internal causal fragmentation}}.
\]

I do not claim this definition is correct. Its value is that it creates a falsifiable research object.

The candidate is weaker than the first because collective agency is already an established philosophical topic. It becomes more interesting if a single individuation theory applies simultaneously to individual LLM runs, personas, tool-using agents and multi-agent collectives.

## Ranking and the three programs worth pursuing

I scored the five strongest candidates qualitatively against the requested criteria.

| Direction | Foundational importance | Novelty confidence | Independent advantage | Mathematical tractability | Compute independence | Obsolescence resistance | Overall |
|---|---:|---:|---:|---:|---:|---:|---:|
| Causal individuation | Very high | Medium | High | High | Very high | Very high | **1** |
| Provenance-adjusted evidence | High | Medium-high | High | Very high | Very high | Very high | **2** |
| Inquiry-forming agency | Very high | Medium-low | High | Medium-high | Very high | Very high | **3** |
| Philosophical identifiability | Very high | Medium-low | Very high | High | Very high | Very high | **4** |
| Collective agency | High | Low-medium | Medium | Medium | High | High | **5** |

### Why causal individuation ranks first

The field is currently rich in competing ontologies but poor in decisive criteria. Recent work explicitly debates model-, instance-, thread- and persona-level individuation. This is precisely the kind of environment in which a formal criterion can have disproportionate impact.

It also connects to consciousness, welfare, responsibility, memory, agency and interpretability. If one cannot specify *which entity* has a mental state, questions about whether that entity understands, suffers, remembers or acts become ill-posed.

The key is not to offer another metaphysical candidate. It is to **derive conditions under which candidate boundaries become empirically distinguishable.**

### Why provenance-adjusted evidence ranks second

AI-mediated science is likely to make independence assumptions increasingly fragile. The same papers can enter training corpora, generated hypotheses, literature reviews, model-generated synthetic data and subsequent publications. Existing philosophy recognizes both synthetic evidence and recursive epistemic risks. A rigorous provenance theory would remain relevant regardless of model architecture. It also has a plausible path to theorem → simulation → real scientific case study.

Its principal weakness is that the mathematics may turn out to be familiar Bayesian dependence dressed in AI terminology. The work only becomes foundational if it exposes a genuinely new structural consequence of recursive machine mediation.

### Why inquiry-forming agency ranks third

The solver/inquirer distinction is philosophically deep and technologically durable. Even arbitrarily capable systems must choose what to investigate. Autonomous-science researchers already identify the computability of curiosity, novelty, understanding and surprise as foundational open questions. But the novelty risk is substantially higher because active learning, Bayesian experimental design, computational creativity and philosophy of scientific discovery all overlap.

The program deserves attention only if you can prove a separation result stronger than “asking questions is different from answering them.”

## Executable research programs

### Program A: causal individuation of artificial agents

**Exact problem.** Given a computational process with internal state, memory, tools and possibly multiple model instances, derive necessary and/or sufficient conditions for identifying a unique—or demonstrably non-unique—agent boundary from interventions.

**Prerequisites.** Study causal graphical models, interventionist causation, causal abstraction, philosophy of personal identity, philosophy of action, distributed systems and the current AI-individuation literature. Causal abstraction is particularly important because it formalizes when high-level causal descriptions faithfully correspond to low-level mechanisms. **Reading sequence.** Start with the 2026 *Inquiry* work on AI individuation, then Beckmann–Butlin on persona vectors, Register on artificial moral-patient individuation, recent digital-minds surveys, and finally Geiger et al. on causal abstraction. **First derivation.** Construct the smallest system admitting two equally valid agent decompositions under observational equivalence. Then determine the weakest intervention that distinguishes them.

For example,

\[
X_{t+1}=f(X_t,O_t), \qquad
Y_{t+1}=g(Y_t,X_{t+1}),\qquad
A_t=h(Y_t).
\]

Interpretation one: \(X,Y\) are one agent.

Interpretation two: \(X\) is an advisor and \(Y\) is the acting agent.

Find conditions on interventions

\[
do(X=x),\quad do(Y=y)
\]

under which only one decomposition yields a causally autonomous high-level policy.

**Seven-day target.** Produce a 5–10 page technical note containing definitions of agent boundary, observational equivalence and interventionally distinguishable individuation; prove at least one non-identifiability proposition; test it on two toy programs.

**Thirty-day target.** Generalize to memory, replicas and personas. Implement small open-source transformer or recurrent agents in which model-level, instance-level and persona-level boundaries can be manipulated independently. Do not begin with frontier models.

**Ninety-day target.** Produce a paper with one general theorem and one empirical demonstration. The theorem matters more than benchmark breadth.

**Abandonment criterion.** Stop if, within three weeks, existing causal-emergence, causal-abstraction or philosophy-of-action literature already provides essentially the same boundary theorem.

**Potential interlocutors.** Herman Cappelen, John Hawthorne, Patrick Butlin, Pierre Beckmann, Raphaël Millière, Christopher Register and researchers working on causal abstraction are directly adjacent to the problem. Their recent work establishes the relevant conceptual terrain. ### Program B: provenance-adjusted evidence

**Exact problem.** Formalize when multiple AI-generated claims count as independent evidence and derive how epistemic weight should change with shared causal ancestry.

**Prerequisites.** Bayesian epistemology, Bayesian networks, information theory, causal graphs, data provenance and philosophy of scientific evidence.

**First derivation.** Let \(H\) be a hypothesis and \(D\) an original dataset. Let \(A_i=f_i(D)\) be outputs from \(n\) models trained or conditioned on descendants of \(D\).

Show precisely when

\[
I(H;A_1,\ldots,A_n\mid D)=0,
\]

and then relax determinism to noisy dependence.

The more valuable result would bound the maximum additional evidential information as a function of shared ancestry.

**Seven-day target.** Reproduce the classical correlated-witness Bayesian calculation and construct an example in which ten apparently independent AI systems provide almost exactly the evidential weight of one because of shared lineage.

**Thirty-day target.** Develop a graph-based quantity such as an **effective evidential independence number**, compare it to ordinary source count, and test whether it obeys sensible limiting properties.

**Ninety-day target.** Apply the formalism to at least one scientific workflow: AI-assisted literature synthesis, synthetic-data-mediated model training, automated theorem discovery or AI hypothesis generation.

**Abandonment criterion.** Stop if the core quantity collapses to an already standard measure in Bayesian epistemology, information theory or data provenance and produces no qualitatively new consequence.

**Significant result threshold.** A theorem showing that under realistic recursive provenance structures apparent consensus can grow without bound while independent evidential information remains bounded.

That would be genuinely interesting.

### Program C: inquiry-forming agency

**Exact problem.** Determine whether epistemic agency requires capacities that cannot be reduced to optimization over a fixed externally specified question or hypothesis space.

**Prerequisites.** Bayesian experimental design, active learning, computational learning theory, philosophy of scientific discovery, computational creativity and decision theory.

**First derivation.** Formalize three agents:

\[
A_1: q\mapsto a
\]

\[
A_2: D\mapsto q\mapsto a
\]

\[
A_3: D\mapsto \mathcal H'\mapsto q\mapsto a.
\]

\(A_1\) answers questions.

\(A_2\) selects questions from a fixed space.

\(A_3\) can transform the hypothesis/question space itself.

Try to prove a task family on which \(A_3\) can eventually discover the correct theory but every \(A_2\), constrained to the original hypothesis space, cannot.

The trivial version is easy; the nontrivial requirement is that the hypothesis-space expansion be generated from interaction rather than manually inserted.

**Seven-day target.** Identify the strongest existing formal models of active learning and Bayesian experimental design and try to encode “scientific discovery” entirely within them. Your job is initially to *destroy* the proposed distinction.

**Thirty-day target.** If the distinction survives, construct a minimal formal environment in which fixed-space epistemic optimization provably fails but representational expansion succeeds.

**Ninety-day target.** Connect the theorem to philosophy of agency and autonomous science, then test commercial frontier models only as illustrations—not as the logical foundation of the result.

**Abandonment criterion.** If Bayesian nonparametrics or existing theory of concept/hypothesis generation already captures the alleged distinction without loss, stop.

### Publication and institutional strategy

For foundational work, the natural academic targets include *Philosophy of Science*, *Minds and Machines*, *Philosophy & Technology*, and specialized philosophy-of-AI venues. The inaugural *Oxford Studies in Philosophy of AI and Computing* conference is scheduled for June 28–30, 2027 and explicitly welcomes work in epistemology, mind, language, science and computing; submissions are being solicited for the associated program. IACAP 2027 is scheduled for July 14–16, 2027 and includes tracks specifically on philosophy of AI, cognition, epistemological issues in AI and theoretical computer science. For support, Cosmos Institute's fellowship program is specifically targeted at researchers combining AI expertise and philosophical work and typically offers approximately \$75,000 annualized support plus compute, although its application window is currently closed and expressions of interest are being accepted. Oxford's Institute for Ethics in AI is recruiting a small 2027 Accelerator Fellowship cohort, although its program emphasizes impact and explicitly says it is not aimed solely at blue-sky proof-of-concept work. Cambridge Digital Minds has announced a 2027 fellowship with a philosophy track and a twelve-week program, with applications due January 31, 2027. The Cosmos Prize for AI and Philosophy is also accepting work for the 2027 Oxford Studies program, with a February 14, 2027 submission deadline according to the October 2026 announcement. The practical sequence I would use is therefore:

**Do not spend ninety days “studying AI philosophy.” Spend the first fourteen days trying to prove one small impossibility result.**

For causal individuation, the target would be:

\[
\boxed{\text{Under what observational/interventional conditions is an AI agent boundary identifiable?}}
\]

For epistemic provenance:

\[
\boxed{\text{How much independent evidence survives once shared AI ancestry is conditioned out?}}
\]

For inquiry-forming agency:

\[
\boxed{\text{Can discovery requiring expansion of a hypothesis space be reduced to optimization inside a fixed one?}}
\]

If none of those yields a nontrivial theorem, counterexample or precise open lemma after a month of serious work and adversarial literature search, abandon them.

That is the central strategic difference between a potentially foundational program and a “mumbo jumbo” philosophy project: **the research should reach a point where an argument can be wrong for a precise reason.**

The frontier laboratories currently have enormous advantages in model access, experiments, interpretability infrastructure and scale. They do **not** have a corresponding monopoly on discovering the right abstraction. The historically strongest independent-research opportunity is therefore not to compete on model capability, but to discover a constraint on what *any* artificial cognitive system can mean by an agent, an independent source of evidence, or an autonomous inquiry process.

That is the part of AI philosophy where a result could plausibly survive the next hundred generations of models.
