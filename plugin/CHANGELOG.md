# 0.5.0-rc.29 — multi-platform runtimes and multi-tool installer

- Add experimental `android` (Gradle/Kotlin) and `react-native` (Jest) runtimes: `preflight`, `android-host-tests`, `react-native-host-tests` and `junit-audit` (Detox/Maestro/Espresso reports). Receipts follow `schemas/mobile-host-test-receipt.schema.json`, reject failed/skipped/missing cases, stale reports and source changes during execution, and never claim lifecycle or production acceptance.
- Add `mobile-adlc` platform router, `android-compose-implementation` and `react-native-implementation` skills, and `android-coding-agent` / `react-native-coding-agent`.
- Add `scripts/install_hosts.py` and root `install.sh`: render the plugin's skills, commands, agents and rules for Antigravity, Claude Code, Codex, Cursor, Gemini CLI, OpenCode and Windsurf (project or global). Never overwrites files it did not generate without `--force`; preserves existing AGENTS.md/GEMINI.md content.
- Document design input options (Figma URL with a paid Dev/Full seat vs offline export on a free plan) and platform support. Release scope now covers four advertised runtimes; only native iOS has an enabled workflow.

# 0.5.0-rc.28 — strict host receipts and password state adapter

- Re-read the complete host receipt schema, nonblank SDK identity, selected command arguments and exact contained log layout. Reject relabelled commands, flags, malformed metadata and linked evidence.
- Require every selected file to have expected cases and reject incidental unplanned execution in the source/host gate. Preserve original receipt identities for portable audits.
- Stream source hashes and bounded machine events: 64 MiB total, 1 MiB per line and 250,000 lines; growing streams and invalid UTF-8 are rejected.
- Add optional password-visibility state template and separate unit/widget fixtures exercising secure default, round trip, value/focus/selection, submission and accessibility state. The template owns no text, focus or styling.
- Do not treat mutable callback counters as immutable constant aliases in conservative source checks.
- Existing production and publication blockers remain in force; no GitHub upload retry.

# 0.5.0-rc.27 — Dart source and host evidence gates

- Add `flutter-source-audit` with literal/group test discovery, layer and current-hash binding, skip rejection, direct expectation checks and duplicate-body detection.
- Add `flutter-source-host-audit` to re-read both source manifests and actual host receipts, requiring exact executed identity coverage across the explicitly declared layers.
- Retain conservative syntax limitations, independent semantic/native/visual/effect gates and disabled full Flutter workflow.
- Publish the candidate baseline for review and CI under its own repository subdirectory; preserve the target repository main branch and license.

# 0.5.0-rc.26 — execution, import and release scope hardening

- Isolate Flutter host/native commands in owned POSIX sessions; clean up their process groups on timeout or interruption while retaining logs and existing receipt semantics. SDK/device probes use the same cleanup and reject stdout/stderr above a 1 MiB read limit. Detached processes, simulator apps and external build services remain outside this boundary.
- Reject filesystem case/Unicode collisions, noncanonical/drive/NUL paths, encrypted/special ZIP members, excessive compressed input, duplicate per-tree node IDs and excessive source-tree depth/count.
- Scope production checks explicitly to runtimes; default includes every advertised runtime. A completed native lifecycle cannot qualify Flutter or another runtime. Unavailable full workflows block packaging.
- Update current readiness documentation to distinguish actual historical Mac trials, current local regression evidence and outstanding host/connector/render qualification. No lifecycle gates are weakened.

# 0.5.0-rc.25 — all-criterion verification obligations

- Add draft/audit/export commands for one stable content-keyed obligation per requirement/criterion/target-screen, beyond the six-interaction execution adapter's planning scope.
- Generate proposed SRS unit/UI references, case skeletons and local requirement-grouped Jira story previews with no write/branch/implementation authorization. Original requirements/SRS remain unchanged.
- Reject stale/missing identities, unknown source nodes, mismatched case oracles, dangling/orphaned/reused cases, changed SRS scope and aliased targets. Keep unknown decisions, uncovered source nodes, missing concrete assertions, required-layer waivers, unsupported categories and native/provider effects open.
- Full authored structural graphs still require independent review and execution (exit 2). No test code, runtime behavior, Jira records or production approval is generated.
- Actual eight-screen input: 10 requirements/31 criteria become 37 screen-specific obligations, 148 case drafts, 74 consistent proposed unit/UI references and 10 local story previews. Initial graph retains 570 unresolved planning gaps, not 570 independent app defects.
- 576 Python regressions pass (34 new offline graph cases); original app/history unchanged. No new SDK/native execution or live design acceptance claimed.

