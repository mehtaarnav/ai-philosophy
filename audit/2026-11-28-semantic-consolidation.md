# Semantic consolidation of independent research lines

Date: 2026-11-28. Phase 1 only; no ARENA implementation or new scientific result.

## Parent history

The integration uses two Git parents: [Phase XXIII / PR #3 head](https://github.com/mehtaarnav/ai-philosophy/commit/db53e6f7da2b93cab395d52a80c7ea4e88069bc5) and [HEA evidence recovery](https://github.com/mehtaarnav/ai-philosophy/commit/800c088e1927e194a7ddaccf08dce3ba10fbeb22). PR #1 and PR #2 heads are already ancestors of the first parent. Original branches, prior commits and raw research documents are retained. The primary register retains its established C01–C20 identifiers. The HEA-specific records are appended under new canonical identifiers rather than reusing numbers.

## Canonical crosswalk

| Branch-local identifier on HEA parent | Canonical identifier | Referent |
|---|---|---|
| C16 | C21 | Paris-regime decision-specific measurement certificate |
| C17 | C22 | Recovery of source fatigue-rate curves and crossover witnesses |
| S16 | S37 | ASTM E647-24 |
| S17 | S38 | Damelin, Ragozin and Werman |
| S18 | S39 | Kohout |
| S19 | S40 | Probabilistic fatigue life prediction |
| S20 | S41 | Chen et al. HEA fatigue workbook |
| R08, R09 | R08, R09 | HEA research evidence (no collision) |

Historical raw files and the original parent commits keep their original identifiers. When a raw file refers to HEA C16/C17, use this crosswalk, not the detection-value records. The compiled wiki, log, sources and navigation use the canonical numbers. The initial Phase XXIII register and its earlier research documents are not renumbered.

## Verification scope

The merged tree retains the pinned Lean toolchain, source, existing Python/Node verification, and wiki lint. The HEA branch's existing addition to the numerical workflow replays the synthetic Paris decision certificate against its recorded output. Workflow results for the integration commit must be observed before claiming a pass. The external workbook recovery and published-data replays have independent input requirements; prior executed outputs are preserved but are not claimed as fresh replays merely by this integration.

No merge to main or change to ARENA architecture is authorized by this record.
