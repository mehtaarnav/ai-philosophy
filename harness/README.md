# ARENA v1 — file-based research session handoff

No model provider adapter, API key, paid API, or GitHub Models integration is used. Mistral Vibe Code, ChatGPT, Gemini, and any external agent that can read a stage packet and produce JSON can participate. Git is the durable checkpoint; GitHub Actions derives the next packet from the verified committed prefix. One bounded cycle comprises 11 accepted roles: divergence, three constructions, three unified critic/provenance reviews, three evolutions, and allocation/curation.

## Start a campaign (only after owner approves a real case)

After this implementation is merged to main, branch from the reviewed main commit. Use one campaign per branch, with a new lowercase ID (letters, digits, hyphens). Commit campaigns/<id>/case.json only:

    {
      "id": "approved-case-id",
      "owner_approved": true,
      "base_commit": "REPLACE_WITH_40_HEX_APPROVED_MAIN_COMMIT",
      "task": "Exact approved scientific question and target decision",
      "context": "Definitions, access instructions, known inputs; no hidden rubric",
      "sources": ["Pinned public source URLs and version identifiers"],
      "session_budget": "Owner-approved equal session/time constraints for both arms",
      "max_invocations": 11
    }

The case must be reviewed by the owner, not fabricated by a worker; the Boolean records that review, it is not authentication. The base must be on origin/main. Only case and response files may differ from the base; their initial committed content is immutable on that branch. Do not include private data, secrets, answer keys or evaluation control labels. The user can approve a smaller stage cap, but a cap below 11 deliberately stops the cycle early. The v1 cap is accepted handoffs, not unobservable internal API calls/tokens. External runtime limits remain owner-managed. Archive an unsuccessful or interrupted branch and resume from its last good commit on a new branch; do not erase rejected history.

## Run a stage

1. Every push runs ARENA handoff. Open the successful workflow run for the exact branch commit and download arena-stage-packets. It contains next-stage.md, next-stage.json and state.json (inside the campaign subdirectory for --all). The same read-only workflow supports manual workflow_dispatch after merge to main. Choose the campaign branch and ID.
2. Give next-stage.md or next-stage.json to a fresh external session. For Git-capable Mistral Vibe, instruct it to work on the specified campaign branch (or branch from its latest accepted commit), execute the packet, and commit only the exact response_path with the response_template envelope. No source checkout is required for chat-only agents: paste the packet and commit their returned JSON through GitHub. External sessions may fetch public case sources and run their own investigation. Candidate code/data for mechanical replay is embedded as UTF-8 strings in answer.artifacts; no extra campaign files or executable shell commands. Large data remain at pinned public sources; only small self-contained replay fixtures can be embedded in v1.
3. Push the response. CI replays all committed responses sequentially, validates packet SHA-256, checks evidence after both construction and evolution, and emits the next packet automatically. The Git response ledger is the checkpoint; no bot commits to main and no write token is needed. Use the generated packet from the successful CI run, not a stale copy. A failed check blocks advancement. On rejection, preserve the failed branch and start a new branch from the last good commit with a corrected response.
4. After all 11 responses, state.json reports review-required and contains the curator's allocation/frontier proposal. The owner reviews scientific significance and any separate frontier update. At most two hypotheses may be renewed, with reasons and next actions. A subsequent cycle requires a new owner-approved campaign; link prior evidence in prior_cycle/context. Budget deferral is not refutation.

For agents with a shell and the necessary verifier images, the same packet is reproducible locally from a clean committed branch:

    python harness/orchestrator.py --mode handoff --campaign approved-case-id --out-dir /tmp/arena-packet

No local shell is needed for the workflow artifact route. Use the GitHub Actions result as the authoritative verification. Do not advance on local or external claims alone.

## Mechanical checks and scope

Existing repository CI continues to run the original numerical, Lean 4.19.0, independent Python and wiki checks. Handoff verifier accepts Markdown, text, JSON, CSV and checked Python, JavaScript, Lean files. Every executable must have a check entry such as {"file":"witness.py"} or {"file":"witness.lean","theorems":["namespace.theorem"]}. No arbitrary shell or network access. Docker mounts only the disposable evidence folder read-only and imposes process, memory, execution-time and output limits. Each executable is rerun twice; output hashes must match. Lean's generated axiom checks allow propext, Classical.choice, Quot.sound; candidate Lean uses a separately built pinned toolchain image when needed. This is an integrity and replay filter, not a formal adversarial proof attestation or a test of intellectual significance. Text-only stages are marked text integrity only. Research using large external datasets needs independently repeated analysis, not a misleading small-fixture claim.

The CI smoke suite simulates a complete 11-stage Git ledger, checkpoint resume, wrong/stale packet, gap, immutable case and response, control-plane diff, failed verification, and actual isolated Python/Node witnesses. No frontier model was invoked in these fixtures.

## Pilot

See [preregistration protocol](../frontier/PILOT.md). The owner/independent setter selects fresh cases privately before execution, including adequate-evidence controls. Both arms use the same model/runtime access and comparable session/time constraints. Blind review judges the substantive output, not the number of files, the curator's opinion or CI passes. No pilot has been executed. No model/API secrets are required.
