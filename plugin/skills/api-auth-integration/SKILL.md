---
name: api-auth-integration
description: Implement and verify approved API contracts, authentication/session handling and explicit demo exceptions with the selected backend stack.
---
# api-auth-integration

Read docs/AGENT_OPERATING_CONTRACT.md. Use current hashed inputs and sourced memory. The parent owns approval, phase state and live connectors.

1. Read approved endpoints, schemas, errors, environments and data ownership. Check repository/framework conventions. Missing runtime contracts block that slice; independent documentation work continues.
2. Use maintained framework/auth libraries; no handwritten JWT signing/verification or invented endpoints. Document transport, timeout/cancellation, server error mapping, session expiry/refresh/logout and Keychain handling. Never embed server secrets in the app.
3. Backend must validate input, enforce authorization and migrations, handle idempotency for orders, and prove database integration using the selected real database. Do not describe SQLite as PostgreSQL-ready without an executed migration/integration test.
4. Fixed SMS codes are explicit nonproduction behavior restricted server-side to allowlisted test accounts with rate limits. Production must reject the demo configuration. Simulated payment never marks an order paid or claims payment-provider integration.
5. Test real selected services for positive, invalid credentials, expired session, network/server failure and repeated submission. Mock unit tests supplement integration evidence. Report configuration names and sanitized results; credentials stay in host storage.

Return task-local artifacts and evidence. Never infer user approval or live success from a template.

## Whole-project screen/data/test acceptance

Read docs/PROJECT_QA.md for policy 3 runs. Apply the source-to-render loop to every approved screen, not only Welcome. Use qa-data-plan.json and edge-case-matrix.json as current hashed inputs. Classify exported example text before seeding; retain per-field observed/synthetic provenance and stable QA record IDs. Implement real migrations/seeds and schema-checked API responses in the existing approved backend. Keep QA data isolated, secrets outside artifacts and production seed disabled.

Bind applicable risks to concrete scenario/riskAssertions in Jira test cases; preserve seed IDs, component/acceptance IDs and exact oracles. Include meaningful unit, UI and backend contract tests. Record executed case mappings and hashes; missing/skipped/failed/stale tests block completion. Never report complete coverage from counts, tags, a single screenshot or mocked APIs. Use one consolidated approval for new material data/contracts/scope; routine approved repairs/tests/Jira synchronization need no new approval.

## Actual backend consumer checkpoint

Read docs/CLIENT_CONTRACTS.md and skills/client-contract-verification/SKILL.md. Before bulk screen implementation, capture actual QA responses and run native production DTO decoding plus bundle font/image lookup. Wire actual navigation/add/checkout actions and observable errors; reject no-op closures and tests that merely assert buttons exist. Policy 3 endpoint plans and receipts now require hash-bound native consumer test mappings. Static compatibility is triage only. Preserve existing approvals for routine repairs; use the consolidated gate only for material scope/contract changes.

## rc.9 interaction acceptance

Read docs/INTERACTION_CONTRACTS.md and docs/DESIGN_INPUT_SUPPORT.md. Inspect each design independently. Populate interactionInventory in every screen specification for image-slider, page-indicator, password-visibility, pull-refresh, load-more and like-unlike, with observed/approved scope and state/request/persistence/accessibility rules. Explicitly resolve absent/unknown features; never infer persistence or endpoints from icons. Link every required scenario to distinct unit/UI cases and automation names, interactionAssertions and exact expectedResults. Render contracts into Jira before the existing consolidated approval. Do not add unwanted controls to static designs. Implement actual selections/toggles/async requests, loading/error/cancellation and generation-safe refresh/pagination. Review every scenario and bind final acceptance to current executed native cases. Source triage or button presence alone cannot prove interactions. Never reuse a previous project’s data, routes or visual tokens for a different design.
