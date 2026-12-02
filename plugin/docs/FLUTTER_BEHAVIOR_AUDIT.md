# Flutter behavior audit — reusable, experimental

The engine already validates six interaction families in `interaction_contract.py`: image slider, page indicator, password visibility, pull refresh, load more and like/unlike. `flutter_behavior_audit.py` now connects that planning contract to immutable imported source nodes and re-read Flutter host output. No reference application's routes, data, backend or screen names are required.

## Operations

Run from the extracted plugin root using its configured Python environment. Keep the application, imported evidence and audit outputs separate.

```sh
python scripts/adlc_runtime.py screen-inventory \
  --import-root <IMPORT> --repository <FLUTTER_APP> \
  --bindings <SCREEN_BINDINGS> --out <SCREEN_REPORT>

python scripts/adlc_runtime.py behavior-draft \
  --import-root <IMPORT> --specs <SCREEN_SPECIFICATIONS> --out <NEW_PACKET>

python scripts/adlc_runtime.py behavior-audit \
  --import-root <IMPORT> --repository <FLUTTER_APP> \
  --packet <REVIEWED_PACKET> --receipt <HOST_TEST_RECEIPT> --out <AUDIT_REPORT>
```

Draft refuses to overwrite an existing file. It preserves the caller's component specifications, binds observed source/reference identity, and leaves applicability, behavior, effect scope, component source nodes and executable mappings unresolved. It never invents approval or case execution. The supplied specification keys must match every imported screen, including screens with no applicable controls.

The packet has `schemaVersion: "1.0"`, `screenSpecifications`, `stories`, `sourceBindings` and `testBindings`. Specifications and stories use the existing screen `interactionInventory` and Jira test-subtask structures. Each source binding supplies `figmaNodeId`, `sourceSha256`, `referenceSha256` and `componentNodes` keyed by every specification component. Each component maps to explicit source node IDs. Each test binding supplies `kind` (`unit`/`ui`), `caseId` and the exact reporter `testId` (`test/file_test.dart::full test name`). These are planned case identities, not proof Jira records exist.

For every applicable feature, declare `effectScope` as `session-local`, `durable-local`, `remote` or `native-permission`. Bind distinct executable tests to every unit/UI scenario. One passing test cannot satisfy multiple planned case IDs. Missing scenario/error/retry/boundary cases cannot be waived by lowering an expected count. Explicit exported interaction roles cannot be omitted by changing the normalized specification. Names alone cannot prove absent functionality; ambiguous or unexported behavior remains a requirements gap requiring review.

The audit rechecks all import hashes, all screen/component source bindings, the current app/test/config snapshot, receipt scope/target, successful command exit, contained log files and their hashes. It re-parses machine events instead of trusting a claimed test total. Skips, missing cases, stale source or altered logs fail. A host receipt cannot claim iOS device acceptance.

## Meaning of results

Exit 0 / `host-coverage-verified` means local structural/source/test-result consistency for the declared interaction cases. It does **not** prove correct authored oracles, genuine CI provenance, independent review, pixel fidelity, backend mutations or native behavior. Local files can be authored; trusted provider/CI attestation is a separate gate. An all-static plan does not establish that unexported controls are absent.

Exit 2 / `needs-native-or-integration-evidence` is written when durable-local, remote or native-permission effects remain beyond host evidence. The current command deliberately cannot clear those gaps by accepting a self-declared success flag. Exit 1 indicates invalid/stale/incomplete input or failed evidence.

Always combine this with screen inventory, independent scenario/code review, real native/integration evidence and visual checks. Screen inventory now rejects an observed tab bar hidden as ordinary content or system chrome; it still cannot prove that the rendered tab bar is fixed, selectable or safe. Those require runtime actions/captures.

Every report retains `nativeVerified=false`, `visualAcceptance=false`, `lifecycleAcceptance=false` and `productionReady=false`. This command does not enable the disabled full Flutter story workflow. Existing native-iOS workflow behavior is unchanged. The CLI is host-neutral; Codex, Claude, Antigravity or another assistant can invoke it through its available execution tool, but no host certification is implied.

For explicit SRS/requirement/native-case mapping and registered native visual diagnostics, see [requirement and visual evidence](FLUTTER_REQUIREMENT_AND_VISUAL_EVIDENCE.md). The original host-only audit retains its scope and cannot certify native/provider/visual acceptance.