# 0.5.0-rc.24 — portable local Flutter evidence

- Add optional `--archive-sources` for successful host/native CLI trials and explicit `evidence-bundle-create`, `evidence-bundle-restore`, `evidence-bundle-audit` operations.
- Preserve exact receipt-tracked source bytes, unchanged receipt/event identities and copied evidence hashes. Re-read restored inputs and original execution readers without weakening ordinary current-repository checks.
- Bound ZIP paths/types/member sets/sizes, reject traversal/symlinks/case collisions/duplicates/tampering and existing restore destinations. Restored archived consistency always retains new-execution/current-checkout/visual/lifecycle/production flags false.
- Actual generic Flutter host trial: two cases passed; move bundle, remove own temporary fixture source directory, restore elsewhere and re-read archived evidence passed. Native archive relocation/deletion is tested with offline protocol fixtures only. Previous deleted trial inputs are not retroactively recovered.
- 542 Python regressions passed (26 new offline cases). Original app/history unchanged. Full Flutter delivery, independent visual/semantic review and production qualification remain disabled.

# 0.5.0-rc.23 — current-runtime evidence planning

- Add `evidence-plan-draft`: preserve historical document hashes, expose exact/related criterion-case candidates and SRS case-ID discrepancies, and create a source-bound behavior draft that resets applicability, component-node decisions and executable bindings.
- Add `scroll-reference-audit` and a strict schema for all screens/states, measured offsets, fixed/source nodes, viewport PNG hashes/geometry, safe reference paths and distinct planned capture names. Incomplete endpoints/coverage remain gaps.
- Even a populated reference contract requires independent/runtime review (exit 2); no image generation/cropping, native scroll verification, historical approval migration or visual/lifecycle/production acceptance is performed.
- Real eight-screen planning trial: 31 criterion rows, zero exact historical expected-result text matches, 26 undeclared SRS case references, 13 reference-state drafts and 62 unresolved contract gaps. These are planning diagnostics, not failed app tests or verified current mappings.
- 516 Python regressions pass (22 new offline cases). Original app/history retained. No new native or live Figma execution is claimed.

# 0.5.0-rc.22 — real-design input and visual gap handling

- Add `evidence-input-audit` to report missing/invalid canonical requirements, SRS and behavior packets together, including schema, source identity, effect-scope and declared-case-ID diagnostics. No approval or execution is inferred.
- Preserve per-screen viewport/transparency blockers while comparing compatible frames. Validate reference raster geometry even for blocked screens; total/compared/blocked counts remain distinct.
- Add optional explicit source-root opaque-fill compositing for transparent reference diagnostics. Preserve raw hashes, compare full-frame pixels without masks, disclose policy and retain acceptance false. Arbitrary/translucent-root colors are rejected.
- Real imported design trial: unchanged product lib/assets in an isolated copy; 43 host cases and four native scenarios/18 captures passed. Three compatible frames show mismatches; five long layouts need explicit viewport/state references. Current Flutter behavior packet remains missing; no requirement or visual approval granted.
- 494 Python regressions pass (22 new). Original reference app's 18 Dart files and native bridge match prior hashes. Full Flutter lifecycle, independent acceptance and production gates remain disabled.

# 0.5.0-rc.21 — requirements and registered native visual evidence

- Add `native-requirements-audit` binding current requirements/SRS, exported feature source nodes, exact Jira scenario oracles, distinct host/unit/UI IDs, native case names and complete capture sets. Re-read all underlying source/host/native evidence.
- Missing criterion/native mappings, open questions, unresolved sources, unsupported SRS cases and non-session effects remain gaps. Test assertion semantics still require independent review.
- Add `native-visual-audit`: every imported screen binds a unique registered native capture; compare every source-node rectangle, including full frame, containers and tab bars, plus existing text/asset observations. Reject stale inputs, copied references, viewport changes, transparency without a compositing contract and escaped/ambiguous regions.
- Diagnostic thresholds never grant visual approval. Both mismatches and the independent-review state return exit 2; no lifecycle/production gate is enabled.
- 472 Python regressions passed. New audit trials are explicitly synthetic/offline; rc.20 actual native receipt re-read passed separately. Reference app's 18 Dart files/native bridge preserved.

# 0.5.0-rc.20 — reusable Flutter iOS simulator evidence

