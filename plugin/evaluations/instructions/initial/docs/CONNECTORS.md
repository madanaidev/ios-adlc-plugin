# Host connector contracts

This package does not ship a standalone MCP client. Authenticated operations are performed by the host agent using capabilities installed by each user. The offline CLI does not authenticate, fetch Figma, create Jira issues or publish GitHub PRs.

## Capability preflight
Discover available tool names and inspect their actual schemas. Record availability and a successful read receipt separately; installation alone does not prove access. Request the minimum scope for the phase. Keep OAuth/PAT credentials inside the host credential system, never models, logs, URLs or source.

| Service | Required read capabilities | Write capability |
| --- | --- | --- |
| Figma | file/page/frame metadata, design context, screenshot, variables | None |
| Jira | project metadata, issue types/required fields, paginated issue search | Create issue in the selected project |
| GitHub | repository, branch and existing PR reads | Push feature branch and create PR |
| Xcode | local macOS developer tooling, schemes and destinations | Local build/test |

Tool names differ by host/version. Never hardcode a guessed tool or endpoint. A missing required capability blocks that phase with the exact capability and remediation. Continue independent offline work where useful.

## Figma ingestion
Parse the URL with the CLI. Read metadata first, select the scope, fetch detailed context in bounded batches, and check nodes against screenshot/metadata. Keep source receipts with tool name, retrieval time, file key/node IDs, selected scope and omissions. Reject tool errors disguised as empty results. No access means blocked, not zero screens. Stable screen IDs are keyed by actual Figma node IDs. Requirements from component nodes require component node metadata in the design model.

## Jira create protocol
1. Resolve target project and supported issue types/required fields from read tools.
2. Validate models/SRS and plan. Obtain authorization from the user or existing explicit session instructions, subject to host policy. Config flags and model mode express preference, not authority.
3. Compute a stable marker from Figma file key and persistent plan/source requirement IDs. Persist the marker before writes; include it in supported labels or description. Reuse previous plan→key receipts.
4. Search marker and requirement IDs within the selected project, following every page. If matches are ambiguous, block; if one confirmed match exists, record/reuse it. Record the tool receipt, query and time; set performed only after a real search.
5. Create one issue at a time with current metadata-supported fields. Persist response key/ID/project and plan ID immediately using atomic write. Do not persist secret headers.
6. A timeout can mean creation succeeded. Reconcile by the marker before retrying; if a definitive result cannot be obtained, stop. Never blanket-retry a partially successful batch.
7. Set createdKeys and traceability only from confirmed receipts. Preserve receipts across regeneration/resume. Updates and deletions are separate actions, not implied by design diffs.

## GitHub publication
Confirm remote/base/feature branch and existing PR. Persist commit SHA, test receipts and returned PR URL. An uncertain create is reconciled by branch, not repeated blindly. Publishing does not authorize merging, releasing or force pushing.

## Error decisions
Permission/authentication error: blocked with account/capability remediation. Invalid input/model: failed with path and schema error. Read rate limit: obey provider response, use bounded retry; do not invent data. Uncertain write: reconcile before any retry. Redact credentials while retaining useful diagnostic context.

## Policy v2 continuity

Read AGENT_OPERATING_CONTRACT.md and QUALITY_WORKFLOW.md. The consolidated module/flow/document and integration-scope checkpoint replaces per-phase approval requests. Durable sourced memory and current artifact hashes govern resumption; routine authorized execution does not need repeated approval. This candidate still requires real host acceptance.
