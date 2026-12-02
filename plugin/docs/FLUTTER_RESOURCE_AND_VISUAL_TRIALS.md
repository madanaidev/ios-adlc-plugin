# Flutter resource and visual trials — experimental

`flutter_resources.py` stages source-receipted individual assets and explicit font bindings. PNG bytes are preserved; PDF assets require an explicit converter executable. The bundled `render_pdf_asset.swift` uses macOS PDFKit to rasterize a single-page asset directly at a declared density (1–4), with bounded output dimensions. It must not be used to turn an entire design reference screenshot into an app implementation.

Compile the converter on macOS, with a writable module cache:

```bash
swiftc -module-cache-path <WRITABLE_CACHE> scripts/render_pdf_asset.swift -o <CONVERTER_BINARY>
```

Font bindings contain family, style, numeric weight, source binary path and a license-file path. The stager reads the binary's actual family/style/weight and rejects mismatches, missing bindings/licenses, changed source hashes, unsupported formats and existing output directories. A failure removes only the fresh staging directory created by that attempt. Import evidence is immutable; staging inside it is rejected. The output manifest preserves resource hashes, PDF conversion commands/binary hash, pixel dimensions and license hashes. Metadata alone is not proof of font runtime resolution or exact Figma font version.

`templates/flutter/source_design.dart` is an experimental exported-node projection widget used by the isolated walkthrough trial. It draws individual text, image, fill, explicit-width stroke and uniform/per-corner radius nodes from source data. It is **not** a general production Flutter screen generator: effects, unspecified stroke edges/widths, missing visual properties, font-version/metrics differences, full accessibility, large-text reflow and unknown exporter formats still need implementation and verification. Application behavior belongs in the project coordinator, not this renderer.

`adlc_runtime.py flutter-host-tests --capture-directory <ABSOLUTE_DIRECTORY_OUTSIDE_APP>` optionally passes a host raster output directory to authored test code through `CAPTURE_DIR`. These are host widget renders, not iOS device screenshots. The host receipt never certifies their visual accuracy or native provenance.

`flutter_visual_observe.py` creates element-level observations from a source-verified imported frame and an actual rendered image. Supply the actual logical viewport explicitly. A different viewport, nonuniform density, identical reference bytes or re-encoded identical reference pixels is rejected. Density normalization is disclosed for both original files. Every source text/asset region gets its own mismatch measurement, so a large matching background cannot conceal a fully wrong heading. Omitted scrim properties remain visible as unresolved source data. The result always says `needs-review`, `visualAcceptance=false` and `productionReady=false`; it is not a substitute for approved criteria, registered capture provenance or independent review.

## Native trial lifecycle

The isolated reference project uses the Flutter SDK's integration_test driver to exercise real iOS widget actions and obtain Flutter-view screenshots. These do not include all operating-system chrome and must be labelled separately from `simctl` full-screen captures. A successful artifact-write callback acknowledges image storage only; it must not claim visual comparison passed.

For persistence trials, explicitly retain the app between the native test and the normal entry-point relaunch. The tested Flutter 3.47.8 `flutter drive` command otherwise stops and uninstalls the app at completion, removing its preferences. Use its supported `--keep-app-running` mode and verify the normal entry point against the preserved data. An uninstall/reinstall is not an app-relaunch persistence test.

Current Flutter lifecycle gates remain disabled. Native driver trials, source projections and visual observations do not bypass SRS review, Jira/story sequencing, device evidence contracts, independent review or final integrated CI requirements.

See [complete screen inventory](FLUTTER_SCREEN_INVENTORY.md) for all-screen route/resource checks and experimental text-run/PDF-bounds candidates.
