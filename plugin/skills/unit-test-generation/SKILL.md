---
name: unit-test-generation
description: Execute the unit-tests phase of the iOS ADLC quality workflow with approved project decisions, current evidence and transactional gates.
---
# unit-test-generation

Read `<plugin-root>/docs/QUALITY_WORKFLOW.md` for the artifact contract and `<plugin-root>/docs/HOST_WORKFLOW.md` for journaling. Resolve plugin paths from this installed skill; use the project interpreter outside the plugin folder.

## Procedure

Read approved cases and Jira test subtasks. Implement behavioral tests for view models, validation, failures, sessions, repositories and backend contracts. Use injected doubles where appropriate and real contract tests for integrations. Tests must assert outcomes and catch regressions, not mirror source text. Record actual test IDs and hashes against each requirement. Keep frontend mock tests distinct from live backend evidence; update corresponding Jira test subtasks after execution.

Inspect workflow.py status/next before starting. The parent begins the phase, owns its nonce and performs live connector calls. Return only task-local artifact paths, hashes, requirement coverage, verified findings and gaps. Never approve documents, modify run SQLite directly, bypass a dependency, disable quality policy or claim evidence that was not observed.

If a phase is blocked, preserve its artifacts and let the parent continue independent discovery/documentation work. Stop writes and coding at the explicit documentation approval boundary. Apply supported invalidation after changes; preserve confirmed external receipts.

## Completion

Return status, outputs, evidence and issues. The parent validates artifacts and finishes `unit-tests` through workflow.py. Passing schema checks alone does not prove quality, live integration or release readiness.

## Screen-specific quality contract
Read docs/SCREEN_STORY_CONTRACT.md and the current project’s original design evidence. Populate screen-specifications.json and linked detailed test cases; recommended routes/analytics require user approval. Render Jira previews before document approval. Use agent_context.py for scoped current artifact hashes. Parent connector must read back story/subtask content and parent links before recording confirmation. Never replace the rendered description with a short requirement statement.

## Continuity and approval discipline

Read docs/AGENT_OPERATING_CONTRACT.md before executing this role. Load workflow memory and the current scoped agent-context manifest; current approved artifacts take priority over remembered suggestions. Reuse recorded user decisions and batch only material missing choices. The parent captures one explicit module/flow/stack/document and integration-scope approval. Routine work within that scope proceeds without per-phase or per-story prompts. Specialists cannot approve, mutate shared phase state or perform connector writes. Return evidence, changed paths, executed test results and unresolved blockers; never claim intended output as verified output.

## Executable test oracles for draft behavior

Unknown routing/API decisions must remain unknown. This does not permit tests whose only expected result is “follow the approved policy.” Split each test into observed rendering assertions and explicitly proposed runtime assertions. For every case, name the action, test data, expected state/value/count and rejection behavior. If a prerequisite contract is absent, mark the case proposed/unknown and state the concrete recommended oracle with its decision dependency; never imply approval. Include repeat-action, negative hit regions, input boundary, cancellation/error and accessibility assertions when applicable. A label such as errors or rapid-tap is not coverage. Use unknown-route cases to verify no route is asserted as observed; product implementation awaits the chosen destination.

## Whole-project screen/data/test acceptance

Read docs/PROJECT_QA.md for policy 3 runs. Apply the source-to-render loop to every approved screen, not only Welcome. Use qa-data-plan.json and edge-case-matrix.json as current hashed inputs. Classify exported example text before seeding; retain per-field observed/synthetic provenance and stable QA record IDs. Implement real migrations/seeds and schema-checked API responses in the existing approved backend. Keep QA data isolated, secrets outside artifacts and production seed disabled.

Bind applicable risks to concrete scenario/riskAssertions in Jira test cases; preserve seed IDs, component/acceptance IDs and exact oracles. Include meaningful unit, UI and backend contract tests. Record executed case mappings and hashes; missing/skipped/failed/stale tests block completion. Never report complete coverage from counts, tags, a single screenshot or mocked APIs. Use one consolidated approval for new material data/contracts/scope; routine approved repairs/tests/Jira synchronization need no new approval.

## Actual backend consumer checkpoint

