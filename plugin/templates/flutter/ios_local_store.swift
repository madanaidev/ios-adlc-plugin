import Flutter
import Security
import Foundation

final class ADLCLocalStore {
  static let service = (Bundle.main.bundleIdentifier ?? "adlc.trial") + ".local-state"
  static let account = "profile-and-activity-v1"
  static var query: [String: Any] {
    [kSecClass as String: kSecClassGenericPassword,
     kSecAttrService as String: service, kSecAttrAccount as String: account]
  }
  static func handle(_ call: FlutterMethodCall, result: FlutterResult) {
    var status: OSStatus
    switch call.method {
    case "read":
      var q = query
      q[kSecReturnData as String] = true
      q[kSecMatchLimit as String] = kSecMatchLimitOne
      var item: CFTypeRef?
      status = SecItemCopyMatching(q as CFDictionary, &item)
      if status == errSecItemNotFound { result(nil); return }
      if status == errSecSuccess {
        guard let data = item as? Data, let value = String(data: data, encoding: .utf8) else {
          result(FlutterError(code: "invalid-record", message: "Local record cannot be decoded", details: nil)); return
        }
        result(value); return
      }
    case "write":
      guard let value = call.arguments as? String, let data = value.data(using: .utf8), data.count <= 65536 else {
        result(FlutterError(code: "invalid-record", message: "Local record exceeds supported size", details: nil)); return
      }
      status = SecItemUpdate(query as CFDictionary, [kSecValueData as String: data] as CFDictionary)
      if status == errSecItemNotFound {
        var q = query
        q[kSecValueData as String] = data
        q[kSecAttrAccessible as String] = kSecAttrAccessibleWhenUnlockedThisDeviceOnly
        status = SecItemAdd(q as CFDictionary, nil)
      }
      if status == errSecSuccess { result(nil); return }
    case "delete":
      status = SecItemDelete(query as CFDictionary)
      if status == errSecSuccess || status == errSecItemNotFound { result(nil); return }
    default: result(FlutterMethodNotImplemented); return
    }
    result(FlutterError(code: "keychain-failure", message: "Local storage operation failed", details: Int(status)))
  }
}
