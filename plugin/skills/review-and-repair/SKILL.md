---
name: review-and-repair
description: Independently grade specialist documents, stories or code against source evidence, repair concrete defects and preserve first-pass failure history before phase acceptance.
---
# Review and repair

Read docs/AGENT_OPERATING_CONTRACT.md and docs/AGENT_EVALUATIONS.md. The parent owns phase state and approval. This procedure is routine quality work inside approved scope, not another user approval checkpoint.

1. Freeze source/instruction/output hashes. Ask a reviewer distinct from the producer to inspect raw evidence and output. Do not leak a preferred answer. Use concrete rubric judgments and identify component/case/source IDs. Missing evidence is not proof of failure, but unsupported success claims fail.
2. Inspect grouped components down to meaningful descendants. Outer frame bounds alone do not specify inner icon/text arrangement, line height, spacing or alignment. Accept useful component grouping only when all child geometry/style/resource details and QA assertions remain traceable. Do not reward word count or a root-only catch-all.
3. Preserve every failed output and review in attempt history. Return specific defects to the specialist for a minimal task-local revision. Do not change product routes, stack, contracts, external scope or evaluation thresholds to pass. Material changes go to the consolidated plan checkpoint.
4. Re-run deterministic checks and independent review on exact revised hashes. For code/UI, run affected real tests and new captures; edited source is not executed evidence. A model reviewer is calibrated evidence, not a substitute for required native execution or product-owner sampling.
5. Repeat up to two repair rounds. If still failing, leave the phase blocked with concrete unresolved defects; continue independent work. Do not drop failures from the trial set or invent reviewer results. Report first-pass success separately from accepted-after-repair outcomes.
6. Parent accepts only validated final output. Draft spec acceptance is separate from implemented screen fidelity and live integration. Store issues/decisions needed for later slices without repeatedly asking for resolved choices.

Before presenting the consolidated plan, write document-review.json using the exact contract in docs/AGENT_EVALUATIONS.md. policy v2 rejects missing, stale, self-authored or defect-bearing review reports. Generate documentHashes through workflow.py document-hashes (or quality_policy.document_hashes), not ad hoc file checksums; JSON formatting normalization must remain consistent.

## Mandatory source-to-render contract

Read docs/RENDER_FIDELITY.md and design-blueprint.json, its original node trees, reference PNGs and asset variants. Use source node IDs to bind every visible region, exact copy, text color versus fill color, font face/weight, local frame and crop. Never replace a full-bleed hero with a thumbnail, remove branding, invent badges/copy, substitute a system serif, or recolor a CTA. Missing gradient stops remain unresolved; any reconstruction must be identified as derived.

Implementation must stage original resources, confirm target membership, resolve the actual registered font PostScript names without fallback, and capture a running native app. Supply resource-bindings.json, render-audit.json and visual-report.json before finishing implementation. Follow the artifact contracts in RENDER_FIDELITY.md. Match viewports; never resize mismatched screenshots to claim a pass. Pixel metrics alone are insufficient: source-node geometry, copy, typography, appearance, resource lookup and component review must pass. Technical repairs within the approved scope do not need another approval; material scope/stack/flow/reference decisions use the existing consolidated gate. Unavailable runtime evidence is blocked/not-run.

## Whole-project screen/data/test acceptance

Read docs/PROJECT_QA.md for policy 3 runs. Apply the source-to-render loop to every approved screen, not only Welcome. Use qa-data-plan.json and edge-case-matrix.json as current hashed inputs. Classify exported example text before seeding; retain per-field observed/synthetic provenance and stable QA record IDs. Implement real migrations/seeds and schema-checked API responses in the existing approved backend. Keep QA data isolated, secrets outside artifacts and production seed disabled.

