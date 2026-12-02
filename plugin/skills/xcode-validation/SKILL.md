---
name: xcode-validation
description: Execute the xcode phase of the iOS ADLC quality workflow with approved project decisions, current evidence and transactional gates.
---
# xcode-validation

Read `<plugin-root>/docs/QUALITY_WORKFLOW.md` for the artifact contract and `<plugin-root>/docs/HOST_WORKFLOW.md` for journaling. Resolve plugin paths from this installed skill; use the project interpreter outside the plugin folder.

## Procedure

Run xcode_runner.py against the target repository, scheme and supported simulator. Verify source manifest digest, executed unit/UI test IDs, exit codes, logs and xcresult. Re-run affected tests after fixes. Separate simulator tests, physical-device validation and production API validation. Never infer passed tests from source files or stale reports. Capture screenshot artifacts for the visual acceptance procedure and update live Jira test results with real evidence.

Inspect workflow.py status/next before starting. The parent begins the phase, owns its nonce and performs live connector calls. Return only task-local artifact paths, hashes, requirement coverage, verified findings and gaps. Never approve documents, modify run SQLite directly, bypass a dependency, disable quality policy or claim evidence that was not observed.

If a phase is blocked, preserve its artifacts and let the parent continue independent discovery/documentation work. Stop writes and coding at the explicit documentation approval boundary. Apply supported invalidation after changes; preserve confirmed external receipts.

## Completion

Return status, outputs, evidence and issues. The parent validates artifacts and finishes `xcode` through workflow.py. Passing schema checks alone does not prove quality, live integration or release readiness.

## Continuity and approval discipline

Read docs/AGENT_OPERATING_CONTRACT.md before executing this role. Load workflow memory and the current scoped agent-context manifest; current approved artifacts take priority over remembered suggestions. Reuse recorded user decisions and batch only material missing choices. The parent captures one explicit module/flow/stack/document and integration-scope approval. Routine work within that scope proceeds without per-phase or per-story prompts. Specialists cannot approve, mutate shared phase state or perform connector writes. Return evidence, changed paths, executed test results and unresolved blockers; never claim intended output as verified output.

## Mandatory source-to-render contract

Read docs/RENDER_FIDELITY.md and design-blueprint.json, its original node trees, reference PNGs and asset variants. Use source node IDs to bind every visible region, exact copy, text color versus fill color, font face/weight, local frame and crop. Never replace a full-bleed hero with a thumbnail, remove branding, invent badges/copy, substitute a system serif, or recolor a CTA. Missing gradient stops remain unresolved; any reconstruction must be identified as derived.

Implementation must stage original resources, confirm target membership, resolve the actual registered font PostScript names without fallback, and capture a running native app. Supply resource-bindings.json, render-audit.json and visual-report.json before finishing implementation. Follow the artifact contracts in RENDER_FIDELITY.md. Match viewports; never resize mismatched screenshots to claim a pass. Pixel metrics alone are insufficient: source-node geometry, copy, typography, appearance, resource lookup and component review must pass. Technical repairs within the approved scope do not need another approval; material scope/stack/flow/reference decisions use the existing consolidated gate. Unavailable runtime evidence is blocked/not-run.

## Reject placeholder acceptance

Read docs/TEST_ACCEPTANCE.md. Never emit XCTAssertTrue(true), self/literal comparisons or tests that do not exercise the named subject. Read actual production types and UI identifiers, arrange controlled inputs/faults, perform the real action and assert its observable result. Test IDs/counts, comments and xcresult green results cannot replace meaningful test bodies. Run test_source_quality.py on actual Swift files and obtain independent hash-bound unit/UI quality reviews. Review scenario-to-SUT linkage, failure setup, exact oracle and negative control. Keep functional testing distinct from all-screen native visual comparison. Placeholder or unsupported evidence blocks completion; do not bypass the gate or fabricate receipts. Routine repair stays within existing approval.

## rc.10 acceptance and story order

Read docs/EVIDENCE_AND_STORY_DELIVERY.md. Follow design-source-trace, evidence-integrity and sequential-story-delivery procedures. Source-element design-trace.json is mandatory before documentation approval; do not replace screen details with broad component labels. A structured ZIP alone now uses explicit archive-hash identity (no fabricated Figma URL); URL input remains supported. Reject copied-reference actual images, unregistered native captures, cloned test bodies, unbound test-review oracles and native counts/IDs not present in the real xcresult. Pick exactly one approved Jira story/subtask sequence on its actual branch; parent owns story-begin/verify/deliver and real connector calls. Verify native tests, API behavior and every affected source element before commit/PR/CI and the next story. Preserve failed evidence, history and unchanged source archives. Keep the final integrated all-screen checks; never infer production readiness from plugin regression counts.

### Experimental Flutter native trials

For a scoped Flutter iOS simulator trial, use `scripts/adlc_runtime.py flutter-native-tests` followed by `flutter-native-audit`, with the unchanged bundled driver/helper and an explicit case/capture plan. Follow `docs/FLUTTER_NATIVE_EVIDENCE.md`. Never substitute an iOS XCTest receipt or host-only result for Flutter native evidence. A successful local native trial does not close visual, lifecycle, remote-effect or production gates; the full Flutter workflow remains disabled.

### Portable Flutter trial evidence

For temporary Flutter execution, request `--archive-sources` and verify the generated bundle before removing trial sources. Use `evidence-bundle-create`, `evidence-bundle-restore` and `evidence-bundle-audit` per `docs/FLUTTER_PORTABLE_EVIDENCE.md`. Archived consistency uses unchanged original receipts/events and exact restored bytes; it never verifies the current checkout, claims a new execution or closes independent/visual/production gates. Missing historical source bytes cannot be fabricated from hashes. Keep normal current-repository checks strict and report archival failures separately from prior execution results.
