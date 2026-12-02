---
name: traceability
description: Execute the review phase of the iOS ADLC quality workflow with approved project decisions, current evidence and transactional gates.
---
# traceability

Read `<plugin-root>/docs/QUALITY_WORKFLOW.md` for the artifact contract and `<plugin-root>/docs/HOST_WORKFLOW.md` for journaling. Resolve plugin paths from this installed skill; use the project interpreter outside the plugin folder.

## Procedure

Map every requirement to Jira parent/test-subtask keys, source files, actual test IDs, report files and commit/branch. Validate manifests and current hashes. Perform architecture-audit.json review and visual-report.json review against approved references. Synchronize Jira by authenticated update and provider read-back; use revision-specific effect source IDs and operation:update receipts. Produce jira-sync-report.json matching actual source/test mappings. Report unresolved issues; never set passed simply because schema coverage is complete.

Inspect workflow.py status/next before starting. The parent begins the phase, owns its nonce and performs live connector calls. Return only task-local artifact paths, hashes, requirement coverage, verified findings and gaps. Never approve documents, modify run SQLite directly, bypass a dependency, disable quality policy or claim evidence that was not observed.

If a phase is blocked, preserve its artifacts and let the parent continue independent discovery/documentation work. Stop writes and coding at the explicit documentation approval boundary. Apply supported invalidation after changes; preserve confirmed external receipts.

## Completion

Return status, outputs, evidence and issues. The parent validates artifacts and finishes `review` through workflow.py. Passing schema checks alone does not prove quality, live integration or release readiness.

## Screen-specific quality contract
Read docs/SCREEN_STORY_CONTRACT.md and the current project’s original design evidence. Populate screen-specifications.json and linked detailed test cases; recommended routes/analytics require user approval. Render Jira previews before document approval. Use agent_context.py for scoped current artifact hashes. Parent connector must read back story/subtask content and parent links before recording confirmation. Never replace the rendered description with a short requirement statement.

## Continuity and approval discipline

Read docs/AGENT_OPERATING_CONTRACT.md before executing this role. Load workflow memory and the current scoped agent-context manifest; current approved artifacts take priority over remembered suggestions. Reuse recorded user decisions and batch only material missing choices. The parent captures one explicit module/flow/stack/document and integration-scope approval. Routine work within that scope proceeds without per-phase or per-story prompts. Specialists cannot approve, mutate shared phase state or perform connector writes. Return evidence, changed paths, executed test results and unresolved blockers; never claim intended output as verified output.

## Current screen contract and V-model

Follow `docs/SCREEN_IMPLEMENTATION_V_MODEL.md`. Before screen coding, read the current implementation-context packet and open that screen’s original PNG and raw node evidence. Bind Jira + SRS + design + scenario tests; design tests before coding. After implementation navigate the running app with XCUITest, capture the explicit simulator, inspect reference/actual/diff and repair every screen. No green status from placeholder assertions, remembered design or fabricated capture. V-model verification complements MVVM architecture. Preserve failed evidence and ask only for material product/module changes.

### Flutter requirements and visual evidence

Use `native-requirements-audit` to re-read source, host and native evidence against structured requirements/SRS and exact Jira scenario oracles. Keep unsupported SRS cases, unresolved criteria and durable/provider/permission effects open. Use `native-visual-audit` to bind every imported screen to a unique registered native capture and compare all source-node bounds, including tab bars/backgrounds. Follow `docs/FLUTTER_REQUIREMENT_AND_VISUAL_EVIDENCE.md`. Diagnostic thresholds and structural mappings cannot approve test semantics, visual fidelity or production delivery. Exit 2 remains an open gap/review state; never treat it as success or substitute a self-authored independent-review identity.

### Current evidence-plan preparation

Use `evidence-plan-draft` and `scroll-reference-audit` per `docs/FLUTTER_EVIDENCE_PLAN.md`. Reset historical applicability/approval/executable bindings rather than migrating them. Exact text and related-case associations are candidates only. Require explicit offsets, fixed nodes, authored reference files and state/node/capture declarations; top/bottom names and a fully populated local contract do not verify runtime state. Both draft and complete reference-contract review states remain exit 2; never clear visual/lifecycle/production gates from them.

### Criterion-level Flutter planning

Use `obligation-plan-draft`, `obligation-plan-audit` and `obligation-plan-export` per `docs/FLUTTER_VERIFICATION_OBLIGATIONS.md`. Require every criterion on every declared screen, minor source-node declarations, explicit layer applicability and meaningful case oracles. Keep non-session effects, unsupported categories, current decisions and independent review open. Generated case IDs, synchronized SRS references and local story previews are not implemented tests, Jira records or branch authorization. Even a complete authored graph remains exit 2 pending review/execution; never waive required layers by changing counts.
