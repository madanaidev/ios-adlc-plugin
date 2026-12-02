# Explicit visual correction candidates

Source metadata and a reference raster can disagree. Preserve both immutable inputs. Do not silently rewrite source values or infer approval from a lower mismatch score.

`visual_corrections.validate(import_root, candidates)` re-verifies imported evidence, screen and node identity, source and reference SHA-256, and the exact original numeric value. The current experimental property allowlist contains only `font.letterSpacing`; candidates require a rationale and `candidate-pending-review` status. The projection template applies valid candidates separately from raw node data. This is an experimental review mechanism, not a release approval gate.

Compare equal logical viewports and disclose raster density. Raw region mismatch remains available. Optional text-color ink bounds and one-logical-pixel neighborhood diagnostics explain rasterization differences without shifting pixels or granting acceptance. Background colors can confound masks. Small icons must be reviewed individually even when large uniform backgrounds make aggregate mismatch low.

A node named scrim does not imply a gradient. Inspect actual fills and opacity. Exported PDF intrinsic bounds can differ from vector node frames; stretching that asset can distort strokes. Such mismatches remain unresolved until a sourced sizing policy is implemented and reviewed.

The full Flutter story workflow remains disabled pending independent review and lifecycle qualification.
