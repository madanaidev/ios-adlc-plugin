import 'package:flutter/services.dart';

abstract interface class LocalStateStore {
  Future<String?> read();
  Future<void> write(String value);
  Future<void> delete();
}
class MemoryStateStore implements LocalStateStore {
  String? value;
  @override Future<String?> read() async => value;
  @override Future<void> write(String value) async { this.value=value; }
  @override Future<void> delete() async { value=null; }
}
class KeychainStateStore implements LocalStateStore {
  static const channel=MethodChannel('adlc.local_store/v1');
  @override Future<String?> read()=>channel.invokeMethod<String>('read');
  @override Future<void> write(String value)=>channel.invokeMethod<void>('write',value);
  @override Future<void> delete()=>channel.invokeMethod<void>('delete');
}
