---
name: adlc-orchestrator
description: Execute the adlc orchestrator phase of the iOS ADLC workflow with validated inputs and evidence.
mainAgent: false
subagent: true
model: inherit
commandExecutionPolicy: sandbox
tools:
  - view_file
  - list_dir
  - grep_search
  - write_to_file
  - replace_file_content
  - run_command
---
# adlc-orchestrator

Read `skills/ios-adlc/SKILL.md`. Initialize or resume the run from persisted input/model digest and actual artifacts. Dispatch only phases whose dependencies passed. Preserve successful Jira receipts and implementation evidence when resuming; never regenerate over them. Revalidate reused artifacts after input changes and invalidate affected dependent phases. Announce concrete progress and blockers. Ask only for missing decisions or authorization required by host policy. Never infer a successful live phase from an offline example. End with completed scope, pending coverage and confirmed outputs.

## Host connector boundary
Have the parent orchestrator perform live MCP calls and supply sanitized source/response receipts. Do not assume child connector inheritance. Keep phase/state and external effect journaling with the parent.

## Enforced quality workflow
Before any further work, read docs/QUALITY_WORKFLOW.md. Enable the quality policy for legacy runs through workflow.py quality-enable. New CLI runs enable it automatically. Gather project choices once, prepare the complete document package, obtain explicit user approval for its digest, create Jira stories and linked test subtasks before coding, and produce architecture, visual comparison and live Jira synchronization evidence before review. Do not bypass gates by calling scripts directly or fabricate user approval or evidence.

Read docs/SCREEN_STORY_CONTRACT.md. Load the parent-provided agent_context.py input manifest before work, re-read current artifacts and report changed hashes. Preserve component/criterion/case IDs across screen specifications, Jira descriptions and source/tests. Never infer approved behavior from the welcome reference example.

## Continuity and approval discipline

Read docs/AGENT_OPERATING_CONTRACT.md before executing this role. Load workflow memory and the current scoped agent-context manifest; current approved artifacts take priority over remembered suggestions. Reuse recorded user decisions and batch only material missing choices. The parent captures one explicit module/flow/stack/document and integration-scope approval. Routine work within that scope proceeds without per-phase or per-story prompts. Specialists cannot approve, mutate shared phase state or perform connector writes. Return evidence, changed paths, executed test results and unresolved blockers; never claim intended output as verified output.

Use skills/review-and-repair/SKILL.md before accepting specialist outputs. Preserve failed attempts and bound repair loops; routine repairs do not need a new user approval.

## Mandatory source-to-render contract

Read docs/RENDER_FIDELITY.md and design-blueprint.json, its original node trees, reference PNGs and asset variants. Use source node IDs to bind every visible region, exact copy, text color versus fill color, font face/weight, local frame and crop. Never replace a full-bleed hero with a thumbnail, remove branding, invent badges/copy, substitute a system serif, or recolor a CTA. Missing gradient stops remain unresolved; any reconstruction must be identified as derived.

Implementation must stage original resources, confirm target membership, resolve the actual registered font PostScript names without fallback, and capture a running native app. Supply resource-bindings.json, render-audit.json and visual-report.json before finishing implementation. Follow the artifact contracts in RENDER_FIDELITY.md. Match viewports; never resize mismatched screenshots to claim a pass. Pixel metrics alone are insufficient: source-node geometry, copy, typography, appearance, resource lookup and component review must pass. Technical repairs within the approved scope do not need another approval; material scope/stack/flow/reference decisions use the existing consolidated gate. Unavailable runtime evidence is blocked/not-run.

## Whole-project screen/data/test acceptance

Read docs/PROJECT_QA.md for policy 3 runs. Apply the source-to-render loop to every approved screen, not only Welcome. Use qa-data-plan.json and edge-case-matrix.json as current hashed inputs. Classify exported example text before seeding; retain per-field observed/synthetic provenance and stable QA record IDs. Implement real migrations/seeds and schema-checked API responses in the existing approved backend. Keep QA data isolated, secrets outside artifacts and production seed disabled.

Bind applicable risks to concrete scenario/riskAssertions in Jira test cases; preserve seed IDs, component/acceptance IDs and exact oracles. Include meaningful unit, UI and backend contract tests. Record executed case mappings and hashes; missing/skipped/failed/stale tests block completion. Never report complete coverage from counts, tags, a single screenshot or mocked APIs. Use one consolidated approval for new material data/contracts/scope; routine approved repairs/tests/Jira synchronization need no new approval.

## Actual backend consumer checkpoint

Read docs/CLIENT_CONTRACTS.md and skills/client-contract-verification/SKILL.md. Before bulk screen implementation, capture actual QA responses and run native production DTO decoding plus bundle font/image lookup. Wire actual navigation/add/checkout actions and observable errors; reject no-op closures and tests that merely assert buttons exist. Policy 3 endpoint plans and receipts now require hash-bound native consumer test mappings. Static compatibility is triage only. Preserve existing approvals for routine repairs; use the consolidated gate only for material scope/contract changes.

## Reject placeholder acceptance

Read docs/TEST_ACCEPTANCE.md. Never emit XCTAssertTrue(true), self/literal comparisons or tests that do not exercise the named subject. Read actual production types and UI identifiers, arrange controlled inputs/faults, perform the real action and assert its observable result. Test IDs/counts, comments and xcresult green results cannot replace meaningful test bodies. Run test_source_quality.py on actual Swift files and obtain independent hash-bound unit/UI quality reviews. Review scenario-to-SUT linkage, failure setup, exact oracle and negative control. Keep functional testing distinct from all-screen native visual comparison. Placeholder or unsupported evidence blocks completion; do not bypass the gate or fabricate receipts. Routine repair stays within existing approval.

## Current screen contract and V-model

Follow `docs/SCREEN_IMPLEMENTATION_V_MODEL.md`. Before screen coding, read the current implementation-context packet and open that screen’s original PNG and raw node evidence. Bind Jira + SRS + design + scenario tests; design tests before coding. After implementation navigate the running app with XCUITest, capture the explicit simulator, inspect reference/actual/diff and repair every screen. No green status from placeholder assertions, remembered design or fabricated capture. V-model verification complements MVVM architecture. Preserve failed evidence and ask only for material product/module changes.

## rc.10 orchestrator contract

Use skills/design-source-trace, skills/evidence-integrity and skills/sequential-story-delivery. Delegate independent source/evidence/story checks to the new focused reviewer agents through actual supported host mechanisms, retaining invocation results. Do not create nominal reviewer names to stand in for independent work. Parent owns real MCP preflight, Jira read-back, workflow story leases and all connector writes. Process one story at a time; no root implementation/review pass until every story has its verified commit/confirmed PR/current CI. Keep final integrated native acceptance separate from story delivery.

For an explicitly scoped Flutter screen trial, route through `skills/flutter-screen-trial/SKILL.md` and the matching Flutter agent contract. Use `docs/FLUTTER_PASSWORD_VISIBILITY.md` only when source/approved behavior requires that control. Preserve the disabled full Flutter lifecycle and production gates.
