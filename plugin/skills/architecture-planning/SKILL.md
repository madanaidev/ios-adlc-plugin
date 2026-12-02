---
name: architecture-planning
description: Execute the architecture phase of the iOS ADLC quality workflow with approved project decisions, current evidence and transactional gates.
---
# architecture-planning

Read `<plugin-root>/docs/QUALITY_WORKFLOW.md` for the artifact contract and `<plugin-root>/docs/HOST_WORKFLOW.md` for journaling. Resolve plugin paths from this installed skill; use the project interpreter outside the plugin folder.

## Procedure

Follow the selected and user-recorded stack. Define MVVM boundaries, per-feature screens/view models/domain/repositories, injected services, routing, concurrency/cancellation, shared components/utilities, theme tokens, localized strings and licensed assets/fonts. Document backend framework/auth library/database migrations, dev/staging/prod configuration, secret injection and CI. Avoid custom authentication cryptography. Prepare architecture before documentation approval; do not start coding.

Inspect workflow.py status/next before starting. The parent begins the phase, owns its nonce and performs live connector calls. Return only task-local artifact paths, hashes, requirement coverage, verified findings and gaps. Never approve documents, modify run SQLite directly, bypass a dependency, disable quality policy or claim evidence that was not observed.

If a phase is blocked, preserve its artifacts and let the parent continue independent discovery/documentation work. Stop writes and coding at the explicit documentation approval boundary. Apply supported invalidation after changes; preserve confirmed external receipts.

## Completion

Return status, outputs, evidence and issues. The parent validates artifacts and finishes `architecture` through workflow.py. Passing schema checks alone does not prove quality, live integration or release readiness.

## Continuity and approval discipline

Read docs/AGENT_OPERATING_CONTRACT.md before executing this role. Load workflow memory and the current scoped agent-context manifest; current approved artifacts take priority over remembered suggestions. Reuse recorded user decisions and batch only material missing choices. The parent captures one explicit module/flow/stack/document and integration-scope approval. Routine work within that scope proceeds without per-phase or per-story prompts. Specialists cannot approve, mutate shared phase state or perform connector writes. Return evidence, changed paths, executed test results and unresolved blockers; never claim intended output as verified output.
