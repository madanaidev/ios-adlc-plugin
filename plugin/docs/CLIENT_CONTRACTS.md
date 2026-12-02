# Native consumer gate for policy 3

The uploaded Field & Folk backend returned image_name/is_featured/is_organic while its Swift Product required imageName/isFeatured/isOrganic. Valid HTTP and backend tests did not make the screen usable. The same project had root-bundled fonts registered as Fonts/... and no-op shop add actions. This regression motivates a native consumer gate, not a new backend stack or another user approval.

Each qa-data-plan endpoint now includes clientContract: model, decoder, sourcePath (repository-relative) and unitCaseIds. IDs must resolve to planned native unit cases; include malformed-response setup and an exact decoder oracle. Use the actual production decoder and assert the captured success values as well as invalid response behavior. Include all nested models and media aliases in native checks.

Each qa-data-receipt endpoint includes clientContract: runner xcodebuild, status passed, fixtureOnly false, model, decoder, responseSha256 matching responseEvidence, sourceEvidence {path,sha256}, executionEvidence {path,sha256}, and testIds. executionEvidence is the JSON produced by xcrun xcresulttool get test-results tests --path <real .xcresult>. Native test nodes must be Passed, and identifiers must map exactly to the endpoint's planned unit cases. The current model file is hash-checked in the actual repository. These attestations remain subject to review of the original commands/logs/result bundle; JSON is not cryptographic proof of honest execution.

Run a focused native decoder smoke test early during implementation, preserving its result bundle. This does not complete the later unit/UI phases; full planned coverage, Xcode, all-screen resource/render checks and delivery gates remain required. Static triage or API JSON schema alone cannot pass the runtime gate. If macOS/Xcode is unavailable, return blocked/not-run, preserve the working fixes and give the exact native command.

Example triage (paths are project-specific, not automatic discovery):

```bash
.venv311/bin/python .agents/plugins/ios-adlc-plugin/scripts/audit_client_contracts.py \
  --swift-models FieldAndFolk/Domain/Models/Models.swift \
  --samples evidence/decoder-samples.json \
  --assets FieldAndFolk/Resources/Assets.xcassets \
  --out evidence/client-contract-static.json
```

Samples are keyed by model name, with object/list values. This is a limited textual Swift inspection, not a compiler. Preserve explicit native checks for unsupported syntax, nested types, custom decoders, JSON key strategies and actual raster/vector rendering.

Within existing approved scope, repair DTOs, font registration, media bindings, routes and actions without asking again per screen. Changing stack, payment behavior, product flows or source references requires the existing consolidated module/document approval. Existing policy 2 runs remain compatible; upgrading a policy 3 plan requires updating its hash-bound document review. Do not invalidate unrelated history or duplicate Jira tickets.
