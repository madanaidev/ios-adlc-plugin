---
name: ios-adlc
description: Coordinate native iOS delivery from a Figma URL or exported design ZIP, with verified setup, one project intake, selected stack, user-approved documentation, Jira stories/test subtasks, MVVM implementation, visual acceptance and confirmed draft PR delivery.
---
# ios-adlc

Read docs/QUALITY_WORKFLOW.md, docs/HOST_WORKFLOW.md and docs/CONNECTORS.md from the installed plugin root. Use the project-root interpreter, normally <repo>/.venv311/bin/python; do not store its environment inside the replaceable plugin folder.

1. Accept URL or design-export ZIP. Resolve repository and inspect existing work. Verify interpreter, git remote/base branch, design evidence, Jira/GitHub read access and Xcode. Record setup-report.json using actual tool responses; one connection success does not prove push permissions. Ask only for missing setup inputs. Do not repeatedly probe unauthenticated endpoints or dump environment credentials.
2. Collect one intake: web/mobile/both; native/hybrid and platforms; existing/new backend; stack/database preference; deployment/CI; languages/themes; Jira project/repository; demo exceptions. Reuse recorded decisions and existing conventions. Present recommendation, rationale and alternatives. Save stack-decision.json and project-profile.json with the actual user decision. This runtime supports native iOS only; explain runner gaps for other selections and stop implementation.
3. Initialize/resume workflow.py with either the source Figma URL or --export <structured-design.zip> and repository. New CLI runs enable quality policy; enable it explicitly on legacy runs. Import local designs through import_figma_export.py into a new evidence directory. Never reset an existing run or discard receipts.
4. Delegate design, requirements, codebase discovery, architecture and documentation preparation with scoped artifacts. Keep connector authority, approval capture, phase state and shared artifact writes in the parent. Use discovered host subagent mechanisms; reading an agent file is not proof a specialist was invoked. When delegation is unavailable, execute serially and report that limit.
5. Build the complete document package. Run document-digest, present documents and the digest, and deliberately pause for explicit user approval. Record only a host-observed user decision through approve-modules. Never generate approval on the user's behalf. Material changes to approved contents require renewed approval; setup refreshes and JSON formatting do not. Include module-plan.json, integration-scope.json and visual-criteria.json. Use approval-status to explain changed documents. This is the single consolidated approval checkpoint; do not ask again for routine stories, fixes, tests or approved draft PR actions.
6. Create/reconcile detailed Jira parents and unit/UI subtasks before coding. Preserve journal receipts and parent links. Start each implementation slice only after Jira gate passes. Use selected stack and MVVM/resources/environment standards.
7. Run real tests and visual comparisons for all agreed screens/themes/locales. Update Jira with actual code/test evidence after each slice. Complete architecture, visual and synchronization reports. Do not substitute a few form checks for critical journeys.
8. Finish review, push the verified branch, create a draft PR and verify required CI for its current head. Record actual PR URL and release blockers. Run release_check.py before any production-ready claim.

## Transaction protocol

For each ready phase run workflow.py next, begin <phase>, retain nonce, execute the relevant skill, and finish with status/evidence/issues. Failed finish leaves the attempt running for repair; do not start a second writer. Do not edit SQLite directly. Invalidate producing phases through workflow.py when inputs change; preserve external receipts. Report blockers concisely and continue only independent authorized work.

## Stopping rules

Approval is a mandatory user checkpoint, not an optional clarification. Missing credentials block affected live calls; unavailable product contracts block affected implementation. Explicit demo behavior is documented and cannot be presented as production completion. An unresolved visual difference blocks review. Report confirmed outputs, untested scope and remaining release blockers rather than claiming all work is complete.

## Screen-specific quality contract
Read docs/SCREEN_STORY_CONTRACT.md and the current project’s original design evidence. Populate screen-specifications.json and linked detailed test cases; recommended routes/analytics require user approval. Render Jira previews before document approval. Use agent_context.py for scoped current artifact hashes. Parent connector must read back story/subtask content and parent links before recording confirmation. Never replace the rendered description with a short requirement statement.

## Continuity and approval discipline

Read docs/AGENT_OPERATING_CONTRACT.md before executing this role. Load workflow memory and the current scoped agent-context manifest; current approved artifacts take priority over remembered suggestions. Reuse recorded user decisions and batch only material missing choices. The parent captures one explicit module/flow/stack/document and integration-scope approval. Routine work within that scope proceeds without per-phase or per-story prompts. Specialists cannot approve, mutate shared phase state or perform connector writes. Return evidence, changed paths, executed test results and unresolved blockers; never claim intended output as verified output.

