---
name: systematic-debugging
description: Reproduce and isolate app, API, build or test failures; repair causes and verify regressions within approved scope.
---
# systematic-debugging

Read docs/AGENT_OPERATING_CONTRACT.md. Use current hashed inputs and sourced memory. The parent owns approval, phase state and live connectors.

1. Capture failing command, exit code, environment and minimal reproduction with sanitized logs. If failure cannot be reproduced, report evidence and uncertainty rather than a speculative fix.
2. Form a small hypothesis supported by stack trace/runtime state. Inspect the producing layer and compare expected contract to actual values. Separate host/toolchain/auth setup failures from product failures.
3. Change one causal slice while preserving user edits. Never disable assertions, rewrite expected output, weaken visual thresholds or substitute mocks for real integration to obtain green results.
4. Add a regression check when it demonstrates the original meaningful failure. Run affected tests and required compile checks. Expand validation when new failures or shared contract changes justify it.
5. Return before/after evidence, changed paths, linked story/case IDs and remaining failures. Routine repairs require no new approval; changes to product behavior, stack, contracts or execution targets go through the parent approval checkpoint.

Return task-local artifacts and evidence. Never infer user approval or live success from a template.

## Actual backend consumer checkpoint

Read docs/CLIENT_CONTRACTS.md and skills/client-contract-verification/SKILL.md. Before bulk screen implementation, capture actual QA responses and run native production DTO decoding plus bundle font/image lookup. Wire actual navigation/add/checkout actions and observable errors; reject no-op closures and tests that merely assert buttons exist. Policy 3 endpoint plans and receipts now require hash-bound native consumer test mappings. Static compatibility is triage only. Preserve existing approvals for routine repairs; use the consolidated gate only for material scope/contract changes.
