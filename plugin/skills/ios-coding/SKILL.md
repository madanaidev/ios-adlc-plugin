---
name: ios-coding
description: Execute the implementation phase of the iOS ADLC quality workflow with approved project decisions, current evidence and transactional gates.
---
# ios-coding

Read `<plugin-root>/docs/QUALITY_WORKFLOW.md` for the artifact contract and `<plugin-root>/docs/HOST_WORKFLOW.md` for journaling. Resolve plugin paths from this installed skill; use the project interpreter outside the plugin folder.

## Procedure

Require approved documents and passed Jira/test-subtask gate. Work one story slice at a time on its agreed branch; inspect repository rules and preserve changes. Implement separate screens and view models with injected repositories/services; keep I/O outside views. Reuse components, theme colors/typography/assets, localization keys and utilities. Implement agreed state/error/accessibility behavior. Match raw Figma geometry and previews. Use maintained auth libraries and tested database integrations. Compile the slice, record source hashes/requirement IDs and update Jira evidence; no placeholder code or generic UI can count as complete.

Inspect workflow.py status/next before starting. The parent begins the phase, owns its nonce and performs live connector calls. Return only task-local artifact paths, hashes, requirement coverage, verified findings and gaps. Never approve documents, modify run SQLite directly, bypass a dependency, disable quality policy or claim evidence that was not observed.

If a phase is blocked, preserve its artifacts and let the parent continue independent discovery/documentation work. Stop writes and coding at the explicit documentation approval boundary. Apply supported invalidation after changes; preserve confirmed external receipts.

## Completion

Return status, outputs, evidence and issues. The parent validates artifacts and finishes `implementation` through workflow.py. Passing schema checks alone does not prove quality, live integration or release readiness.

## Continuity and approval discipline

Read docs/AGENT_OPERATING_CONTRACT.md before executing this role. Load workflow memory and the current scoped agent-context manifest; current approved artifacts take priority over remembered suggestions. Reuse recorded user decisions and batch only material missing choices. The parent captures one explicit module/flow/stack/document and integration-scope approval. Routine work within that scope proceeds without per-phase or per-story prompts. Specialists cannot approve, mutate shared phase state or perform connector writes. Return evidence, changed paths, executed test results and unresolved blockers; never claim intended output as verified output.

Use swiftui-implementation and swift-concurrency for feature slices; use api-auth-integration for network/session work.

## Mandatory source-to-render contract

Read docs/RENDER_FIDELITY.md and design-blueprint.json, its original node trees, reference PNGs and asset variants. Use source node IDs to bind every visible region, exact copy, text color versus fill color, font face/weight, local frame and crop. Never replace a full-bleed hero with a thumbnail, remove branding, invent badges/copy, substitute a system serif, or recolor a CTA. Missing gradient stops remain unresolved; any reconstruction must be identified as derived.

Implementation must stage original resources, confirm target membership, resolve the actual registered font PostScript names without fallback, and capture a running native app. Supply resource-bindings.json, render-audit.json and visual-report.json before finishing implementation. Follow the artifact contracts in RENDER_FIDELITY.md. Match viewports; never resize mismatched screenshots to claim a pass. Pixel metrics alone are insufficient: source-node geometry, copy, typography, appearance, resource lookup and component review must pass. Technical repairs within the approved scope do not need another approval; material scope/stack/flow/reference decisions use the existing consolidated gate. Unavailable runtime evidence is blocked/not-run.

## Whole-project screen/data/test acceptance

Read docs/PROJECT_QA.md for policy 3 runs. Apply the source-to-render loop to every approved screen, not only Welcome. Use qa-data-plan.json and edge-case-matrix.json as current hashed inputs. Classify exported example text before seeding; retain per-field observed/synthetic provenance and stable QA record IDs. Implement real migrations/seeds and schema-checked API responses in the existing approved backend. Keep QA data isolated, secrets outside artifacts and production seed disabled.

Bind applicable risks to concrete scenario/riskAssertions in Jira test cases; preserve seed IDs, component/acceptance IDs and exact oracles. Include meaningful unit, UI and backend contract tests. Record executed case mappings and hashes; missing/skipped/failed/stale tests block completion. Never report complete coverage from counts, tags, a single screenshot or mocked APIs. Use one consolidated approval for new material data/contracts/scope; routine approved repairs/tests/Jira synchronization need no new approval.

## Actual backend consumer checkpoint

Read docs/CLIENT_CONTRACTS.md and skills/client-contract-verification/SKILL.md. Before bulk screen implementation, capture actual QA responses and run native production DTO decoding plus bundle font/image lookup. Wire actual navigation/add/checkout actions and observable errors; reject no-op closures and tests that merely assert buttons exist. Policy 3 endpoint plans and receipts now require hash-bound native consumer test mappings. Static compatibility is triage only. Preserve existing approvals for routine repairs; use the consolidated gate only for material scope/contract changes.

## Dynamic behavior regression checkpoint

Read docs/DYNAMIC_BEHAVIOR.md. Policy 3 implementation and final review require a current independent behavior-review.json bound to all implementation sources and current screen/QA/Jira inputs. Run behavior_audit.py; repair empty actions and catch-path example substitutions. Review every screen for API errors/retry, authoritative prices/cart totals, real gallery selection, favourite state/persistence, navigation/mutations and safe areas. Use actual production dependencies and precise native scenario oracles; button presence alone cannot pass. Final review maps exact cases to current executed QA results. Routine fixes within approved scope do not add approval checkpoints.

## rc.9 interaction acceptance

Read docs/INTERACTION_CONTRACTS.md and docs/DESIGN_INPUT_SUPPORT.md. Inspect each design independently. Populate interactionInventory in every screen specification for image-slider, page-indicator, password-visibility, pull-refresh, load-more and like-unlike, with observed/approved scope and state/request/persistence/accessibility rules. Explicitly resolve absent/unknown features; never infer persistence or endpoints from icons. Link every required scenario to distinct unit/UI cases and automation names, interactionAssertions and exact expectedResults. Render contracts into Jira before the existing consolidated approval. Do not add unwanted controls to static designs. Implement actual selections/toggles/async requests, loading/error/cancellation and generation-safe refresh/pagination. Review every scenario and bind final acceptance to current executed native cases. Source triage or button presence alone cannot prove interactions. Never reuse a previous project’s data, routes or visual tokens for a different design.

## rc.10 acceptance and story order

Read docs/EVIDENCE_AND_STORY_DELIVERY.md. Follow design-source-trace, evidence-integrity and sequential-story-delivery procedures. Source-element design-trace.json is mandatory before documentation approval; do not replace screen details with broad component labels. A structured ZIP alone now uses explicit archive-hash identity (no fabricated Figma URL); URL input remains supported. Reject copied-reference actual images, unregistered native captures, cloned test bodies, unbound test-review oracles and native counts/IDs not present in the real xcresult. Pick exactly one approved Jira story/subtask sequence on its actual branch; parent owns story-begin/verify/deliver and real connector calls. Verify native tests, API behavior and every affected source element before commit/PR/CI and the next story. Preserve failed evidence, history and unchanged source archives. Keep the final integrated all-screen checks; never infer production readiness from plugin regression counts.
