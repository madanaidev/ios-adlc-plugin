import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import '../lib/main.dart';
import '../test_driver/adlc_evidence.dart';
void main(){
 final evidence=AdlcNativeEvidence();
 evidence.test('counter responds to a native tap',(tester)async{
  await tester.pumpWidget(const NativeFixture());await tester.pumpAndSettle();
  expect(find.text('Count: 0'),findsOneWidget);
  await tester.tap(find.byKey(const ValueKey('increment')));await tester.pumpAndSettle();
  expect(find.text('Count: 1'),findsOneWidget);await evidence.capture(tester,'counter-one');
 });
 evidence.test('like can be selected and cleared',(tester)async{
  await tester.pumpWidget(const SizedBox());await tester.pumpWidget(const NativeFixture());await tester.pumpAndSettle();
  await tester.tap(find.byKey(const ValueKey('like')));await tester.pumpAndSettle();expect(find.text('Unlike'),findsOneWidget);
  await evidence.capture(tester,'liked');
  await tester.tap(find.byKey(const ValueKey('like')));await tester.pumpAndSettle();expect(find.text('Like'),findsOneWidget);
  await evidence.capture(tester,'unliked');
 });
}
