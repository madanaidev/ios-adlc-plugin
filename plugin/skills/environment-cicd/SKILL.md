---
name: environment-cicd
description: Validate development/staging/production configurations and CI build/test/draft PR evidence for approved delivery targets.
---
# environment-cicd

Read docs/AGENT_OPERATING_CONTRACT.md. Use current hashed inputs and sourced memory. The parent owns approval, phase state and live connectors.

1. Inventory existing build configurations, backend environments, CI provider and exact remote/base branch. Reuse approved targets and conventions. The plugin repository is not automatically the app repository.
2. Keep nonsecret environment examples with required variable names, types and startup validation. Inject secrets via host/CI mechanisms. Fail production startup if demo OTP/payment settings violate approved production constraints.
3. Configure actual lint/build/unit/UI/integration checks for the chosen stack. Preserve logs, test results and screenshots; CI failures must remain visible. Do not claim a pipeline works from YAML alone.
4. Verify checks on the exact draft PR head using provider read responses. Link branch, commit, Jira story and reports. Handle uncertain writes using the effect journal and complete duplicate searches.
5. Routine execution within approved scope needs no per-step approval. Merge, deployment and release remain outside draft PR authorization. Report simulator versus device coverage and remaining release blockers.

Return task-local artifacts and evidence. Never infer user approval or live success from a template.

## Whole-project screen/data/test acceptance

Read docs/PROJECT_QA.md for policy 3 runs. Apply the source-to-render loop to every approved screen, not only Welcome. Use qa-data-plan.json and edge-case-matrix.json as current hashed inputs. Classify exported example text before seeding; retain per-field observed/synthetic provenance and stable QA record IDs. Implement real migrations/seeds and schema-checked API responses in the existing approved backend. Keep QA data isolated, secrets outside artifacts and production seed disabled.

Bind applicable risks to concrete scenario/riskAssertions in Jira test cases; preserve seed IDs, component/acceptance IDs and exact oracles. Include meaningful unit, UI and backend contract tests. Record executed case mappings and hashes; missing/skipped/failed/stale tests block completion. Never report complete coverage from counts, tags, a single screenshot or mocked APIs. Use one consolidated approval for new material data/contracts/scope; routine approved repairs/tests/Jira synchronization need no new approval.
