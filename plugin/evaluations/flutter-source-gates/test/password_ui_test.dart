import 'package:flutter/material.dart';
import 'package:flutter/semantics.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:adlc_source_gate_trial/password_visibility.dart';

Widget fixture(AdlcPasswordVisibilityController visibility,
    TextEditingController text, FocusNode focus,
    {ValueChanged<String>? onSubmit}) {
  return MaterialApp(home: Scaffold(body: ListenableBuilder(
    listenable: visibility,
    builder: (context, _) => TextField(
      key: const ValueKey('password'),
      controller: text,
      focusNode: focus,
      obscureText: visibility.obscured,
      onSubmitted: onSubmit,
      decoration: InputDecoration(suffixIcon: Semantics(
        key: const ValueKey('visibility-semantics'),
        button: true,
        toggled: !visibility.obscured,
        label: visibility.obscured ? 'Show password' : 'Hide password',
        child: ExcludeSemantics(child: IconButton(
          key: const ValueKey('eye'),
          onPressed: visibility.toggle,
          icon: Icon(visibility.obscured ? Icons.visibility : Icons.visibility_off),
        )),
      )),
    ),
  )));
}

void main() {
  testWidgets('field starts obscured and eye toggles both ways', (tester) async {
    final visibility = AdlcPasswordVisibilityController();
    final text = TextEditingController();
    final focus = FocusNode();
    await tester.pumpWidget(fixture(visibility, text, focus));
    expect(tester.widget<TextField>(find.byKey(const ValueKey('password'))).obscureText, isTrue);
    await tester.tap(find.byKey(const ValueKey('eye')));
    await tester.pump();
    expect(tester.widget<TextField>(find.byKey(const ValueKey('password'))).obscureText, isFalse);
    await tester.tap(find.byKey(const ValueKey('eye')));
    await tester.pump();
    expect(tester.widget<TextField>(find.byKey(const ValueKey('password'))).obscureText, isTrue);
    await tester.pumpWidget(const SizedBox());
    visibility.dispose(); text.dispose(); focus.dispose();
  });
  testWidgets('eye preserves typed value selection and focus', (tester) async {
    final visibility = AdlcPasswordVisibilityController();
    final text = TextEditingController();
    final focus = FocusNode();
    await tester.pumpWidget(fixture(visibility, text, focus));
    await tester.enterText(find.byKey(const ValueKey('password')), 'synthetic-value');
    text.selection = const TextSelection(baseOffset: 2, extentOffset: 7);
    await tester.pump();
    await tester.tap(find.byKey(const ValueKey('eye')));
    await tester.pump();
    expect(text.text, 'synthetic-value');
    expect(text.selection, const TextSelection(baseOffset: 2, extentOffset: 7));
    expect(focus.hasFocus, isTrue);
    await tester.pumpWidget(const SizedBox());
    visibility.dispose(); text.dispose(); focus.dispose();
  });
  testWidgets('submission receives unchanged input after toggling', (tester) async {
    final visibility = AdlcPasswordVisibilityController();
    final text = TextEditingController();
    final focus = FocusNode();
    String? submitted;
    await tester.pumpWidget(fixture(visibility, text, focus, onSubmit: (value) => submitted = value));
    await tester.enterText(find.byKey(const ValueKey('password')), 'synthetic-submit');
    await tester.tap(find.byKey(const ValueKey('eye')));
    await tester.pump();
    await tester.testTextInput.receiveAction(TextInputAction.done);
    await tester.pump();
    expect(submitted, 'synthetic-submit');
    await tester.pumpWidget(const SizedBox());
    visibility.dispose(); text.dispose(); focus.dispose();
  });
  testWidgets('eye exposes the current accessibility state', (tester) async {
    final handle = tester.ensureSemantics();
    final visibility = AdlcPasswordVisibilityController();
    final text = TextEditingController();
    final focus = FocusNode();
    await tester.pumpWidget(fixture(visibility, text, focus));
    final before = tester.getSemantics(find.byKey(const ValueKey('visibility-semantics'))).getSemanticsData();
    expect(before.label, 'Show password');
    expect(before.hasFlag(SemanticsFlag.isToggled), isFalse);
    await tester.tap(find.byKey(const ValueKey('eye')));
    await tester.pump();
    final after = tester.getSemantics(find.byKey(const ValueKey('visibility-semantics'))).getSemanticsData();
    expect(after.label, 'Hide password');
    expect(after.hasFlag(SemanticsFlag.isToggled), isTrue);
    await tester.pumpWidget(const SizedBox());
    visibility.dispose(); text.dispose(); focus.dispose(); handle.dispose();
  });
}
