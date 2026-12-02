# Flutter source and host evidence gates

These operations reject common invalid/placeholder test sources before a story can treat host execution as useful evidence. They are conservative source checks and local receipt consistency checks, not a Dart compiler or independent semantic review. The full Flutter lifecycle remains disabled.

```sh
python scripts/adlc_runtime.py flutter-source-audit \
  --repository <APP> --manifest <UNIT_OR_UI_WORK_MANIFEST_JSON> --out <SOURCE_REPORT_JSON>
python scripts/adlc_runtime.py flutter-source-host-audit \
  --repository <APP> --manifest <UNIT_WORK_MANIFEST_JSON> \
  --manifest <UI_WORK_MANIFEST_JSON> --receipt <ACTUAL_HOST_RECEIPT_JSON> \
  --out <SOURCE_HOST_REPORT_JSON>
```

Use the existing `work-manifest` schema: `schemaVersion=1.0`, `kind=unit-tests` or `ui-tests`, and entries with contained `_test.dart` paths, current SHA256, requirementIds and exact `file::full test name` testIds. Every direct test in each selected file must be declared. Group prefixes are part of the reporter identity. Keep unit and widget sources separate; unit manifests require `test` and UI manifests require `testWidgets`. A host run that includes both layers requires both complete manifests. A UI-only source/host gate may pass for its stated layer; it cannot imply unit coverage.

The supported source subset uses literal names, nested literal `group` blocks and direct block callbacks (optionally async). Dynamic/interpolated names, indirect/arrow callbacks and unsupported lexical constructs require explicit source review or a reviewed parser extension; they are not guessed into test identities. Comments, including nested block comments, are excluded from executable inspection. Dart literals are retained for body identity. Some Dart escape/interpolation forms are outside this conservative scanner; actual Dart compilation remains required.

The source audit rejects missing expectations, non-direct member `expect` calls used as the only oracle, simple constant/constant-alias subjects, self comparisons, duplicate executable token bodies, unimplemented bodies and skipped/computed-skip tests or groups. `skip: false` is supported. No static heuristic proves that a production subject, action, boundary or assertion is semantically adequate. Helpers, aliases, imported functions and arbitrary control/data flow need independent review. `static-source-check-passed` means only that these rejection checks passed.

The source/host operation re-runs source audits and the existing strict host receipt reader. It verifies current complete source snapshot, original repository/log identity, log hashes and parsed real machine events. Declared identifiers must exactly equal both the executed set and planned expected IDs, not merely a subset. One complete manifest per layer is allowed; reused body/identity across layers is rejected. Stale manifests, missing tests, extra unplanned execution and changed sources/logs fail. A static failure remains blocked even if the host command exited successfully. Existing receipts are not rewritten or promoted.

Exit 0 indicates the declared static or local source/host check passed; exit 2 reports source-quality gaps; exit 1 rejects invalid/stale/unsupported input. Semantic oracle, native, visual, lifecycle and production acceptance remain false. Requirement IDs in a work manifest are declarations; the criterion/source obligation graph and actual current requirement mappings must be checked separately.

The host reader validates the complete receipt schema, nonblank SDK identities and the exact `test --no-pub --machine` command shape, including selected sources and the optional external CAPTURE_DIR. It rejects extra flags, relabelled commands, linked receipt/log files and log aliases. Every selected source needs an explicit expected case. Reads are bounded to 16 MiB per receipt, 64 MiB per machine stream, 1 MiB per line and 250,000 lines; growing streams and invalid UTF-8 fail. File hashing is streamed. These limits are supported-input boundaries, not permissions to omit required tests.

For an optional reusable password state adapter and an actual trial with both unit/UI layers, see [password visibility](FLUTTER_PASSWORD_VISIBILITY.md). Mutable callback counters are not classified as immutable constant aliases; arbitrary state/data flow still requires independent review.
