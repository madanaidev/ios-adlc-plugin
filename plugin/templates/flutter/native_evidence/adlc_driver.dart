import 'dart:convert';
import 'dart:io';
import 'package:integration_test/integration_test_driver_extended.dart';

Future<void> main()async{
  final path=Platform.environment['ADLC_NATIVE_OUTPUT'];
  final runId=Platform.environment['ADLC_NATIVE_RUN_ID'];
  if(path==null || !path.startsWith('/') || runId==null || !RegExp(r'^[a-f0-9]{32}$').hasMatch(runId)) {
    throw StateError('Runner-provided absolute output and run identity required');
  }
  final output=Directory(path);await output.create(recursive:true);
  final stored=<String>{};
  await integrationDriver(writeResponseOnFailure:true,
    onScreenshot:(name,bytes,[args])async{
      if(!RegExp(r'^[a-z0-9][a-z0-9_-]{0,79}$').hasMatch(name) || !stored.add(name) || bytes.isEmpty)return false;
      await File('$path/$name.png').writeAsBytes(bytes,flush:true);
      return true; // Artifact storage only, never a visual comparison pass.
    },
    responseDataCallback:(data)async{
      final evidence=data?['adlcNative'];
      if(evidence is! Map || evidence['runId']!=runId)throw StateError('Missing/stale framework evidence');
      await File('$path/driver-result.json').writeAsString(jsonEncode({
        'schemaVersion':'1.0','runId':runId,'framework':evidence,
        'storedCaptures':stored.toList()..sort(),'visualAcceptance':false,
      }),flush:true);
    });
}
