# Platform support

The design, requirements, SRS, Jira planning and approval phases are platform-neutral. Implementation, test execution and evidence gates are platform-specific runtimes. Run `scripts/adlc_runtime.py list` for the live capability report.

| Runtime | Targets | Status | Implementation skill | Executable test gate |
| --- | --- | --- | --- | --- |
| `native-ios` | iOS | **Full lifecycle enabled** (release candidate) | `ios-coding`, `swiftui-implementation` | `xcode_runner.py`: XCTest + XCUITest from `.xcresult` |
| `flutter` | iOS, Android | Experimental | `flutter-screen-trial` | `flutter-host-tests`, `flutter-native-tests` (iOS simulator), source/requirement/visual audits |
| `android` | Android | Experimental | `android-compose-implementation` | `android-host-tests`: Gradle task + fresh JUnit XML |
| `react-native` | iOS, Android | Experimental | `react-native-implementation` | `react-native-host-tests`: local Jest `--json`; `junit-audit` for Detox/Maestro |

**Experimental** means the adapter's preflight and test gates run and are covered by offline regression tests, but the full story lifecycle (`workflow.py` story gates, release check) is disabled for that runtime. Receipts always carry `productionReady: false` and `lifecycleAcceptance: false`. A passing iOS run never qualifies another runtime.

## Android

Requirements: JDK 17+, Android SDK (`ANDROID_HOME`), the project's Gradle wrapper (`gradlew`), and for device tests an emulator or device visible to `adb`.

```bash
python scripts/adlc_runtime.py preflight --runtime android --repository /abs/app --out /abs/evidence/preflight.json
python scripts/adlc_runtime.py android-host-tests --repository /abs/app --output /abs/evidence \
  --expected /abs/expected-ids.json                       # JVM unit tests (testDebugUnitTest)
python scripts/adlc_runtime.py android-host-tests --repository /abs/app --output /abs/evidence \
  --task connectedDebugAndroidTest --expected /abs/expected-ids.json   # device / emulator tests
```

`expected-ids.json` lists `fully.qualified.TestClass::methodName` values. The runner calls `./gradlew :<module>:<task> --rerun`, reads only JUnit XML written during that run, and fails on any failure, skip, zero-test run, missing planned case or source change during execution.

## React Native

Requirements: Node.js, installed dependencies (`node_modules`), a committed lockfile, Jest configured in the project; Xcode for iOS and the Android SDK for Android device work.

```bash
python scripts/adlc_runtime.py preflight --runtime react-native --repository /abs/app --target ios --target android --out /abs/evidence/preflight.json
python scripts/adlc_runtime.py react-native-host-tests --repository /abs/app --output /abs/evidence \
  --test __tests__/Login.test.tsx --expected /abs/expected-ids.json
python scripts/adlc_runtime.py junit-audit --report /abs/detox-junit.xml --expected /abs/e2e-ids.json --out /abs/evidence/e2e-audit.json
```

Expected IDs are `relative/test/file::full test name`. The Jest gate rejects failed, pending/skipped, todo and missing cases and suite errors. `junit-audit` re-reads reports from Detox, Maestro or other runners; it verifies consistency, not when or how the tests ran.

## Flutter

See [FLUTTER_TRIAL_START_PROMPT.md](FLUTTER_TRIAL_START_PROMPT.md), [RUNTIME_ADAPTER_CONTRACT.md](RUNTIME_ADAPTER_CONTRACT.md) and the `FLUTTER_*` documents.

## What is still required before an experimental runtime is enabled

1. Story-level build/test/visual gates integrated into `workflow.py` with a versioned, platform-neutral receipt contract.
2. Native capture registration and visual comparison for that platform's emulator/simulator.
3. Real, authenticated end-to-end trials (design → Jira → code → tests → draft PR → CI) recorded as live evidence.
4. Independent review of agent output for that platform.
