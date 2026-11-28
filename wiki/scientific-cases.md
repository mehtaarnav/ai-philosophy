# Scientific cases and external anchors

## Corral scientific reasoning

Six historical Level 1 resistor inputs from the first Claude Sonnet 4.5 ReAct trace per task were independently fit by sorting nodes by A-terminal resistance. 15, 15, 55, 10, 66 and 78 measurements fit to <1e-12 ohm (up to floating point). The parallel-pair example 10 and 20 ohm versus 8 and 40 ohm preserves terminal conductance but differs under component removal. This shows observational ambiguity in historical tasks, not that all agents reasoned correctly or that the paper's conclusions are false.

The revised v4 [environment](https://github.com/lamalab-org/corral/tree/main/tasks/resistor_network) explicitly accepts observationally equivalent valid circuits and acknowledges no global uniqueness proof. It excludes direct parallel edges, so the old example is not a counterexample to v4. [Paper](https://arxiv.org/abs/2604.18805).

The v4 [700-trial CSV](https://github.com/lamalab-org/corral/blob/main/reports/resistor_network/full/trials.csv), blob b3238e378f05441f7d93fc00a016b9a32411fd73, was analyzed with empirical with-replacement sampling within each task. Persistent vs independently resampled configuration two-success probabilities: L1 60.57% vs 48.20%; L2 23.54% vs 14.69%. Difference is across-configuration variance; not new LLM trials. See [C06](claims.md#c06) and [raw notes](../raw/2026-11-28-verification-coupling-notes.md).

## Mathematical proof case

AlphaProof Code motivates the distinction between verification and specification, but no security proof defect was demonstrated. The Navier–Stokes investigation checked a conditional pressure absorption exponent and truncated Fourier norms, not a full PDE proof. These are anchors, not evidence for an overarching philosophical theory.

## What is missing

An actual scientific result where an agent's previously justified account becomes insufficient under a new task and the agent discovers the missing distinction without being told it. Success must be assessed against conventional causal/model criticism and expert baselines, not simply model output quality. See [current state](current-state.md), [verification](verification-and-specification.md), [sources](sources.md).

## Schema-changing scientific AI (Wang and Buehler)
The [primary paper](https://arxiv.org/html/2606.01444v2) already directly tackles C13's regime-revision question, so the broad framing is not novel. An independent audit reproduced its HEA gate; phase/source aliasing is exact and matched-load comparisons change the outcome. The original 2015 study reported load-ratio dependence. Schema residuals also admit redundant-tag counterexamples. See [C14](claims.md#c14), [C15](claims.md#c15), [full audit](../raw/2026-11-28-schema-residual-audit.md). Distinguish descriptive, causal and predictive claims; do not mischaracterize a prospective hypothesis as asserted causal proof.

For ranking modeled Paris-regime propagation life, [C16](claims.md#c16) gives an explicit measurement certificate and its limits. A matched rate ratio closes the scale ambiguity with known slopes; a path-specific stress minimizes log-life uncertainty for one configuration with an uncertain slope. This is a constructive baseline for experiment design after the intended decision has been supplied, not an HEA material recommendation or a demonstration of agent autonomy.

[C17](claims.md#c17) recovers paired rates from the [upstream Materials Cloud workbook](https://archive.materialscloud.org/records/8qm08-ty469). Three of four pairs matched on temperature/load ratio reverse rate order within observed overlap under the specified interpolation. That evidence was omitted by the derivative CSV, not unavailable in principle. Unmatched study, composition, geometry and test conditions prevent causal or deployment claims. [Exact cell ranges and witnesses](../raw/2026-11-28-hea-curve-recovery.md).