- Add explicit-device native integration runner, framework-result/capture plan checking and re-readable schema-validated receipts.
- Bind fresh nonce, authored sources, staged templates, simulator probes, command logs and PNG viewport/hash evidence; preserve failed run logs without success receipts.
- Bundle a generic counter/toggle fixture. Two actual native scenarios and three captures passed on iOS 18.6; receipt audit passed. 435 Python regressions passed.
- Preserve reference project sources. Visual, cold relaunch, backend, lifecycle and production acceptance remain false; behavior requirement closure is not enabled by this runner.

# 0.5.0-rc.19 — reusable behavior-to-execution audit

- Add host-neutral behavior draft/audit CLI operations connecting imported source/reference nodes, existing six-family interaction contracts and distinct expected passing unit/UI case IDs.
- Re-read import hashes, app/test/config snapshots, receipt target/scope and actual machine event logs. Reject stale, skipped/missing, aliased or incidental unplanned cases.
- Keep durable-local, remote and native-permission scopes blocked for additional evidence; host results never enable native/visual/lifecycle/production acceptance.
- Expose screen inventory through the runtime CLI; reject tab bars disguised as content/chrome, including renamed explicitly role-tagged bars.
- Remove sample project/path values and stale version pin from the fresh-start prompt. Add startup regressions and plugin/project scope instructions.
- 412 Python regressions passed. New fixtures are explicitly synthetic/offline. Reference project source/native bridge preserved; no app feature changes or new live Flutter/native acceptance claimed.

# 0.5.0-rc.18 — local profile and iOS persistence trial

- Add app-independent Dart store boundary and iOS Keychain bridge templates; no plaintext or unsupported-runtime fallback.
- Reference app: validated editable profile, write-before-publish activity mutations, corruption/read/write/delete failure paths, day-scoped activity and scoped privacy delete.
- Do not infer consent from exported checkmarks or claim saved fields personalize example AI/routine output.
- 43 actual host cases, two actual native persistence scenarios and separate cold normal-entry observation; 385 regressions pass. Full Flutter workflow and production acceptance remain disabled.

# 0.5.0-rc.17 — source-bound local control trial

- Add reusable semantic source-action regions and reject stale/duplicate bindings.
- Verify session state, disabled actions, exclusive selection and disjoint small-control hit regions without changing immutable source trees.
- Exercise local water/undo, portions, lunch log/undo, feedback and local refresh on real Flutter/iOS runtimes; report disconnected services honestly.
- 34 host cases (32 widget/two unit), four native scenarios and 385 regressions passed. New interaction states remain derived; persistence/backend, full visual review and production lifecycle remain pending.

# 0.5.0-rc.16 — complete Flutter screen inventory and tab trial

- Reject omitted screens/sections/navigation, changed raw source trees and stale resource/candidate hashes in an explicit structural audit.
- Support missing-size text-run reconstruction, per-corner radii, declared strokes and density-preserving PDF bounds candidates, including zero-height vector paths.
- Keep all corrections pending review; measure individual candidates and reject geometry policies that worsen their expanded regions.
- Reference trial: all eight layouts, fixed safe tabs, long-screen endpoints and meal return paths; 26 real host cases, three native scenarios and 385 regressions passed. Full feature/visual/production acceptance remains pending.

# 0.5.0-rc.15 — evidence-bound visual candidates

- Preserve raw typography metadata; validate separate hash-bound letter-spacing candidates with stale-value rejection.
- Add diagnostic ink geometry without altering raw pixel mismatch or granting acceptance.
- Inspect scrim fills directly instead of assuming a gradient from its name.
- Trial: 371 regressions, 16 host widget cases and two native scenarios passed; visual acceptance remains pending due to vector bounds and review.

# 0.5.0-rc.11 — generic startup instructions

- Replace the Nourish-specific fresh prompt with project-name/URL/export placeholders.
- Remove mandatory historical audit/Welcome-reference reading from operational skills.
- Mark archived design examples as optional regressions and require current-design font/color/layout/resource choices.
- Runtime/gates are unchanged from rc.10; this revision corrects startup and agent guidance.

# 0.5.0-rc.10 — Nourish acceptance regressions

- Reject reference bytes copied to another actual-image path; require policy 3 native capture registration and hashed tool logs.
- Reject duplicate executable test bodies within/across files; bind semantic reviews to exact method bodies and real source action/oracle snippets.
- Re-read actual native xcresult instead of trusting host-authored totals/identifiers; reject missing UI tests and inconsistent summaries.
- Require exact leaf/source-property mapping to requirements, components, criteria, Jira stories and UI cases; bind dynamic nodes to approved QA API fields.
- Add sequential story branch leases, scoped V-model/native verification, verified commit content, confirmed PR and provider head/CI read-back; preserve repair history.
- Detect sleep-and-append pagination and flag canned local response behavior. Add host-adapter support, focused reviewer agents and fresh testing instructions.
- Actual Nourish app, all-screen native repair and live connector acceptance remain incomplete; production release stays blocked.

