# Flutter iOS simulator evidence

This experimental runner executes real Flutter integration tests on one explicitly selected, already booted iOS simulator. It does not enable the full Flutter delivery workflow. Android and physical devices are outside this adapter's validated scope.

Stage `templates/flutter/native_evidence/adlc_driver.dart` and `adlc_evidence.dart` unchanged in the application's `test_driver/` directory. Add SDK `integration_test` as a dev dependency and resolve dependencies before running. Author an `integration_test/*_test.dart` using `AdlcNativeEvidence.test` and `capture`; see the bundled `evaluations/flutter-native-smoke` fixture. Use flat, unique case names: grouped/prefixed names are not supported. Every planned case must capture at least one uniquely named Flutter-view PNG. The plan has exactly `schemaVersion: "1.0"` and `cases`, each containing `name` and `captures`.

```bash
python scripts/adlc_runtime.py flutter-native-tests \
  --repository <ABSOLUTE_FLUTTER_REPOSITORY> \
  --output <ABSOLUTE_EVIDENCE_DIRECTORY_OUTSIDE_REPOSITORY> \
  --device <BOOTED_IOS_SIMULATOR_UDID> \
  --target integration_test/native_test.dart \
  --plan <ABSOLUTE_CASE_PLAN_JSON> \
  --flutter <ABSOLUTE_FLUTTER_EXECUTABLE>
python scripts/adlc_runtime.py flutter-native-audit \
  --repository <ABSOLUTE_FLUTTER_REPOSITORY> \
  --receipt <RUN_DIRECTORY>/flutter-native-receipt.json \
  --out <ABSOLUTE_AUDIT_JSON>
```

The runner uses `flutter drive --keep-app-running --no-pub`, generates a fresh run nonce and verifies simulator identity before and after execution. Framework results must exactly match planned names and all pass; setup/teardown output is not counted as product scenarios. Missing/extra captures, failed or unplanned cases, stale authored sources, changed templates/logs/probes and pixel/viewport mismatches reject verification. Failed commands retain logs without a successful receipt. Capture callbacks confirm file storage, not visual acceptance.

Source snapshots exclude exactly the SDK-derived `ios/Flutter/Generated.xcconfig` and `ios/Flutter/flutter_export_environment.sh`; their before/after hashes remain in the receipt. Authored inputs remain bound. Native builds can alter these generated files, so run native trials before generating strict host receipts; do not weaken host-source verification to reuse a stale host receipt.

Receipts are locally re-readable consistency evidence, not trusted CI attestation. Test source and local files remain mutable. Flutter-view captures do not establish system permission UI coverage, Figma fidelity, accessibility, cold normal-entry relaunch, persistence, backend behavior or production acceptance. Those flags remain false. The runner does not uninstall the app; lifecycle and cleanup procedures require separate explicit tests. Use `native-requirements-audit` for explicit structural SRS/case mappings and `native-visual-audit` for registered screen diagnostics, as documented in `FLUTTER_REQUIREMENT_AND_VISUAL_EVIDENCE.md`. These operations do not clear host-only durable/remote/permission gaps or establish semantic/visual acceptance.

Validated locally with Flutter 3.47.8 / Dart 3.13.7, Xcode 26.2, iPhone 16 Plus simulator on iOS 18.6. The generic counter/toggle fixture passed two scenarios and produced three captures. Other SDK versions require their own compatibility run.

For temporary trial directories, add `--archive-sources` and follow [portable evidence](FLUTTER_PORTABLE_EVIDENCE.md). Retain exact sources/evidence before cleanup; a restored archival audit remains distinct from a new native execution.
