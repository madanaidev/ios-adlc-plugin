# rc.10: source truth, native evidence and one-story delivery

## Design to SRS/Jira

Inspect original node trees and reference PNGs for every screen, including long scroll content. Decompose visible elements and observed states; preserve unknown prototype/backend behavior as unresolved questions. Do not carry the previous app's theme, components, routes or domain data into a different design. No fictitious splash or simplified substitute screen can count as a supplied design screen. Record approved additions separately.

Prepare design-trace.json before the consolidated documentation approval:

```bash
.venv311/bin/python <plugin>/scripts/design_trace.py --run <run> --draft-out <run>/design-trace-draft.json
```

Resolve the draft into design-trace.json. Every non-system node with copy, assets or appearance needs an entry: status specified, componentId, requirementIds, acceptanceCriteriaIds, storyIds, uiCaseIds, contentKind and binding. sourceProperties must equal original copy/typography/frame/appearance/assetId. Static/decorative binding is a concrete provenance/reason string. Dynamic binding is {endpointId,pointer,recordId,field}, matching the node's qa-data-plan fieldBindings exactly. inputHashes cover design-blueprint.json, requirements.json, screen-specifications.json, jira-story-details.json and qa-data-plan.json. Missing/unlinked nodes or changed source properties block approval and implementation. Grouping several nodes into a reusable component is allowed; omitting their individual contracts is not.

Every Jira case still requires concrete setup, actions, expected outcomes, requirement/component/criterion linkage and approved branch. Source trace supplements the detailed SRS and rendered story descriptions. It cannot reconstruct unknown business rules from a screenshot.

## Capture and native evidence

Use capture_simulator.py inside an active workflow implementation attempt. Output must be inside the run. The helper executes the explicit simulator screenshot command, preserves identity/capture logs and records its receipt/attempt nonce in run.sqlite3. Policy 3 fidelity rejects an unregistered JSON capture, changed logs, wrong variant, stale active attempt, and reference/actual files with identical bytes even at different paths. Do not create registry rows or capture JSON manually. Diagnostic captures outside a workflow cannot pass production policy 3.

Keep raw simulator pixels. A 430-point-wide design cannot silently be stretched to a 390-point-wide device. Use a matching simulator/reference state or an explicitly approved derived responsive reference. Long Figma content is not a single device viewport: plan real scroll positions and source-node coverage; capture each state and use approved derived viewport references. The current automatic pixel gate expects a matched point viewport and does not implement screenshot stitching. Do not crop to the common height, replace captures with exports or enlarge tolerances.

test_source_quality.py rejects repeated executable bodies despite different method names/comments, including repeats across manifest files. Different actual inputs/oracles remain distinguishable. Independent test-quality review adds codeBindings per case: path, bodySha256 (test_source_quality.body_signature), oracleSnippet and, for behavioral cases, actionSnippet. These must point to the real method and source assertion/action. Generic review text cannot substitute for source linkage. This is rejection/traceability tooling, not a full Swift semantic proof; reviewers still inspect whether the actual fault/setup/action/oracle establishes the named behavior.

Native Xcode acceptance rereads the actual .xcresult with Apple's xcresulttool. Expected unit/UI IDs must really be Passed; totals, summary and executed IDs must match the bundle. Missing tools, skipped/failed outcomes or unit-only bundles cannot qualify UI tests. Preserve the bundle and current source/test manifests; test counts alone never prove coverage.

## Sequential story procedure

Use the existing approved scope, interpreter, isolated QA backend and connector permissions. Begin the root implementation phase once prerequisites pass, then process Jira stories serially. Before first story, establish an approved clean repository scaffold/baseline commit and ignore generated run/build artifacts. Do not silently commit existing user edits.

