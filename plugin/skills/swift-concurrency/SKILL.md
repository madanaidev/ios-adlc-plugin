---
name: swift-concurrency
description: Review async Swift networking, cancellation, actor isolation and stale-result handling without changing the approved stack.
---
# swift-concurrency

Read docs/AGENT_OPERATING_CONTRACT.md. Use current hashed inputs and sourced memory. The parent owns approval, phase state and live connectors.

1. Identify every async task, owner, shared mutable state and UI mutation. Establish isolation from actual compiler settings and deployment target; do not guess Swift language mode.
2. UI observable state belongs on the appropriate main actor. Cross-actor values need deliberate Sendable semantics; do not silence diagnostics with unchecked conformance or unsafe isolation without a reviewed rationale.
3. Use structured tasks where possible. Define cancellation when a screen exits or a newer request replaces it. Distinguish cancellation from user-visible failure. Prevent older responses overwriting newer searches/session state; test controlled out-of-order completion.
4. Avoid blocking async executors, unnecessary detached tasks and weak-self patterns that drop required results. Define retry only for approved idempotent requests; an uncertain order submission requires reconciliation.
5. Test cancellation, rapid repeated actions, stale success/error responses and isolation. Report executed compiler/tests separately from reasoning. Do not add a new concurrency architecture solely to remove a warning.

Return task-local artifacts and evidence. Never infer user approval or live success from a template.
