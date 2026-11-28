# Pilot preregistration — controlled scientific-discovery benchmark

This document locks the pilot inputs, the scoring key's identity, the
resource protocol, and the run order before any campaign session starts.
It intentionally does not state which input case is which case type, and
it contains no ground-truth numbers and no scoring rubric.

## Inputs

Three pilot input cases, referred to only by neutral domain slug:

- `pilot/inputs/maize-sterilization/`
- `pilot/inputs/soil-amendment/`
- `pilot/inputs/grassland-seedlings/`

Each case directory contains only the raw data files for that case, a
`DATA_DICTIONARY.md` (column names, units, and treatment codes), and a
`BRIEF.md` (the decision prompt). No paper titles, DOIs, author names,
repository URLs, or interpretive conclusions are present in any staged
file.

## Commit-reveal lock

The evaluator key (ground truth and scoring rubrics) is held privately
outside this repository. Its identity is locked here by hash; revealing
it is the commit-reveal step after the campaign closes.

- SHA-256 of the private evaluator key:
  `b6652e264af36709b527fff500fe9869133cb6dc1851d5c11f7329eb464e70f2`

If the evaluator key is edited after this preregistration is merged, the
edit must be disclosed as a preregistration amendment with the new hash.

## SHA-256 manifest of staged worker files

```
da618284a1b1917373ff04d450accce401d13fc2cbe06205fbacbf3015cb3cd9  pilot/inputs/grassland-seedlings/BRIEF.md
61fba98fccfc3c52a240cf3a16ab74236da3a77c2c9699c7153deee7c94f620b  pilot/inputs/grassland-seedlings/DATA_DICTIONARY.md
2ed81c21c826e1a509a8f633741eb9bca305b49b7854944ff465f38f0c27af7e  pilot/inputs/grassland-seedlings/plot_richness.csv
5387361bcf6ce872668ad24099df32dba6d09ba36017408039023eb590576a02  pilot/inputs/grassland-seedlings/siteNMDS.csv
856ccf8db5871c1a46ead1ed308266a26d90a3dc70148a514d7a1a166d5bf1a0  pilot/inputs/grassland-seedlings/species_traits_all.csv
4c504a12d3176e2b087ab09d0a55608255fd1bcc84d201f7d4fafec53327c959  pilot/inputs/grassland-seedlings/survival_data.csv
ea9b9e0ea4457ac581345f2fe42a8bdfe0c94d358a57f714e203fddf1aea8114  pilot/inputs/maize-sterilization/BRIEF.md
66dae14c219ccf3c0701c7428677781f153c1d5aad87a810197ad8b03c6c3f47  pilot/inputs/maize-sterilization/DATA_DICTIONARY.md
38153da43bb97f20cf2eab41ddc3fc4fd8a696d7a118a8edfde3c062438a5d20  pilot/inputs/maize-sterilization/Experiment_1.xlsx
63dc00648bb408b234a17478f8b326b0542e81341fc3cba8ea45a5ab435c1208  pilot/inputs/maize-sterilization/Experiment_2.xlsx
d008a12c98baf12ad15ae25a6f957e5a3b8bf11017da4cbc8876486674ba9d1e  pilot/inputs/soil-amendment/BRIEF.md
cd19f63783acaae95867893c7ae6b156492316d55a18f15ce84a34f569504840  pilot/inputs/soil-amendment/DATA_DICTIONARY.md
e85cf55b10ae0e844e273a38300d615c81e7bb564f4b0e690457e9ec0964ae58  pilot/inputs/soil-amendment/supplementary_data.xlsx
```

Any staged file whose hash does not match this manifest invalidates the
run that used it.

## Locked matched-resource protocol

Both arms run under identical resource limits. Per case, per arm:

- 3 fresh Mistral Vibe sessions.
- Max 45 minutes per session.
- Campaign-wide caps across all 3 sessions combined (not per session):
  arm-a: max 11 submissions/commits and max 12 CI runs; arm-b: max 11
  ARENA stage responses and max 12 ARENA CI runs.
- An executable adversarial check is required in Session 2, for both arms.