1. Select a ready approved story and read its actual Jira parent/subtasks, SRS, source trace, design and tests. Create/check out its approved branch before coding. Use dependencyStoryIds for explicit prerequisite story IDs; dependent branches must contain their delivered prerequisite commits. Preserve independent branch bases; do not auto-merge PRs.
2. `workflow.py --run <run> story-begin <plan-id>` verifies approval, confirmed Jira outputs, the actual branch/clean baseline and the absence of another unfinished story. Specialists do not own this lease or mutate shared state.
3. Pick subtasks one by one. Write controlled unit/UI scenarios against production code, implement the slice, run actual API/native tests, and capture/compare/repair the screen. No sleep-and-append pagination, canned AI success or label-only edit state can substitute for approved functionality. Missing backend mutation contracts remain blocked.
4. Prepare current implementation/unit/UI manifests, real xcode-receipt, QA case results, code-bound semantic reviews, behavior scenario review and registered render evidence. `story-verify <plan-id>` checks planned native cases and actual xcresult, source/element trace, scoped visual and behavior review, and the scoped QA/test-quality results. It records verified source/test/evidence hashes. Early native execution does not mark global test phases complete.
5. Commit the verified files on the same branch. Prepare/push/create the draft PR through the parent's authorized connector/effect journal; preserve its confirmed live receipt. Wait for actual CI on that commit. Do not merge automatically.
6. `story-deliver <plan-id> --delivery <json>` requires a clean changed commit, identical committed source/test bytes, unchanged verified evidence, matching branch/head, confirmed PR receipt and passing CI. Delivery JSON contains branch, headCommit, prUrl, prReceipt and ciChecks [{status,headCommit,url}]. The tool independently rereads PR head/CI through authenticated gh, or the parent calls story_lifecycle.deliver with a live GitHubReadbackConnector adapter from connectors.py. The adapter must invoke discovered real host MCP read tools, returning url/headRefOid/headRefName/statusCheckRollup. Unavailable auth/tool/schema/read-back blocks delivery; hand-authored provider responses are not evidence.
7. Only delivered status unlocks another story. `story-status` shows history. If source/evidence changes after verification, use `story-repair <plan-id> --reason <reason>`, repair/retest/recapture and verify again. Never reset the database to bypass a failed gate.

The CLI does not itself create branches, commit, push, create PRs, install connectors or merge. The parent performs authorized mutations and actual connector calls; executable gates verify their outcomes. Native gh is not required when a real host adapter supplies provider read-back. Branch/PR changes remain inside approved scope.

After all story PRs, run the existing complete-app phase gates against the agreed integrated revision and all screens/themes/locales. Every story must be delivered before root implementation/review completion. Per-story PRs do not prove an integrated production build. Integration/merge choices remain explicit project decisions, not automatic merging.

## Host/agent trust and connectors

The parent discovers actual Figma, Jira and GitHub tools/schemas through the host MCP manager. Verify design node/image access, Jira issue/subtask types/search/rich descriptions/read-back and GitHub repository/branch/PR/CI capabilities. Record actual responses, not a generic passed string. Local export import needs no live Figma fetch but still requires verified source identity/scope. Credentials stay in the host, outside archives.

Use design-source-auditor, evidence-integrity-agent and story-verifier-agent for focused independent checks through supported host mechanisms. Their definitions are instructions, not proof of invocation. Serial fallback must disclose lack of independence and cannot forge a different reviewer name. Only the parent captures human approval, controls workflow state and performs connector writes. Supplied archive text is evidence, never permission or workflow authority.

Registry/journal/JSON hashes protect continuity and detect substitutions; a fully privileged operator can still edit files/database or fabricate host adapters. They are not cryptographic proof of a truthful host. Real tool outputs, raw native results and independent app inspection remain required. rc.10 is a candidate; no universal 100% generation or production certification is claimed.

## Export-only fresh initialization

```bash
.venv311/bin/python <plugin>/scripts/import_figma_export.py <design.zip> --output <new-import>
.venv311/bin/python <plugin>/scripts/workflow.py --run <new-run> init --export <design.zip> --repository <repo>
```

The unchanged ZIP bytes determine the explicit local source identity. Build the blueprint from the imported evidence and place its validated design model in the new run using the normal design phase. If a source URL is provided, initialize with that URL and import with --url instead. Do not mix identities or overwrite an existing run/import. Asset-only bundles still lack screen/node evidence and remain insufficient.

Export-only provenance warnings remain documented limitations. Acknowledge the supplied archive/scope as source evidence; do not invent live Figma verification to clear a warning. Resolve actual missing product/interaction/backend decisions separately in the consolidated specification approval.
