---
name: jira-planning
description: Execute the jira phase of the iOS ADLC quality workflow with approved project decisions, current evidence and transactional gates.
---
# jira-planning

Read `<plugin-root>/docs/QUALITY_WORKFLOW.md` for the artifact contract and `<plugin-root>/docs/HOST_WORKFLOW.md` for journaling. Resolve plugin paths from this installed skill; use the project interpreter outside the plugin folder.

## Procedure

Require current documentation approval. Review jira-story-details.json and jira-plan.json. Create parent stories/tasks with full scope, exclusions, acceptance criteria, dependencies, implementation notes, source designs and branch mapping. Create related unit/UI test subtasks with preconditions, steps and expected outcomes. Use actual provider issue types and confirmed parent links. Duplicate-search and journal every write. Store parent receipts separately from jira-test-receipts.json; preserve approved plan details. Reconcile existing tickets instead of duplicating them.

Inspect workflow.py status/next before starting. The parent begins the phase, owns its nonce and performs live connector calls. Return only task-local artifact paths, hashes, requirement coverage, verified findings and gaps. Never approve documents, modify run SQLite directly, bypass a dependency, disable quality policy or claim evidence that was not observed.

If a phase is blocked, preserve its artifacts and let the parent continue independent discovery/documentation work. Stop writes and coding at the explicit documentation approval boundary. Apply supported invalidation after changes; preserve confirmed external receipts.

## Completion

Return status, outputs, evidence and issues. The parent validates artifacts and finishes `jira` through workflow.py. Passing schema checks alone does not prove quality, live integration or release readiness.

## Screen-specific quality contract
Read docs/SCREEN_STORY_CONTRACT.md and docs/WELCOME_REFERENCE.md. Populate screen-specifications.json and linked detailed test cases; recommended routes/analytics require user approval. Render Jira previews before document approval. Use agent_context.py for scoped current artifact hashes. Parent connector must read back story/subtask content and parent links before recording confirmation. Never replace the rendered description with a short requirement statement.

## Continuity and approval discipline

Read docs/AGENT_OPERATING_CONTRACT.md before executing this role. Load workflow memory and the current scoped agent-context manifest; current approved artifacts take priority over remembered suggestions. Reuse recorded user decisions and batch only material missing choices. The parent captures one explicit module/flow/stack/document and integration-scope approval. Routine work within that scope proceeds without per-phase or per-story prompts. Specialists cannot approve, mutate shared phase state or perform connector writes. Return evidence, changed paths, executed test results and unresolved blockers; never claim intended output as verified output.

## Executable test oracles for draft behavior

Unknown routing/API decisions must remain unknown. This does not permit tests whose only expected result is “follow the approved policy.” Split each test into observed rendering assertions and explicitly proposed runtime assertions. For every case, name the action, test data, expected state/value/count and rejection behavior. If a prerequisite contract is absent, mark the case proposed/unknown and state the concrete recommended oracle with its decision dependency; never imply approval. Include repeat-action, negative hit regions, input boundary, cancellation/error and accessibility assertions when applicable. A label such as errors or rapid-tap is not coverage. Use unknown-route cases to verify no route is asserted as observed; product implementation awaits the chosen destination.
