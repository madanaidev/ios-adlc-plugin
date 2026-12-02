import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:adlc_portable_trial/main.dart';
void main(){
 testWidgets('counter increments after a tap',(tester)async{
  await tester.pumpWidget(const NativeFixture());
  expect(find.text('Count: 0'),findsOneWidget);
  await tester.tap(find.byKey(const ValueKey('increment')));await tester.pump();
  expect(find.text('Count: 1'),findsOneWidget);expect(find.text('Count: 0'),findsNothing);
 });
 testWidgets('like toggles on and off',(tester)async{
  await tester.pumpWidget(const NativeFixture());
  await tester.tap(find.byKey(const ValueKey('like')));await tester.pump();
  expect(find.text('Unlike'),findsOneWidget);
  await tester.tap(find.byKey(const ValueKey('like')));await tester.pump();
  expect(find.text('Like'),findsOneWidget);expect(find.text('Unlike'),findsNothing);
 });
}
