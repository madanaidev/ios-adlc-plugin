# Runtime boundary v1 — architecture milestone

This is an incremental implementation, not full Flutter workflow support. `runtime_contract.py` is the single runtime registry. Native iOS delegates build receipt validation to `native_build_gate.py` and test-source validation to the existing Swift auditor. Existing run databases, phase names, approval digests, journals and native receipt schemas remain compatible.

Flutter advertises Android/iOS target intent, experimental preflight and host tests. It deliberately sets `workflowEnabled=false`. Setting `mobileStrategy=flutter` cannot inherit a passing native gate. The existing `xcode` phase is retained for old runs; a future versioned DAG must introduce platform-neutral build/test stages with explicit migration before enabling Flutter stories.

## Implemented operations

| Operation | Native iOS | Flutter |
| --- | --- | --- |
| Runtime discovery | Existing candidate, not certified | Experimental, not certified |
| Profile acceptance | Existing native policy | Full workflow blocked |
| Source-test acceptance | Existing XCTest audit behind adapter | Conservative Dart source and source/host audit operations; full lifecycle integration pending |
| Build acceptance | Existing native gate behind adapter | Not yet integrated |
| Environment preflight | Existing setup report/Xcode workflow | Executable project/SDK/device checks |
| Structured design input inspection | Existing blueprint/trace workflow | Hash-verified readiness report with selected screens/fonts/assets |
| Host test execution | Existing XCTest runner | Experimental `flutter test --no-pub --machine` |
| Device capture/visual acceptance | Existing native implementation, live qualification pending | Not yet integrated |

## Experimental Flutter host-test contract

The runner accepts explicit files under `test/` and expected identifiers formatted `test/file_test.dart::full test name`. Resolve dependencies separately in the app before running; `--no-pub` prevents implicit dependency resolution in the trial runner. SDK version/revision, app/test/platform files, dependency lock, assets, command, raw stdout/stderr and hashes are recorded. Evidence goes outside the app repository, into a fresh attempt directory.

The JSON reporter parser rejects unsupported starts, truncated runs, missing expected cases, ambiguous names, errors (including late errors), failures, skips and zero visible tests. Hidden loading/setup tests cannot inflate the accepted count. Flutter 3.47.8 also emits daemon-style `test.startedProcess` arrays: these specific notifications are permitted but never counted as cases. Other array payloads are rejected. A changed source snapshot prevents a success receipt. Failure command records/logs are preserved.

`flutter-host-test-receipt.schema.json` fixes `target=host`, `scope=experimental-host-tests`, `lifecycleAcceptance=false` and `productionReady=false`. A receipt is local execution evidence, not a trusted signature or semantic test-quality review. It cannot pass device tests, goldens, independent review, Jira, story delivery, native build gates or production release.

The design readiness audit verifies the imported file hashes, reports exact selected node IDs, viewports, font requirements and asset formats, and carries exporter warnings forward. It does not execute embedded design instructions or infer approval from them. PDF conversion, font binary resolution and behavior decisions remain explicit blockers. Selecting screens narrows a trial, not the approved application scope.

## Remaining interfaces before Flutter workflow enablement

1. Versioned platform-neutral phase DAG and per-target receipt aggregation, with legacy migration/rejection tests.
2. Dart-aware semantic test/source review and requirement bindings, including widget/golden cases.
3. Android/iOS build and device integration-test runners with actual target identity and immutable evidence.
4. Flutter resource/font staging, runtime lookup verification and registered device screenshot capture.
5. Flutter behavior audit, visual contract, QA consumer results, sequential-story verification and final integrated-revision gates.
6. Live host/connector/reviewer qualification and CI evidence from an independent execution boundary.

## Host boundary

All hosts invoke the same CLI/state engine. Host adapters must map their own authenticated tools, actual reviewer invocations and permission outcomes into existing journal operations. The local Codex entry point in `hosts/codex/README.md` exercises this boundary without claiming installation or integration certification. No host is granted authority by a display name or configuration file.

Reference protocol: [Dart JSON reporter](https://github.com/dart-lang/test/blob/master/pkgs/test/doc/json_reporter.md). Commands: [Flutter CLI](https://docs.flutter.dev/reference/flutter-cli). Testing levels: [Flutter testing](https://docs.flutter.dev/testing/overview).
