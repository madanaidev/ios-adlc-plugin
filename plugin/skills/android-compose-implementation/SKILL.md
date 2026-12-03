---
name: android-compose-implementation
description: Implement and verify approved Android screens in Kotlin with Jetpack Compose (or the project's existing View system), MVVM, JUnit and Compose/Espresso UI tests, using the experimental Gradle host-test gate. Use for Android targets, not native iOS or Flutter.
---
# android-compose-implementation

Experimental runtime: the full Android story lifecycle is not enabled. Read docs/PLATFORM_SUPPORT.md, docs/AGENT_OPERATING_CONTRACT.md and docs/RENDER_FIDELITY.md. The parent owns approval, phase state and live connectors.

1. **Inspect first.** Read `settings.gradle[.kts]`, module build files, `minSdk`/`targetSdk`, Kotlin/AGP versions, existing UI toolkit (Compose vs XML Views), DI (Hilt/Koin/manual), navigation and test setup. Reuse the existing architecture; do not migrate toolkits or upgrade Gradle to make work easier.
2. **Bind the design.** Before coding a screen, open its source PNG and node tree. Inventory every region, copy string, color, type style, spacing, radius, asset and interactive element with its source node ID. Put colors/typography/shapes in the theme (`MaterialTheme` or existing tokens), strings in `strings.xml`, images in `res/drawable*` (vector for SVG where possible) and fonts in `res/font`. Missing values stay visible gaps.
3. **Architecture.** Screen composables are stateless and receive UI state + event lambdas; a `ViewModel` exposes immutable UI state via `StateFlow`; repositories own I/O. Model loading/content/empty/error states explicitly. Use `rememberSaveable` only for transient UI state. Respect edge-to-edge insets, font scale and RTL.
4. **Accessibility and test hooks.** Provide `contentDescription` for meaningful images, `Modifier.semantics`/`testTag` for interactive elements using stable IDs from the screen specification, and touch targets of at least 48dp.
5. **Tests designed before code.** Write JVM unit tests (`src/test`, JUnit4/5 + coroutines test) for ViewModel logic and Compose UI tests or Espresso (`src/androidTest`) for each planned scenario. Each case asserts an observable outcome; no empty, skipped (`@Ignore`) or duplicated bodies.
6. **Execute and audit.** From the plugin root:
   `scripts/adlc_runtime.py android-host-tests --repository <APP> --output <EVIDENCE_OUTSIDE_APP> --expected <IDS_JSON> [--task testDebugUnitTest|connectedDebugAndroidTest] [--module app]`
   Expected IDs are `fully.qualified.TestClass::methodName`. The runner uses the project `gradlew` with `--rerun`, reads only fresh JUnit XML and fails on any failure, skip or missing planned case. Device tests need a connected emulator/device (`adb devices`).
7. **Visual check.** Capture the running app on an emulator matching the design viewport (`adb exec-out screencap -p`), compare with the reference using design-fidelity-validation, and repair differences. Never resize mismatched viewports to pass.

Return changed paths, executed test IDs, receipt path and unresolved gaps. Lifecycle and production acceptance stay false.
