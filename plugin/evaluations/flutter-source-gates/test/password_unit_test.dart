import 'package:flutter_test/flutter_test.dart';
import 'package:adlc_source_gate_trial/password_visibility.dart';

void main() {
  test('secure state is the default', () {
    final controller = AdlcPasswordVisibilityController();
    addTearDown(controller.dispose);
    expect(controller.obscured, isTrue);
  });
  test('show and hide return to the secure state', () {
    final controller = AdlcPasswordVisibilityController();
    addTearDown(controller.dispose);
    controller.toggle();
    expect(controller.obscured, isFalse);
    controller.toggle();
    expect(controller.obscured, isTrue);
  });
  test('each actual visibility change notifies once', () {
    final controller = AdlcPasswordVisibilityController();
    addTearDown(controller.dispose);
    var notifications = 0;
    controller.addListener(() => notifications++);
    controller.toggle();
    controller.hide();
    controller.hide();
    expect(notifications, 2);
    expect(controller.obscured, isTrue);
  });
  test('secure reset hides a currently visible field', () {
    final controller = AdlcPasswordVisibilityController();
    addTearDown(controller.dispose);
    controller.toggle();
    controller.hide();
    expect(controller.obscured, isTrue);
  });
  test('disposed controllers reject visibility mutation', () {
    final controller = AdlcPasswordVisibilityController();
    controller.dispose();
    expect(() => controller.toggle(), throwsStateError);
    expect(() => controller.hide(), throwsStateError);
  });
  test('independent fields do not share visibility', () {
    final first = AdlcPasswordVisibilityController();
    final second = AdlcPasswordVisibilityController();
    addTearDown(first.dispose);
    addTearDown(second.dispose);
    first.toggle();
    expect(first.obscured, isFalse);
    expect(second.obscured, isTrue);
  });
}
