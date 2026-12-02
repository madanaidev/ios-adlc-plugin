// Optional state adapter. Bind only when the approved design/behavior requires it.
// The caller owns the TextEditingController, FocusNode, styling and semantics.
import 'package:flutter/foundation.dart';

class AdlcPasswordVisibilityController extends ChangeNotifier {
  bool _obscured = true;
  bool _disposed = false;

  bool get obscured => _obscured;

  void _checkAlive() {
    if (_disposed) throw StateError('Password visibility controller is disposed');
  }

  void toggle() {
    _checkAlive();
    _obscured = !_obscured;
    notifyListeners();
  }

  void hide() {
    _checkAlive();
    if (_obscured) return;
    _obscured = true;
    notifyListeners();
  }

  @override
  void dispose() {
    if (_disposed) return;
    _disposed = true;
    super.dispose();
  }
}
