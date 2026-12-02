# Experimental iOS local persistence

The reusable `local_state_store.dart` template defines read/write/delete storage boundaries. The iOS `ios_local_store.swift` template uses a fixed, app-bundle-namespaced Keychain item. It uses `kSecAttrAccessibleWhenUnlockedThisDeviceOnly`, returns operation failures explicitly, bounds write payloads, and never prints stored contents. Register a MethodChannel named `adlc.local_store/v1` with your Flutter engine registrar and delegate to `ADLCLocalStore.handle`. Keep the store implementation separate from the app's domain schema and imported design trees.

This adapter is iOS-only and experimental. It does not silently fall back to plaintext preferences or a memory store on an unsupported runtime. Memory stores are explicit test doubles. This is not a security certification or a complete backup/account/device migration policy. Do not assume uninstall clears Keychain data.

Required application contract:

- Version and validate the full stored record before applying any fields. Unknown/corrupt/read-failed data must remain intact with a retry/error path, never silently become a reset or a claimed cloud restore.
- Serialize mutations, persist the candidate, then publish committed UI state. Failed writes leave the previous committed state and retain form edits for retry. A local save must not imply remote success.
- Declare whether activity is scoped to a day, account, project or session. Test boundary rollover and concurrent submissions. Keep profile persistence distinct from daily example counters.
- Treat exported consent checkmarks as visual examples, never actual user consent. Native health permission and real AI consent remain unavailable until their full contracts exist.
- Separate saved profile data from static example chat/routine content; do not claim that saving fields recalculates personalized advice.
- Provide explicit, scoped deletion. A delete failure must retain the visible committed state. Tests must preserve pre-existing records, use isolated fixtures, avoid printing payloads, and refuse cleanup if the fixture has changed.
- Verify a new repository/widget instance against the actual platform store. Separately stop the app process and launch the normal entry point to observe cold restoration. Do not call widget recreation, reinstall survival or a fake store a complete relaunch proof.

The reference trial's domain model and profile form are application-specific. Only the storage boundary, native bridge and rendering/action templates are reusable plugin content. No local persistence trial enables the still-disabled full Flutter delivery workflow or certifies any assistant host.