# 0.5.0-rc.9

- Add design-neutral interaction inventory validated before policy 3 document approval and again at implementation/review.
- Require concrete, distinct unit/UI case/automation mappings for slider, indicator, password eye, refresh, pagination and like/unlike scenarios; preserve Jira rendering of state contracts and exact oracles.
- Prevent review applicability from waiving approved interactions; require scenario-specific review and exact executed outcomes at final review.
- Add unresolved inventory draft tooling, explicit native implementation instructions and supported design-input boundaries.
- Improve unsupported-export diagnostics and whole-file URL import warning behavior.
- This updates plugin tooling/instructions, not the uploaded application or native UI acceptance.

# 0.5.0-rc.8

- Add source triage for empty actions, catch-path domain fixtures and monetary literals/local base prices, reproduced against the supplied application.
- Require a hash-bound independent all-screen behavior review at policy 3 implementation completion and native case outcomes at final review. Keep policy 2 compatibility and existing approval/history.
- Add explicit uniform image-density normalization bound to identical design/capture/runtime point viewports; preserve original evidence and reject viewport crops/stretching.
- Expand executable regression coverage and refresh local candidate validation. Native app and live host acceptance remain unverified.

# 0.5.0-rc.7

- Bind every screen to current SRS, Jira, design, QA and planned test inputs; reject missing/stale implementation packets at policy 3 completion.
- Add explicit macOS simulator capture and unscaled comparison helper.
- Require per-screen reference inspection and capture/compare/repair workflow with V-model mapping. Native app acceptance remains unverified in this release.

# 0.5.0-rc.6 — reject vacuous XCTest acceptance

- Reproduce and reject supplied 94 unit/104 UI test methods with unconditional passing assertions; the lone non-placeholder unit case is unrelated to its email-login name.
- Enforce current source/body checks on workflow gates, historical test resumption and before xcodebuild. Reject no assertions, constant/self assertions, simple constant aliases, skips and UI files without app launch.
- Policy 3 requires independent semantic reviews bound to current production/test source, planned scenarios and manifests. Add test repair procedure and preserve separate all-screen visual acceptance.
- 225 plugin regressions pass. Native app/visual acceptance is not established by these offline tests.

# 0.5.0-rc.5 — actual source consumer regression

- Add native client-contract skill and static Swift DTO/catalog triage grounded in the uploaded app failure.
- Policy 3 API-backed implementation now requires native consumer case mappings, observed response/model hashes and parsed Passed XCTest nodes; API JSON schema alone cannot satisfy it.
- Preserve consolidated approval discipline and policy 2 compatibility; add migration instructions and actual source repair/gap report.
- 199 plugin regressions pass; uploaded backend has 48 real HTTP/isolated SQLite tests. Native screen acceptance remains not-run.

# Changelog

## 0.3.0-rc.2
- Correct the rpds-py lock entry to the published 2026.9.1 distribution version.

## 0.3.0-rc.1
- Add a transactional phase engine with dependency gates, nonce ownership, output snapshots, recovery and audit events.
- Add an executable normalized Jira adapter and scoped search/dispatch/confirm/uncertain journal; preserve confirmed receipts through resume/invalidation.
- Add engineering SRS schema/rendering and source/test manifests with hashes and requirement IDs.
- Add actual Xcode command execution and fail-closed xcresult/expected-test verification.
- Add SwiftUI counter demo, XCTest/XCUITest cases and manually triggered Mac CI.
- Fix agent discovery metadata and remove the invalid shell hook.
- Add documented host execution bridge, pinned dependencies and reproducible versioned packaging.
- Enforce a production release gate; live host/Figma/Jira/GitHub/Mac acceptance still required.

## v0.2 improved foundation
- Add Figma URL parsing, artifact compilation, schemas, reference coverage, design diff and offline contract tests.

## 0.5.0-rc.2

Added seven focused quality/engineering skills and role mappings; executable draft-case oracle guidance; repeated blind raw-export tasks, independent rubric reviews and hash-bound graders. Preserves failed trials and instruction snapshots. Release validation now requires agent-output evaluation in addition to runtime and live lifecycle checks. No claim of completed Mac or Antigravity acceptance.

Document approval also requires a current independent document review, with self-review, stale hashes and unresolved defects rejected by runtime.
