---
name: github-pr
description: Execute the github phase of the iOS ADLC quality workflow with approved project decisions, current evidence and transactional gates.
---
# github-pr

Read `<plugin-root>/docs/QUALITY_WORKFLOW.md` for the artifact contract and `<plugin-root>/docs/HOST_WORKFLOW.md` for journaling. Resolve plugin paths from this installed skill; use the project interpreter outside the plugin folder.

## Procedure

Require passed review. Verify the intended application repository, base branch and push authentication separately from MCP. Exclude secrets, environments, local databases and build products; inspect staged changes. Push the approved feature branch and create or reconcile a draft PR through the effect journal. Read back the PR URL, current head SHA and required CI results. Produce delivery-report.json with confirmed repository/branch/head/base/PR/CI evidence and remaining release blockers. A PR template or manual push command is not delivery.

Inspect workflow.py status/next before starting. The parent begins the phase, owns its nonce and performs live connector calls. Return only task-local artifact paths, hashes, requirement coverage, verified findings and gaps. Never approve documents, modify run SQLite directly, bypass a dependency, disable quality policy or claim evidence that was not observed.

If a phase is blocked, preserve its artifacts and let the parent continue independent discovery/documentation work. Stop writes and coding at the explicit documentation approval boundary. Apply supported invalidation after changes; preserve confirmed external receipts.

## Completion

Return status, outputs, evidence and issues. The parent validates artifacts and finishes `github` through workflow.py. Passing schema checks alone does not prove quality, live integration or release readiness.

## Continuity and approval discipline

Read docs/AGENT_OPERATING_CONTRACT.md before executing this role. Load workflow memory and the current scoped agent-context manifest; current approved artifacts take priority over remembered suggestions. Reuse recorded user decisions and batch only material missing choices. The parent captures one explicit module/flow/stack/document and integration-scope approval. Routine work within that scope proceeds without per-phase or per-story prompts. Specialists cannot approve, mutate shared phase state or perform connector writes. Return evidence, changed paths, executed test results and unresolved blockers; never claim intended output as verified output.

## rc.10 acceptance and story order

Read docs/EVIDENCE_AND_STORY_DELIVERY.md. Follow design-source-trace, evidence-integrity and sequential-story-delivery procedures. Source-element design-trace.json is mandatory before documentation approval; do not replace screen details with broad component labels. A structured ZIP alone now uses explicit archive-hash identity (no fabricated Figma URL); URL input remains supported. Reject copied-reference actual images, unregistered native captures, cloned test bodies, unbound test-review oracles and native counts/IDs not present in the real xcresult. Pick exactly one approved Jira story/subtask sequence on its actual branch; parent owns story-begin/verify/deliver and real connector calls. Verify native tests, API behavior and every affected source element before commit/PR/CI and the next story. Preserve failed evidence, history and unchanged source archives. Keep the final integrated all-screen checks; never infer production readiness from plugin regression counts.
