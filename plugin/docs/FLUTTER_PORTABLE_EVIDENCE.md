# Portable local Flutter evidence

A receipt containing source hashes cannot reconstruct a deleted temporary app. Create a bundle while its exact source repository and original logs/images are available. This operation retains receipt-tracked source bytes plus the evidence needed by the existing host/native readers; it does not generate replacement execution results.

For temporary trials, add `--archive-sources` to `flutter-host-tests` or `flutter-native-tests`. After successful execution, the CLI creates `<run-directory>/portable/` and re-reads it using a temporary restored source tree. The original execution receipt is not modified. Archival failures fail the CLI and retain original run artifacts; an existing successful run receipt does not imply archival succeeded. Use the actual Flutter app directory as `--repository`: every file in that receipt's existing source snapshot is included, rather than an arbitrary subset. This can include receipt-tracked local configuration; keep the bundle with the project's local evidence.

To bundle an already verified run:

```bash
python scripts/adlc_runtime.py evidence-bundle-create \
  --repository <EXACT_CURRENT_FLUTTER_APP_DIRECTORY> \
  --receipt <ORIGINAL_HOST_OR_NATIVE_RECEIPT_JSON> \
  --output <NEW_BUNDLE_DIRECTORY_OUTSIDE_APP>
```

The bundle contains `bundle.json`, `sources.zip` and `evidence/`. Its manifest binds the complete source map, archive hash, unchanged receipt hash, original repository identity and copied log/probe/plan/image hashes. Host machine events retain their original recorded suite paths. Native framework case/capture files are copied exactly. The manifest's plugin version identifies the archiving tool's local version; it is not signed runner/CI identity. No missing source files are guessed or reconstructed from old hashes.

Move/copy the bundle as needed, then restore its sources into a fresh directory:

```bash
python scripts/adlc_runtime.py evidence-bundle-restore \
  --bundle <BUNDLE_DIRECTORY> --destination <FRESH_RESTORED_SOURCE_DIRECTORY>
python scripts/adlc_runtime.py evidence-bundle-audit \
  --bundle <BUNDLE_DIRECTORY> --repository <RESTORED_SOURCE_DIRECTORY> \
  --out <ARCHIVED_AUDIT_JSON>
```

The audit first validates manifest/archive/evidence membership and hashes, then re-runs the existing execution readers against the restored bytes. Original repository identities and host event paths remain unchanged; recorded absolute suite paths are mapped only to the same contained relative source path. Current snapshot equality, real test event parsing, native result/viewport/capture checks and template checks still apply. A moved host log cannot use an unrelated original suite path. Ordinary behavior/native audits retain their strict current-repository identity checks; they do not automatically switch to archived mode or fall back to this bundle.

A successful portable audit reports `archived-execution-consistency-verified`, with `newExecution=false`, `currentCheckoutVerified=false`, and visual/lifecycle/production acceptance false. It establishes local consistency of an old run, not current checkout correctness, trusted provenance or actual runtime replay. The bundle is mutable local evidence, not CI/provider attestation; its hashes do not establish an independent signer. Requirement, backend, permission, persistence, scroll-state and visual gates are not closed by restoring sources. Old native helper formats may require their matching adapter/template version; a source bundle is not a compatibility bypass.

Restoration does not install dependencies, restore SDK/toolchains/build outputs or execute scripts. Generated directories already excluded by source snapshots remain excluded. Host receipts include their full tracked config snapshot; native receipts retain the same two narrowly excluded SDK-derived files as before. File bytes and hashes are preserved; original file modes are not execution provenance and are not restored. Use a separately verified setup/test run for new execution.

Archive checks reject traversal, absolute/drive/backslash paths, case-colliding or duplicate members, symlinks/non-regular ZIP entries, changed files, unplanned evidence and existing restore destinations. All ZIP contents are validated before creating destination files. Resource limits: 20,000 source/evidence files, 64 MiB per member/evidence file, 512 MiB total source or evidence payload, 576 MiB source ZIP, 16 MiB manifest and 1,024 characters per source path. Limits reject unsupported sizes rather than silently dropping inputs. Archives use standard stored/deflated ZIP entries only. A failed filesystem write may leave a partial fresh destination; it never overwrites an existing project and must not be treated as a verified restore.

The generic [host portability fixture](../evaluations/flutter-portable-host/README.md) demonstrated two actual host cases followed by moved-bundle/original-directory removal/restoration and successful audit. Native archive relocation/deletion and tamper cases are offline protocol fixtures, not new live simulator execution. Previously deleted trial sources cannot retroactively be certified by this feature.
