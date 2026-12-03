---
name: mobile-adlc
description: Entry point for building a mobile app from a Figma URL or design-export ZIP on any supported platform. Use it to pick native iOS, Android, Flutter or React Native and route to the right workflow; use ios-adlc directly when the target is already native iOS.
---
# mobile-adlc

Platform router for the ADLC workflow. Run plugin scripts with the project-root Python environment (normally `<repo>/.venv311/bin/python`). Read docs/PLATFORM_SUPPORT.md first.

1. **Collect the input.** Accept a supported Figma design/file URL (needs a Dev or Full seat on a paid Figma plan) or a structured design-export ZIP (works on a free plan). Follow docs/DESIGN_INPUT_SUPPORT.md. Never invent a Figma URL for an export.
2. **Detect or ask for the platform.** Inspect the repository: `*.xcodeproj`/`Package.swift` → native iOS; `settings.gradle[.kts]` without `pubspec.yaml`/`package.json` → Android; `pubspec.yaml` → Flutter; `package.json` with `react-native` → React Native. For a new project, record the user's choice in the single intake. Do not change an existing project's platform.
3. **Check what is supported now.** Run `scripts/adlc_runtime.py list`. Only `native-ios` has the full enabled lifecycle. `flutter`, `android` and `react-native` are experimental: state this to the user before any work.
4. **Route.**
   - native iOS → follow skills/ios-adlc/SKILL.md for the complete lifecycle.
   - Flutter → skills/flutter-screen-trial/SKILL.md and docs/FLUTTER_TRIAL_START_PROMPT.md.
   - Android → skills/android-compose-implementation/SKILL.md.
   - React Native → skills/react-native-implementation/SKILL.md.
5. **Shared phases for every platform.** Design analysis (figma-analysis, design-source-trace), requirements and SRS (requirement-analysis, srs-generation, traceability), Jira planning (jira-planning) and the one consolidated user approval are platform-neutral: run them exactly as ios-adlc describes before any Jira write or code change.
6. **Preflight.** For experimental runtimes run `scripts/adlc_runtime.py preflight --runtime <runtime> --repository <ABSOLUTE_APP_REPO> --out <ABSOLUTE_JSON_OUTSIDE_APP>`. Exit 2 means blocked; report the blocked checks and stop the affected execution phases.
7. **Report honestly.** For experimental platforms, keep lifecycle and production acceptance false. Report executed tests, missing device/visual evidence and remaining gates. Never reuse an iOS receipt to claim another platform passed.

Never merge, release or force-push. External writes follow the consolidated approval and the effect journal in docs/HOST_WORKFLOW.md.
