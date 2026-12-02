import 'package:flutter_test/flutter_test.dart';
import 'package:integration_test/integration_test.dart';

/// Flat test names only. Framework results, not a caller-authored completed list.
class AdlcNativeEvidence {
  AdlcNativeEvidence() {
    tearDownAll(() {
      binding.reportData ??= <String,dynamic>{};
      binding.reportData!['adlcNative'] = {
        'schemaVersion':'1.0', 'runId':const String.fromEnvironment('ADLC_RUN_ID'),
        'results':{for(final entry in binding.results.entries)
          entry.key:entry.value=='success'?'passed':'failed'},
        'captures':captures,
      };
    });
  }
  final binding=IntegrationTestWidgetsFlutterBinding.ensureInitialized();
  final captures=<String,Map<String,dynamic>>{};
  final _names=<String>{};
  String? _active;
  void test(String name,Future<void> Function(WidgetTester) body) {
    if(name.trim().isEmpty || !_names.add(name)) throw StateError('Unique native test names required');
    testWidgets(name,(tester)async{
      _active=name;
      try{await body(tester);}finally{_active=null;}
    });
  }
  Future<void> capture(WidgetTester tester,String name)async{
    if(_active==null || !RegExp(r'^[a-z0-9][a-z0-9_-]{0,79}$').hasMatch(name) || captures.containsKey(name)) {
      throw StateError('Capture requires an active case and unique safe name');
    }
    final size=tester.view.physicalSize,ratio=tester.view.devicePixelRatio;
    final bytes=await binding.takeScreenshot(name);
    if(bytes.isEmpty) throw StateError('Empty native screenshot');
    captures[name]={'caseName':_active,'physicalWidth':size.width,'physicalHeight':size.height,
      'pixelRatio':ratio,'logicalWidth':size.width/ratio,'logicalHeight':size.height/ratio,
      'kind':'flutter-view'};
  }
}
