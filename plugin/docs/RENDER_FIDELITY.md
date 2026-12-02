# Source-to-render fidelity

Apply the current project’s blueprint, fonts, colors, geometry, assets and approved states. The Welcome/Field & Folk examples below are historical regression fixtures only; they are not requirements or defaults for a new design.

The supplied Welcome implementation fails visibly: the full-bleed photograph became a thumbnail; brand regions disappeared; headline weight, wrapping and alignment changed; CTA foreground/background colors were reversed; copy and badges were invented. Preserve this failing pair under evaluations/render-regressions/welcome-mismatch. The images are 390×900 and 944×2048; a direct pixel score is ineligible. Never stretch either image to report success.

In the archived Welcome case, the source specifies Lora Regular 43 pt, weight 400, 47.300001 pt line height, -1.3 pt letter spacing and left alignment for the headline. Body copy uses Inter Regular 14 pt. CTA fill is #faf8f1 and text #315d3d. Read the actual tree for every other node. Do not infer an exact runtime font from the screenshot. Scrim gradient stops are missing in the export: record that gap rather than fabricate observed values.

## Workflow

1. Import the archive using import_figma_export.py, then build the blueprint before document review:

```bash
.venv311/bin/python .agents/plugins/ios-adlc-plugin/scripts/build_design_blueprint.py \
  --import-root .ios-adlc/imports/field-folk-001 \
  --out .ios-adlc/current/design-blueprint.json
```

The blueprint copies hashed source evidence into the run. It records every node, exact text, font properties, local geometry and asset variant. It is a verification artifact outside the approval document digest. Source changes affecting product decisions still require revised documents and approval. Conflicting evidence is preserved; use a new run/import revision.

2. After existing documentation approval and Jira/architecture gates, begin implementation. Stage exact resources into the approved application target paths:

```bash
.venv311/bin/python .agents/plugins/ios-adlc-plugin/scripts/stage_design_resources.py \
  --run .ios-adlc/current --assets-directory App/Assets.xcassets \
  --strings-path App/Localizable.xcstrings --source-language en \
  --out staged-resources.json
```

Replace target paths with real project paths. This creates image/color catalogs and exact localized source strings; it does not prove target membership or runtime resolution. Existing differing resources are preserved and require reconciliation. Obtain licensed binaries for the font families/styles in the current blueprint, register them using the approved target mechanism, and inspect actual runtime font names. Do not substitute fonts or introduce undocumented fallbacks; system fonts are valid when they match the supplied design and runtime verification. Retain separate fill/text tokens. Native status/home indicators belong to the system.

3. Build and capture the current implementation inside the running implementation phase. This smoke build permits fidelity checks before formal test/Xcode phases; it does not replace those phases. Match viewport, scale, theme, language, text size and state. Implement responsive crop/anchors within approved rules rather than hardcoding the reference as the only device. Preserve real controls and accessible text; never render the entire design PNG as the UI.

4. Validate resources and the complete render contract:

```bash
.venv311/bin/python .agents/plugins/ios-adlc-plugin/scripts/validate_fidelity.py \
  --run .ios-adlc/current
```

Implementation and final review both enforce this check. Missing resources, fallback fonts, incorrect copy, geometry, color, node coverage, stale captures, unmatched reference dimensions or missing component checks block completion. Repair and recapture the smallest affected screen. Do not increase tolerances. Routine correction to approved design requires no extra user approval.

## Artifact contracts

All paths are constrained to the run or approved repository. SHA-256 values must match bytes on disk. See scripts/fidelity_contract.py for the executable contract and tests/test_fidelity_contract.py for synthetic examples (never live evidence).

- `resource-bindings.json`: `fonts` keyed by blueprint font ID with verified status, exact family/style/weight, PostScript name, fallbackUsed false, hashed fontFiles/registrationFiles and hashed runtimeEvidence. Runtime font JSON includes resolved true, fallbackUsed false and matching metadata; variable font axes must match. Font binary metadata is independently inspected. `assets` keyed by asset ID include verified assetName, sourceVariant, installedFile, catalogContents and runtimeEvidence with loaded true. Converted assets require explicit input/output hashes, tool and evidence.
- `render-audit.json`: implementationDigest binds the current implementation manifest; entries cover every screen/theme/language variant. Each includes viewportPoints, hashed hierarchyEvidence, renderedNodes and reviewed components. Rendered nodes preserve source IDs, geometry, exact copy, typography, registered PostScript name, assetName and appearance. Every component requires typography/colors/assets/copy/layout/alignment/clipping checks, reviewer and no unresolved differences. Do not assert success from code inspection alone.
- `visual-report.json`: entries cover the same variants, hashed reference/actual/diff, captureEvidence, measured metrics/dimensions, reviewer/device/viewport and no unresolved differences. Capture evidence records Darwin platform, tool, command, bundleId, current implementationDigest and actualSha256. Reference kind is observed or an approved-derived reference explicitly recorded in screen specifications and blueprint. An observed reference must match exported evidence. Different reference/actual paths are required. Channel tolerance cannot exceed 32; mismatch fraction cannot exceed 0.05; approved stricter criteria take priority.

Runtime hierarchy/font/asset/capture attestations are host evidence, not cryptographic proof that Xcode ran. Review them against actual tool output. Unit tests exercise rejection logic with synthetic fonts/images; they do not certify a native app. Historical app source repairs do not establish acceptance of the current generated app. Current native captures and test receipts are still required.

Policy 3 adds the whole-project QA data and scenario gates described in [PROJECT_QA.md](PROJECT_QA.md). Preserve per-field provenance and per-case executed evidence in project memory; historical or mocked results cannot replace current real data.

## Explicit image-density normalization (rc.8)

Equal point viewports at different pixel densities may be compared with compare_scaled. Supply all three CLI options together: --viewport-points 390 844 --reference-scale 1 --actual-scale 3. The example permits 390×844 versus 1170×2532; 390×900 versus 1170×2532 remains blocked. Do not crop to common height or stretch an image. The unchanged strict compare API remains the default.

visual-report entries opting into this path include density {viewportPoints, referenceScale, actualScale}. viewportPoints must equal the blueprint designViewport, runtime audit viewportPoints and capture evidence viewportPoints; actualScale must match capture evidence. Each original image must have exactly viewport × declared scale pixels. compare_scaled uniformly downsamples to the lower observed density using Lanczos, records both original dimensions, viewport, scales and normalization, and preserves original files/hashes. Store its complete returned metrics; the fidelity gate recomputes them. capture_simulator.py accepts the same density options and records them in capture evidence. ReferenceDimensions and actualDimensions remain original pixel sizes.

No tolerance changes, partial crops or altered design references are implicit. Node-level geometry, typography, clipping, resource and independent component review still apply. Uniform density normalization can lose subpixel detail; inspect original captures and native hierarchy rather than treating a low-resolution pixel pass as complete visual proof.
