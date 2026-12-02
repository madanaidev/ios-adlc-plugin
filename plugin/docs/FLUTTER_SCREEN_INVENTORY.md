# Complete screen inventory for experimental Flutter trials

Import every supplied frame before choosing a trial slice. A limited walkthrough is not an all-screen implementation. Explicitly list deferred screens and source tab/navigation sections before reporting coverage.

`flutter_screen_inventory.py` compares an app's `assets/design.json`, resource manifest and explicit route bindings to the immutable import. Bind every screen exactly once, partition all top-level sections into content, navigation or explicitly justified operating-system chrome, and supply executable case identities. It rejects missing/duplicate screens or sections, navigation disguised as system chrome, changed raw projection trees, missing resources and stale asset hashes. Copying raw trees into a JSON file alone does not demonstrate implementation: the result explicitly sets `runtimeVerified=false` and `visualAcceptance=false`.

```sh
python scripts/flutter_screen_inventory.py \
  --import-root <STRUCTURED_IMPORT> --app-root <FLUTTER_APP> \
  --bindings <SCREEN_BINDINGS_JSON> --output <INVENTORY_REPORT>
```

Binding document shape:

```json
{"screens":[{"figmaNodeId":"1:1","route":"Home","contentSectionIds":["1:2"],"systemChromeSectionIds":["1:3"],"systemChromeReason":"OS draws live status chrome","bottomNavigationNodeId":"1:4","verificationTest":"test/screens_test.dart::home navigation"}]}
```

Absent navigation may use null, only when its source section is absent. A screen with a long exported frame requires scroll-content evidence plus real device captures of the beginning/end and a reachable fixed tab bar where designed. Do not shrink the whole frame to fit a phone. Do not draw a duplicate exported system home indicator on top of live iOS chrome.

Exercise every route, selected tab, detail return path, scroll endpoint and minimum safe touch area on the actual runtime. Preserve host/native screenshot provenance and label full-height host layout rasters separately from phone screenshots. A profile used for a tab without its own exported state is a derived candidate, not an observed screen.

Missing mixed-size text metadata requires an explicit source/reference-bound text-run candidate that preserves exact copy. Per-corner radius maps and explicitly sized strokes must be handled rather than crashing or silently disappearing. PDF vector exports may include stroke bounds outside the path frame, including a horizontal path with zero geometric height. Two experimental asset policies preserve declared raster density: intrinsic centered placement and intrinsic top-left placement. Both require source-box preconditions, exact source/reference/output hashes, a reason and pending-review status. They never allow arbitrary image warps. Keep separate per-node before/after observations; a policy that makes an icon worse must not be adopted to improve a global average.

The inventory calls the visual candidate validators, but independent review and production lifecycle gates remain necessary. Source metadata, declarations and passing test totals alone never establish complete feature behavior or production readiness.

For behavior after layout coverage, use [source-bound actions](FLUTTER_SOURCE_ACTIONS.md). Enumerate transitions and their persistence/effect scope; local UI state and unavailable service notices do not count as integrated backend features.