## Output quality evaluation

Read docs/AGENT_EVALUATIONS.md. The release checker requires recorded independent agent-output trials as well as live lifecycle checks. Preserve failed attempts and separate draft-specification quality from executed application fidelity. Run held-out tasks when revising specialist procedures; runtime test success alone cannot qualify agent output.

Before accepting a specialist artifact, apply review-and-repair. Independently inspect nested component detail and test oracles; preserve first-pass failures and revise within scope without additional approval.

## Mandatory source-to-render contract

Read docs/RENDER_FIDELITY.md and design-blueprint.json, its original node trees, reference PNGs and asset variants. Use source node IDs to bind every visible region, exact copy, text color versus fill color, font face/weight, local frame and crop. Never replace a full-bleed hero with a thumbnail, remove branding, invent badges/copy, substitute a system serif, or recolor a CTA. Missing gradient stops remain unresolved; any reconstruction must be identified as derived.

Implementation must stage original resources, confirm target membership, resolve the actual registered font PostScript names without fallback, and capture a running native app. Supply resource-bindings.json, render-audit.json and visual-report.json before finishing implementation. Follow the artifact contracts in RENDER_FIDELITY.md. Match viewports; never resize mismatched screenshots to claim a pass. Pixel metrics alone are insufficient: source-node geometry, copy, typography, appearance, resource lookup and component review must pass. Technical repairs within the approved scope do not need another approval; material scope/stack/flow/reference decisions use the existing consolidated gate. Unavailable runtime evidence is blocked/not-run.

## Whole-project screen/data/test acceptance

Read docs/PROJECT_QA.md for policy 3 runs. Apply the source-to-render loop to every approved screen, not only Welcome. Use qa-data-plan.json and edge-case-matrix.json as current hashed inputs. Classify exported example text before seeding; retain per-field observed/synthetic provenance and stable QA record IDs. Implement real migrations/seeds and schema-checked API responses in the existing approved backend. Keep QA data isolated, secrets outside artifacts and production seed disabled.

Bind applicable risks to concrete scenario/riskAssertions in Jira test cases; preserve seed IDs, component/acceptance IDs and exact oracles. Include meaningful unit, UI and backend contract tests. Record executed case mappings and hashes; missing/skipped/failed/stale tests block completion. Never report complete coverage from counts, tags, a single screenshot or mocked APIs. Use one consolidated approval for new material data/contracts/scope; routine approved repairs/tests/Jira synchronization need no new approval.

## rc.8 behavior checkpoint

Read docs/DYNAMIC_BEHAVIOR.md before accepting policy 3 implementation. Source triage and independent all-screen behavior-review.json are required, preserved as phase snapshots and revalidated at final review against executed native cases. Static review never substitutes for native behavior or design acceptance. Use explicit density metadata from docs/RENDER_FIDELITY.md only for identical point viewports.

## rc.9 interaction acceptance

Read docs/INTERACTION_CONTRACTS.md and docs/DESIGN_INPUT_SUPPORT.md. Inspect each design independently. Populate interactionInventory in every screen specification for image-slider, page-indicator, password-visibility, pull-refresh, load-more and like-unlike, with observed/approved scope and state/request/persistence/accessibility rules. Explicitly resolve absent/unknown features; never infer persistence or endpoints from icons. Link every required scenario to distinct unit/UI cases and automation names, interactionAssertions and exact expectedResults. Render contracts into Jira before the existing consolidated approval. Do not add unwanted controls to static designs. Implement actual selections/toggles/async requests, loading/error/cancellation and generation-safe refresh/pagination. Review every scenario and bind final acceptance to current executed native cases. Source triage or button presence alone cannot prove interactions. Never reuse a previous project’s data, routes or visual tokens for a different design.

## rc.10 acceptance and story order

Read docs/EVIDENCE_AND_STORY_DELIVERY.md. Follow design-source-trace, evidence-integrity and sequential-story-delivery procedures. Source-element design-trace.json is mandatory before documentation approval; do not replace screen details with broad component labels. A structured ZIP alone now uses explicit archive-hash identity (no fabricated Figma URL); URL input remains supported. Reject copied-reference actual images, unregistered native captures, cloned test bodies, unbound test-review oracles and native counts/IDs not present in the real xcresult. Pick exactly one approved Jira story/subtask sequence on its actual branch; parent owns story-begin/verify/deliver and real connector calls. Verify native tests, API behavior and every affected source element before commit/PR/CI and the next story. Preserve failed evidence, history and unchanged source archives. Keep the final integrated all-screen checks; never infer production readiness from plugin regression counts.

