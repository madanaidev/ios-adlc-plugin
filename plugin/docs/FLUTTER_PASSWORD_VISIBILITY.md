# Password visibility state adapter and trial

`templates/flutter/password_visibility.dart` provides optional `AdlcPasswordVisibilityController` for a screen whose observed/approved behavior includes password visibility. It starts obscured, toggles, resets via `hide()`, notifies only for actual changes, rejects mutation after disposal and supports separate instances per field.

The adapter owns no password, TextEditingController, FocusNode, visual widget, localization or accessibility label. Bind the existing field/controller/focus using a listener or ListenableBuilder, preserving stable widget identity and selection. Do not recreate input/focus state when toggling. Build the eye control, geometry, icon variants, hit areas and labels from the current source specification. Expose the current obscured/visible state to accessibility. Wire submission to the unchanged existing input. A password field does not by itself authorize adding an eye control absent source evidence or an approved decision.

Call `hide()` on appropriate account/navigation/app lifecycle events only when required by the screen's approved behavior. This controller does not implement system screenshot privacy, authentication, secure storage, backend validation, account isolation or native lifecycle handling.

## Generic executable trial

Use an isolated temporary app, not a reference product:

1. Copy `evaluations/flutter-source-gates/pubspec.yaml` and its `test/` directory into the fresh app.
2. Copy the exact current `templates/flutter/password_visibility.dart` to the app's `lib/password_visibility.dart`.
3. Resolve/lock dependencies separately. Build unit/UI work manifests with full exact test names from their separate files, current SHA256 and the trial requirement IDs.
4. Run `flutter-host-tests` with both files, all ten expected IDs and `--archive-sources`.
5. Run `flutter-source-host-audit` with both manifests and the actual receipt path. Restore/re-audit the portable archive when required.

The six unit tests exercise secure default, round trip, notifications/idempotent reset, explicit hide, disposal and independent instances. Four widget tests exercise real TextField visibility, value/selection/focus preservation, unchanged submission and accessibility state. The UI is a synthetic test harness, not an implementation of a supplied design. These checks do not complete every application's interaction inventory or independent oracle review.

The rc.28 actual host trial ran all ten cases on Flutter 3.47.8 and passed. Both declared unit/UI layers are checked against the same re-read current receipt. No new native iOS/Android execution, Figma visual acceptance, backend or cold-process qualification is established by this fixture.
