# Generic Flutter trial prompt

This prompt exercises experimental tools. It does not enable the disabled full Flutter story workflow or authorize external writes.

> Prepare an isolated Flutter trial for `<PROJECT_NAME>` using `<FIGMA_URL_OR_STRUCTURED_EXPORT>` and target `<IOS_OR_ANDROID>`. Read runtime capabilities first and report unsupported operations. Inspect the actual design evidence, preserve source node/asset/font identities, and distinguish observed requirements from product decisions. Confirm unresolved behavior decisions before implementing dependent actions. Keep application-specific data outside the reusable plugin.
>
> Stage individual source assets with conversion provenance and bind font binaries by actual family/style/weight and license. Never use whole-screen reference images as an implementation. The source projection template is experimental and supports a limited property subset; report effects, gradient, adaptive-layout and accessibility gaps rather than silently discarding them.
>
> Write source-linked requirements and meaningful observable scenarios, then execute real host and selected-device tests. Keep expected case IDs fixed unless a reviewed scope change requires an update. Record failures, skips, source changes and unavailable dependencies honestly. Host widget rasters and device Flutter-view screenshots are distinct from operating-system full-screen captures.
>
> Compare matching logical viewports at explicit densities. Audit each meaningful text/asset region; a matching background must not conceal a wrong element. Do not declare production or visual acceptance from an aggregate score or artifact-write callback. Use approved criteria, trusted capture provenance and independent review for acceptance.
>
> For persistence, retain the installed app between test completion and a normal-entry relaunch. Check actual stored state and resulting UI; default test-runner uninstall cleanup is not a relaunch. Preserve raw logs and label the trial's remaining limitations. Do not create Jira/PR receipts or mark full Flutter lifecycle gates passed without the real approved integrations.

For current Dart source validation and exact host execution binding, use `flutter-source-audit` / `flutter-source-host-audit` as documented in `docs/FLUTTER_SOURCE_QUALITY.md`. Static checks cannot replace independent oracle review or the full Flutter lifecycle.