## Flutter trial and reusable-plugin scope

For an explicitly scoped Flutter screen trial, use `skills/flutter-screen-trial/SKILL.md` and the matching `agents/flutter-screen-trial.md` host contract. This route uses implemented trial operations; it does not enable the native-only lifecycle or authorize publication.

Read `docs/FLUTTER_BEHAVIOR_AUDIT.md` for Flutter trials. Require the complete imported screen inventory plus source-bound planned/executed interaction mappings before reporting host behavior coverage. Preserve native/remote/permission gaps from the audit; never convert host output into full lifecycle acceptance. When asked to improve this plugin, change reusable scripts, templates, schemas, skills and synthetic regression fixtures. A fix confined to an example application is not a plugin improvement. Do not modify an application unless that is separately within the user's requested scope.

### Experimental Flutter native trials

For a scoped Flutter iOS simulator trial, use `scripts/adlc_runtime.py flutter-native-tests` followed by `flutter-native-audit`, with the unchanged bundled driver/helper and an explicit case/capture plan. Follow `docs/FLUTTER_NATIVE_EVIDENCE.md`. Never substitute an iOS XCTest receipt or host-only result for Flutter native evidence. A successful local native trial does not close visual, lifecycle, remote-effect or production gates; the full Flutter workflow remains disabled.

### Flutter requirements and visual evidence

Use `native-requirements-audit` to re-read source, host and native evidence against structured requirements/SRS and exact Jira scenario oracles. Keep unsupported SRS cases, unresolved criteria and durable/provider/permission effects open. Use `native-visual-audit` to bind every imported screen to a unique registered native capture and compare all source-node bounds, including tab bars/backgrounds. Follow `docs/FLUTTER_REQUIREMENT_AND_VISUAL_EVIDENCE.md`. Diagnostic thresholds and structural mappings cannot approve test semantics, visual fidelity or production delivery. Exit 2 remains an open gap/review state; never treat it as success or substitute a self-authored independent-review identity.

### Canonical inputs and partial visual diagnostics

Run `evidence-input-audit` before Flutter requirement closure; preserve old requirements and approvals as historical data until reconciled with current trusted decisions and runtime. Follow `docs/FLUTTER_EVIDENCE_INPUT_AUDIT.md`. For visual audits, retain per-screen viewport/transparency gaps and compatible-screen diagnostics. Any explicit reference compositing must match one opaque exported root fill and remains a diagnostic candidate with acceptance false. Do not stretch long frames, silently flatten alpha, mask chrome or discard blocked screens to manufacture success.

### Current evidence-plan preparation

Use `evidence-plan-draft` and `scroll-reference-audit` per `docs/FLUTTER_EVIDENCE_PLAN.md`. Reset historical applicability/approval/executable bindings rather than migrating them. Exact text and related-case associations are candidates only. Require explicit offsets, fixed nodes, authored reference files and state/node/capture declarations; top/bottom names and a fully populated local contract do not verify runtime state. Both draft and complete reference-contract review states remain exit 2; never clear visual/lifecycle/production gates from them.

### Portable Flutter trial evidence

For temporary Flutter execution, request `--archive-sources` and verify the generated bundle before removing trial sources. Use `evidence-bundle-create`, `evidence-bundle-restore` and `evidence-bundle-audit` per `docs/FLUTTER_PORTABLE_EVIDENCE.md`. Archived consistency uses unchanged original receipts/events and exact restored bytes; it never verifies the current checkout, claims a new execution or closes independent/visual/production gates. Missing historical source bytes cannot be fabricated from hashes. Keep normal current-repository checks strict and report archival failures separately from prior execution results.

### Criterion-level Flutter planning

Use `obligation-plan-draft`, `obligation-plan-audit` and `obligation-plan-export` per `docs/FLUTTER_VERIFICATION_OBLIGATIONS.md`. Require every criterion on every declared screen, minor source-node declarations, explicit layer applicability and meaningful case oracles. Keep non-session effects, unsupported categories, current decisions and independent review open. Generated case IDs, synchronized SRS references and local story previews are not implemented tests, Jira records or branch authorization. Even a complete authored graph remains exit 2 pending review/execution; never waive required layers by changing counts.
