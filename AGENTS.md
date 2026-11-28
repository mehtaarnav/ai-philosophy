# Research wiki protocol

The aim is a foundational contribution to AI philosophy, not a larger archive. Inspired by [Andrej Karpathy's LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f). This file is the maintained schema for future agents.

## Layers and entry points

1. Raw evidence: raw/, research-archive/, historical research/, original data, experiments, formal proofs, and dated source snapshots. Preserve original evidence and its provenance; new runs go in new versioned paths. Never overwrite a historical result to hide a discrepancy.
2. Compiled knowledge: wiki/ is the editable synthesis; start with [wiki/index.md](wiki/index.md), then [wiki/current-state.md](wiki/current-state.md), [wiki/claims.md](wiki/claims.md) and [wiki/contradictions.md](wiki/contradictions.md).
3. Protocol: this file. Use ordinary relative Markdown links so GitHub and Obsidian can both browse the same content.

## Ingest

Read the original source, not just its title or previous summary. Identify the source version/URL/commit/date and what was actually inspected. Add a source register entry; integrate claims into existing concept pages, not one redundant new page for every turn. Record the strongest counterexample, competing interpretation, scope, and prior art. Update index, claims, contradictions, and current state; append one entry to wiki/log.md. Explicitly distinguish historical report, original artifact, and independent reproduction. If no source bytes are available, state that; do not invent missing evidence.

## Query and research

Read index and current-state first; follow evidence links to precise definitions and source files. A response that changes an inference or decision must be written back into the wiki, not left in chat. Start from the outstanding intellectual obstacle, not from the number of phases. Work on a candidate only if it has a discriminating implication not already supplied by a standard theorem. Try to derive/refute it before proposing a new project. Use code/Lean to check exact claims when appropriate; numerical validation is not proof. No new phase for renaming a known result. Do not claim an experimental result without an executed test or a model run without an actual API/tool execution.

## Claim records

Use stable identifiers C01, C02, etc. Track statement, explicit assumptions, evidence type, novelty separately, links to relevant sources, and what would defeat or limit the claim. Status vocabulary: historical; analytical; computationally checked; formally checked (exact Lean statement and observed build); refuted/superseded; open. Multiple statuses can coexist with clearly delimited scope. A result can be valid and not novel. Do not promote a result without evidence. Never call a foundational breakthrough established until there is a defensible novel consequence and adversarial review.

## Lint

Run `python wiki/lint.py` from repo root (or any working directory). It checks every local Markdown target in the wiki and raw landing page, detects unindexed wiki pages, and checks claim references. Semantic lint is a separate intellectual task: check stale statuses, contradictory claims, unsupported novelty, missing counterexamples, duplicated concepts, and source/version mismatches. Record a dated result in wiki/log.md. Automated checks do not prove truth.

## Progress and stopping

Prioritize a single active research question. Before spending substantial time, identify strongest prior art and a possible observation/theorem that would force a change in the conclusion. If an approach fails, record why and what evidence would reopen it. Do not report wiki maintenance as scientific discovery. The user directs the research, not routine filing. This public repo must not receive unrelated personal material, private credentials, or unreviewed proprietary data.