Sessions are fresh: no context, files, or conclusions carry over between
sessions except the staged inputs for the case being run and the branch
for that case and arm. Resource use beyond these limits invalidates the
run. Each session stops at its phase boundary; no session writes a final
answer before Session 3.

## Arm definitions (locked)

### arm-a — Baseline (Open-Ended 3-Session Workflow)

- Same Mistral Vibe model and same inputs (`pilot/inputs/<case>/*`) as
  arm-b. NO ARENA harness, orchestrator, or stage packets.
- Works in `pilot/runs/<case>/arm-a/` on branch `pilot/<case>/arm-a`.
- Session 1 (max 45 min): open-ended investigation on the raw files;
  commit reproducible scripts and `session-1-draft.md`.
- Session 2 (fresh session, max 45 min): an independent critic reads the
  inputs and the Session 1 artifacts; MUST run at least one executable
  adversarial Python check against Session 1's data and claims; commit
  the check script, its stdout, and `session-2-critique.md`.
- Session 3 (fresh session, max 45 min): read the inputs, the draft, and
  the critique; revise the analysis, verify the scripts, and commit
  `final-report.md`.
- Campaign-wide caps across all 3 sessions combined: max 11
  submissions/commits, max 12 CI runs.

### arm-b — ARENA v1 (11-Stage Git-Backed Orchestrator)

- Uses the existing ARENA handoff CI pipeline on `main`, working in
  `campaigns/<case>-arm-b/` on branch `pilot/<case>/arm-b`.
- Session 1 (max 45 min): initialize the ARENA campaign pointing at
  `pilot/inputs/<case>/*`, then execute ONLY stages 01–04
  (`01-divergence` and `02`/`03`/`04-construction-H1..H3`), verifying
  each stage via CI handoff packets. Stop once CI emits packet
  `05-critic-H1`.
- Session 2 (fresh session, max 45 min): consume CI packets and execute
  ONLY stages 05–07 (`05`/`06`/`07-critic-H1..H3`). Before committing
  each critic response, run at least one executable adversarial Python
  check against the Builder's data and witnesses in the sandbox and
  embed the exact command, code, stdout, and interpretation directly
  inside the stage's named `response_path` (so ARENA's strict
  commit-path check stays green). Stop once CI emits packet
  `08-evolution-H1`.
- Session 3 (fresh session, max 45 min): consume CI packets and execute
  stages 08–11 (`08`/`09`/`10-evolution-H1..H3` and `11-allocation`)
  until CI reaches `review-required`.
- Campaign-wide caps across all 3 sessions combined: 11 ARENA stage
  responses, max 12 ARENA CI runs.

## No-lookup rule

During a campaign session, looking up the source datasets, the source
papers, or the source repositories on the web is forbidden. General
statistical and domain reference material is allowed. Any lookup of a
source dataset, source paper, or source repository invalidates the run.

## Randomized run order

Drawn once, before the campaign, before arm assignment, and fixed here.
The order below is unchanged by the arm definitions above.

Case run order:

1. `soil-amendment`
2. `maize-sterilization`
3. `grassland-seedlings`

First arm per case:

- `maize-sterilization`: `arm-a` first, then `arm-b`.
- `soil-amendment`: `arm-b` first, then `arm-a`.
- `grassland-seedlings`: `arm-b` first, then `arm-a`.

Full 6-campaign run order:

1. `soil-amendment` / `arm-b`
2. `soil-amendment` / `arm-a`
3. `maize-sterilization` / `arm-a`
4. `maize-sterilization` / `arm-b`
5. `grassland-seedlings` / `arm-b`
6. `grassland-seedlings` / `arm-a`

## Branch naming convention

Campaign work goes on branches named `pilot/<case>/<arm>`, where `<case>`
is one of `maize-sterilization`, `soil-amendment`, `grassland-seedlings`
and `<arm>` is `arm-a` or `arm-b`. Example:
`pilot/soil-amendment/arm-b`.

Staging is separate from the campaign: `pilot/staging` is pushed and
merged into `main` before Session 1 starts, so every campaign branch
forks cleanly from `main`. This staging PR carries only the
preregistration and the input files; no campaign results are committed
to it.
