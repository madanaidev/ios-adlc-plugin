---
name: client-contract-verification
description: Verify actual backend responses through the application decoder and resource bundle before accepting API-backed screen implementation.
---
# Actual response to actual screen

Read docs/AGENT_OPERATING_CONTRACT.md and docs/CLIENT_CONTRACTS.md. Work within the selected stack, approved contracts, existing application target and isolated QA database. The orchestrator owns shared phase state and connector writes.

1. Reproduce missing data using the real endpoint. Capture a sanitized response and status without bearer tokens. Locate the exact production DTO, JSONDecoder configuration and ViewModel consumer. JSON schema validation alone cannot detect a Swift CodingKeys mismatch.
2. Use audit_client_contracts.py for supported Swift stored properties as early read-only triage. It must reject missing keys, incompatible types and unresolved catalog files. Unsupported/custom/nested decoding requires native tests. Its compatible status never means native execution passed.
3. Write XCTest using the production DTO/decoder and the captured response, including missing/null/type-invalid variants. Assert business values and media aliases, not just collection count. Run this early before composing all screens; do not mark later workflow phases passed early.
4. Confirm UIImage and UIFont resolution inside the built application. Check Info.plist resource paths, Xcode membership and variable-font names. Source file existence is insufficient. Do not hide failures with arbitrary placeholder produce images or system fonts.
5. Exercise real QA UI loading, success, empty, failure/retry and authenticated mutation. Verify source record ID, price, pack/quantity, selected navigation and server persistence. A visible add/login button is not an executed action.
6. Preserve raw native test results. Bind clientContract execution to the observed response hash, current model source and exact XCTest node IDs. Parsed xcresult must show Passed. Do not fabricate receipts on Linux or infer pass from static inspection.

Return before/after failure evidence, changed files, real commands/results and unexecuted checks. Preserve memory of the reproduced cause and fix with source hashes; never store credentials or turn a remembered claim into approval.

## Dynamic behavior regression checkpoint

Read docs/DYNAMIC_BEHAVIOR.md. Policy 3 implementation and final review require a current independent behavior-review.json bound to all implementation sources and current screen/QA/Jira inputs. Run behavior_audit.py; repair empty actions and catch-path example substitutions. Review every screen for API errors/retry, authoritative prices/cart totals, real gallery selection, favourite state/persistence, navigation/mutations and safe areas. Use actual production dependencies and precise native scenario oracles; button presence alone cannot pass. Final review maps exact cases to current executed QA results. Routine fixes within approved scope do not add approval checkpoints.