Bind applicable risks to concrete scenario/riskAssertions in Jira test cases; preserve seed IDs, component/acceptance IDs and exact oracles. Include meaningful unit, UI and backend contract tests. Record executed case mappings and hashes; missing/skipped/failed/stale tests block completion. Never report complete coverage from counts, tags, a single screenshot or mocked APIs. Use one consolidated approval for new material data/contracts/scope; routine approved repairs/tests/Jira synchronization need no new approval.

## Reject placeholder acceptance

Read docs/TEST_ACCEPTANCE.md. Never emit XCTAssertTrue(true), self/literal comparisons or tests that do not exercise the named subject. Read actual production types and UI identifiers, arrange controlled inputs/faults, perform the real action and assert its observable result. Test IDs/counts, comments and xcresult green results cannot replace meaningful test bodies. Run test_source_quality.py on actual Swift files and obtain independent hash-bound unit/UI quality reviews. Review scenario-to-SUT linkage, failure setup, exact oracle and negative control. Keep functional testing distinct from all-screen native visual comparison. Placeholder or unsupported evidence blocks completion; do not bypass the gate or fabricate receipts. Routine repair stays within existing approval.

## Current screen contract and V-model

Follow `docs/SCREEN_IMPLEMENTATION_V_MODEL.md`. Before screen coding, read the current implementation-context packet and open that screen’s original PNG and raw node evidence. Bind Jira + SRS + design + scenario tests; design tests before coding. After implementation navigate the running app with XCUITest, capture the explicit simulator, inspect reference/actual/diff and repair every screen. No green status from placeholder assertions, remembered design or fabricated capture. V-model verification complements MVVM architecture. Preserve failed evidence and ask only for material product/module changes.

## Dynamic behavior regression checkpoint

Read docs/DYNAMIC_BEHAVIOR.md. Policy 3 implementation and final review require a current independent behavior-review.json bound to all implementation sources and current screen/QA/Jira inputs. Run behavior_audit.py; repair empty actions and catch-path example substitutions. Review every screen for API errors/retry, authoritative prices/cart totals, real gallery selection, favourite state/persistence, navigation/mutations and safe areas. Use actual production dependencies and precise native scenario oracles; button presence alone cannot pass. Final review maps exact cases to current executed QA results. Routine fixes within approved scope do not add approval checkpoints.

## rc.9 interaction acceptance

Read docs/INTERACTION_CONTRACTS.md and docs/DESIGN_INPUT_SUPPORT.md. Inspect each design independently. Populate interactionInventory in every screen specification for image-slider, page-indicator, password-visibility, pull-refresh, load-more and like-unlike, with observed/approved scope and state/request/persistence/accessibility rules. Explicitly resolve absent/unknown features; never infer persistence or endpoints from icons. Link every required scenario to distinct unit/UI cases and automation names, interactionAssertions and exact expectedResults. Render contracts into Jira before the existing consolidated approval. Do not add unwanted controls to static designs. Implement actual selections/toggles/async requests, loading/error/cancellation and generation-safe refresh/pagination. Review every scenario and bind final acceptance to current executed native cases. Source triage or button presence alone cannot prove interactions. Never reuse a previous project’s data, routes or visual tokens for a different design.

## rc.10 acceptance and story order

Read docs/EVIDENCE_AND_STORY_DELIVERY.md. Follow design-source-trace, evidence-integrity and sequential-story-delivery procedures. Source-element design-trace.json is mandatory before documentation approval; do not replace screen details with broad component labels. A structured ZIP alone now uses explicit archive-hash identity (no fabricated Figma URL); URL input remains supported. Reject copied-reference actual images, unregistered native captures, cloned test bodies, unbound test-review oracles and native counts/IDs not present in the real xcresult. Pick exactly one approved Jira story/subtask sequence on its actual branch; parent owns story-begin/verify/deliver and real connector calls. Verify native tests, API behavior and every affected source element before commit/PR/CI and the next story. Preserve failed evidence, history and unchanged source archives. Keep the final integrated all-screen checks; never infer production readiness from plugin regression counts.