Read docs/CLIENT_CONTRACTS.md and skills/client-contract-verification/SKILL.md. Before bulk screen implementation, capture actual QA responses and run native production DTO decoding plus bundle font/image lookup. Wire actual navigation/add/checkout actions and observable errors; reject no-op closures and tests that merely assert buttons exist. Policy 3 endpoint plans and receipts now require hash-bound native consumer test mappings. Static compatibility is triage only. Preserve existing approvals for routine repairs; use the consolidated gate only for material scope/contract changes.

## Reject placeholder acceptance

Read docs/TEST_ACCEPTANCE.md. Never emit XCTAssertTrue(true), self/literal comparisons or tests that do not exercise the named subject. Read actual production types and UI identifiers, arrange controlled inputs/faults, perform the real action and assert its observable result. Test IDs/counts, comments and xcresult green results cannot replace meaningful test bodies. Run test_source_quality.py on actual Swift files and obtain independent hash-bound unit/UI quality reviews. Review scenario-to-SUT linkage, failure setup, exact oracle and negative control. Keep functional testing distinct from all-screen native visual comparison. Placeholder or unsupported evidence blocks completion; do not bypass the gate or fabricate receipts. Routine repair stays within existing approval.

## Dynamic behavior regression checkpoint

Read docs/DYNAMIC_BEHAVIOR.md. Policy 3 implementation and final review require a current independent behavior-review.json bound to all implementation sources and current screen/QA/Jira inputs. Run behavior_audit.py; repair empty actions and catch-path example substitutions. Review every screen for API errors/retry, authoritative prices/cart totals, real gallery selection, favourite state/persistence, navigation/mutations and safe areas. Use actual production dependencies and precise native scenario oracles; button presence alone cannot pass. Final review maps exact cases to current executed QA results. Routine fixes within approved scope do not add approval checkpoints.

## rc.9 interaction acceptance

Read docs/INTERACTION_CONTRACTS.md and docs/DESIGN_INPUT_SUPPORT.md. Inspect each design independently. Populate interactionInventory in every screen specification for image-slider, page-indicator, password-visibility, pull-refresh, load-more and like-unlike, with observed/approved scope and state/request/persistence/accessibility rules. Explicitly resolve absent/unknown features; never infer persistence or endpoints from icons. Link every required scenario to distinct unit/UI cases and automation names, interactionAssertions and exact expectedResults. Render contracts into Jira before the existing consolidated approval. Do not add unwanted controls to static designs. Implement actual selections/toggles/async requests, loading/error/cancellation and generation-safe refresh/pagination. Review every scenario and bind final acceptance to current executed native cases. Source triage or button presence alone cannot prove interactions. Never reuse a previous project’s data, routes or visual tokens for a different design.

## rc.10 acceptance and story order

Read docs/EVIDENCE_AND_STORY_DELIVERY.md. Follow design-source-trace, evidence-integrity and sequential-story-delivery procedures. Source-element design-trace.json is mandatory before documentation approval; do not replace screen details with broad component labels. A structured ZIP alone now uses explicit archive-hash identity (no fabricated Figma URL); URL input remains supported. Reject copied-reference actual images, unregistered native captures, cloned test bodies, unbound test-review oracles and native counts/IDs not present in the real xcresult. Pick exactly one approved Jira story/subtask sequence on its actual branch; parent owns story-begin/verify/deliver and real connector calls. Verify native tests, API behavior and every affected source element before commit/PR/CI and the next story. Preserve failed evidence, history and unchanged source archives. Keep the final integrated all-screen checks; never infer production readiness from plugin regression counts.

### Criterion-level Flutter planning

Use `obligation-plan-draft`, `obligation-plan-audit` and `obligation-plan-export` per `docs/FLUTTER_VERIFICATION_OBLIGATIONS.md`. Require every criterion on every declared screen, minor source-node declarations, explicit layer applicability and meaningful case oracles. Keep non-session effects, unsupported categories, current decisions and independent review open. Generated case IDs, synchronized SRS references and local story previews are not implemented tests, Jira records or branch authorization. Even a complete authored graph remains exit 2 pending review/execution; never waive required layers by changing counts.
