# Field & Folk source repair — 2026-10-08

Status: repaired QA candidate, NOT native/visual accepted and NOT production certified.

## Reproduced causes and changes

- Backend snake_case product keys did not match Swift DTO fields. Explicit CodingKeys now decode the real response. A captured six-product response is covered by a new native decoder test. Original static inspection blocks all six products; repaired inspection is compatible. Static inspection is not native execution.
- Fonts were listed under Fonts/... although the Xcode resource build copies them to bundle root. Debug/Release plists and project.yml now agree. Design text uses registered Lora/Inter names and observed principal colors; runtime lookup XCTest added.
- Shop add actions were empty; Home selected product was lost; search edits never requested data. Real cart actions, selected detail routing, categories/search, stale request protection and visible loading/error/empty/retry states added.
- Original seed had invented product names, prices and media. Dedicated QA seed now uses six observed catalog items and image aliases; non-source descriptions/origins are explicitly synthetic QA. Tomato detail hero uses its source product-photograph-6 instead of the card thumbnail. The source example basket 2 tomatoes + strawberries + oats yields 18.00 subtotal, 3.60 QA discount, 3.50 delivery, 17.90 total.
- Anonymous shared carts, cross-user delete SQL, invalid body/quantity failures, duplicate registration crash, expired OTP and access/refresh token confusion repaired. Demo phone whitelist is exact. Unconfigured real SMS returns an honest failure. Production initialization does not seed examples, and production demo checkout is unavailable.
- Registration first/last name, phone and neighborhood now persist; authenticated profile endpoint and personalized greeting added. Checkout requires an entered address rather than silently submitting an invented address. Payment remains simulated_unpaid.
- Native UI tests now actually register/login, verify OTP, filter/search, select packs, mutate/persist/isolate carts and create demo orders. Screenshot attachments are saved to xcresult. An invisible Enter Store shortcut was removed. Test-only session reset stays Debug-only.

## Executed here

- Backend: 48 passing tests against actual HTTP requests and disposable SQLite databases.
- Plugin: 199 passing tests; plugin structure/frontmatter/schema validator passed.
- Swift: 16 files parsed with tree-sitter with zero syntax errors; plists, scheme XML and project.yml parsed.
- Actual six-product API sample captured; original DTO static audit blocked, repaired DTO static audit compatible.

These are separate evidence types. Swift syntax parsing does not establish type checking, a successful Xcode build, UIFont resolution or visual matching. Native XCTest/XCUITest and all eight screen screenshot comparisons were NOT RUN here because this environment has no macOS/Xcode. No PR/Jira write was performed.

## Run on the Mac

Keep your current project, databases and run history backed up. Merge these changed sources into a separate working branch; do not overwrite a customer database or delete tickets. Both ZIPs contain source only, without the uploaded development databases/caches.

1. Extract backend ZIP into a folder containing backend/app/server.py. Run `bash run-qa.sh` there. It starts the dedicated fieldfolk_qa.db on localhost:8000 and idempotently seeds the observed catalog. It refuses a database filename without qa/test. Preserve legacy development databases; this seed does not clean unrelated old products in an existing QA database, so use the new dedicated file for an exact six-product baseline.
2. Extract iOS ZIP. Open FieldAndFolk.xcodeproj, select an available simulator, and build Debug. The Debug app uses localhost:8000 by default; set API_BASE_URL in its launch environment for another target. Physical devices need an independently configured reachable QA host; loopback points to the device itself.
3. In the iOS source folder run `xcrun simctl list devices available`, then `SIMULATOR_UDID=<actual-id> bash verify-on-mac.sh`. Backend must remain running. Native tests use unique QA accounts and the real API. Fixed OTP: 123456 for +15550100001 through +15550100099 only. FRESH20 is a QA configuration, not a production promotion rule.
4. Review qa-results/.../xcode-test.log and xcresult. Repair any build/native failures before claiming a pass. Capture all eight screens with matching viewport/state; full-content reference PNGs cannot be compared to shorter viewport screenshots by stretching/resizing. Use existing imported references and plugin validate_fidelity.py; record real measurements and component reviews.

## Remaining acceptance/release gaps

- All-screen visual matching remains unverified. Native system tab bars, auth/detail sheets, keyboard behavior, spacing/crops and full scroll content need rendered comparison. Home/Shop and auth composition were improved, but no exact-match claim is justified.
- Registration optional profile-photo upload and location action are not implemented. Product detail nutrition/rating/storage/delivery content is not fully modeled by the backend/UI. Cart still lacks full source quantity-edit/promo/address-card composition. These are concrete screen gaps to complete through the repair prompt; do not mark their stories complete.
- The app retains its existing Orders tab where the source has Account. No Account screen design was exported. Preserve this discrepancy as a scope/design gap rather than inventing an approved Account flow.
- Forgot-password, full localization/theme/dynamic-type coverage, client session refresh/expiry recovery, order idempotency, inventory rules, payment and real SMS providers remain incomplete. Tests do not cover every possible edge case.
- The existing stdlib HTTP server, SQLite and handwritten JWT implementation were preserved for reproducible QA repair. They are not a validated production stack, PostgreSQL integration or deployed backend. Production release needs the approved maintained framework/auth/database/deployment integration and real security/operational tests. No stack was silently replaced.
- Release requires a configured HTTPS API_BASE_URL; it intentionally fails configuration when absent. Broad HTTP allowance exists only in the Debug plist for local QA, not Release.

## Plugin change

rc.5 adds client-contract-verification skill, static DTO/catalog triage, and enforced policy-3 native consumer receipt checks tied to actual response/model hashes and parsed Passed XCTest nodes. Agent instructions and repair prompt now require the actual API-to-decoder-to-UI loop before accepting screens. One consolidated material module/document approval remains; routine fixes and tests do not ask again. Existing policy-2 runs are preserved until explicitly upgraded; updated policy-3 plans must add endpoint clientContract mappings and re-review the changed document package once.
