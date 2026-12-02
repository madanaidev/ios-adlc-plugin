# Generic host evidence portability trial

Create a fresh temporary Flutter app directory. Copy this folder's `pubspec.yaml` and `test/controls_test.dart`, then copy `evaluations/flutter-native-smoke/lib/main.dart` into its `lib/main.dart`. Resolve cached SDK dependencies using `flutter pub get --offline` (this requires a compatible cached SDK/dependency graph). Keep plugin execution/evidence directories outside the app.

Expected IDs are `test/controls_test.dart::counter increments after a tap` and `test/controls_test.dart::like toggles on and off`. Store them as an explicit JSON array and invoke `flutter-host-tests` with that file, the explicit test path and `--archive-sources`. Follow `docs/FLUTTER_PORTABLE_EVIDENCE.md` to move the bundle, move the temporary app out of its recorded path, restore into a fresh directory and audit it. Never delete a user's project to perform this check.

The rc.24 development trial actually passed these two Flutter host cases and verified the relocated bundle after removing its own temporary fixture directory. It was host execution, not a native device run, Figma acceptance or production qualification. Native portable receipts are covered separately with explicitly offline protocol fixtures.
