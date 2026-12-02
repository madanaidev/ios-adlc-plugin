# Generic fresh project prompt

Use a new workspace/chat with the extracted plugin. Fill in the project name and either input A or B; omit the unused input. A source URL may optionally accompany a structured export. No historical app/audit is required.

```text
Start a fresh ADLC project using this local plugin version (read VERSION).
Runtime: <native-ios OR flutter>
Target platforms: <TARGET_PLATFORMS>

Project name: <PROJECT_NAME>
Input A — Figma design/file URL: <FIGMA_URL>
OR
Input B — structured design-export ZIP: <ABSOLUTE_STRUCTURED_EXPORT_ZIP>

For Flutter, read docs/FLUTTER_VERIFICATION_OBLIGATIONS.md, docs/FLUTTER_PORTABLE_EVIDENCE.md, docs/FLUTTER_EVIDENCE_PLAN.md, docs/FLUTTER_EVIDENCE_INPUT_AUDIT.md and docs/RUNTIME_ADAPTER_CONTRACT.md and docs/FLUTTER_BEHAVIOR_AUDIT.md and docs/FLUTTER_REQUIREMENT_AND_VISUAL_EVIDENCE.md first. Full Flutter story/native/production gates remain disabled; do not substitute native-ios delivery commands or claim the full workflow is ready. Use only implemented trial operations. Keep application-specific fixes in the project, and reusable engine/template/validation improvements in the plugin.

Read docs/DESIGN_INPUT_SUPPORT.md and docs/EVIDENCE_AND_STORY_DELIVERY.md. Use only this project's supplied design/prototype/assets and approved product decisions. Do not use historical sample apps, audits, colors, fonts, screen layouts, domain data or routes as project requirements.

Verify plugin discovery, Python, Xcode/simulator viewport and the required authenticated host MCP capabilities. Import the actual input. For export-only input, use immutable archive-hash identity without inventing a Figma URL. Preserve earlier work; collect missing backend/stack/repository/Jira/product choices together. Report unsupported formats/platforms and missing evidence accurately.

Inspect every selected screen, state, component and minor element. Prepare the complete SRS, source-element design-trace.json, interactionInventory, API/data contracts, Jira story/subtask previews and meaningful unit/UI scenarios. Link source nodes to requirements, acceptance criteria and tests. Preserve unknown functionality as questions; do not invent behavior from static icons. Present one consolidated documentation and integration-scope package for my approval before Jira writes or implementation.

After approval, pick one ready Jira story and its subtasks. Create/check out its approved branch before coding and acquire story-begin. Implement and test the approved slice. Use real API/production dependencies and distinct scenario actions/oracles. Verify UI, behavior, accessibility and error/recovery states against this design. Capture real matching native viewports/scroll states, compare references/actuals/diffs, and repair unresolved differences. Never substitute reference images, cloned tests or fabricated receipts for execution evidence. Use --archive-sources for temporary Flutter trials and verify a restored bundle before cleanup; an archived audit does not replace current-checkout tests or independent review.

Run story-verify before committing. Commit only verified changes, create the authorized draft PR, verify the actual PR head and passing CI, then record story-deliver. Pick the next story only after delivery passes. Preserve source/test hashes and immutable evidence/history. Do not auto-merge.

Finally verify the agreed integrated app against all selected design elements, all planned unit/UI scenarios and actual native result bundles. Report confirmed outputs, failed/unexecuted checks and production blockers accurately.
```

For current Dart source validation and exact host execution binding, use `flutter-source-audit` / `flutter-source-host-audit` as documented in `docs/FLUTTER_SOURCE_QUALITY.md`. Static checks cannot replace independent oracle review or the full Flutter lifecycle.
