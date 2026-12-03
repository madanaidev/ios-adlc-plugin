---
name: react-native-implementation
description: Implement and verify approved React Native screens (bare or Expo) in TypeScript with Jest and React Native Testing Library, using the experimental Jest host-test gate and optional Detox/Maestro JUnit audits. Use for React Native targets, not native iOS, Android or Flutter.
---
# react-native-implementation

Experimental runtime: the full React Native story lifecycle is not enabled. Read docs/PLATFORM_SUPPORT.md, docs/AGENT_OPERATING_CONTRACT.md and docs/RENDER_FIDELITY.md. The parent owns approval, phase state and live connectors.

1. **Inspect first.** Read `package.json`, the lockfile, React Native/Expo version, TypeScript config, navigation library (React Navigation/Expo Router), state management, styling approach and existing tests. Reuse what exists; do not switch package managers or upgrade React Native to make work easier.
2. **Bind the design.** Before coding a screen, open its source PNG and node tree. Inventory every region, copy string, color, type style, spacing, radius, asset and interactive element with its source node ID. Centralize tokens in the existing theme module, load custom fonts explicitly (expo-font or native linking) and stage images at @1x/@2x/@3x. Missing values stay visible gaps.
3. **Architecture.** Presentational components receive props; screen containers or hooks own state and side effects; API/storage access lives in services. Model loading/content/empty/error states explicitly. Respect safe areas (`react-native-safe-area-context`), keyboard avoidance, font scaling and both iOS and Android behavior.
4. **Accessibility and test hooks.** Set `accessibilityLabel`/`accessibilityRole` on interactive elements and stable `testID`s from the screen specification.
5. **Tests designed before code.** Write Jest + React Native Testing Library tests for components/hooks/services with observable assertions; no `it.skip`, `it.todo`, empty or duplicated bodies. Mock only true external boundaries.
6. **Execute and audit.** From the plugin root:
   `scripts/adlc_runtime.py react-native-host-tests --repository <APP> --output <EVIDENCE_OUTSIDE_APP> --test <relative/test/file> --expected <IDS_JSON>`
   Expected IDs are `relative/test/file::full test name` (describe + it names). The runner uses the project's local `node_modules/.bin/jest --json`, rejecting failed, skipped, todo or missing cases.
7. **End-to-end on devices.** Run Detox or Maestro with a JUnit reporter on a simulator/emulator, then re-read the XML with `scripts/adlc_runtime.py junit-audit --report <xml> --expected <IDS_JSON> --out <JSON>`. That audit checks consistency only; it does not prove when the tests ran.
8. **Visual check.** Capture both iOS and Android at the design viewport, compare with design-fidelity-validation and repair differences.

Return changed paths, executed test IDs, receipt path and unresolved gaps. Lifecycle and production acceptance stay false.
