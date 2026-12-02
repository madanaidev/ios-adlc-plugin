# Host execution and deployment

The product is an Antigravity plugin, driven by the host's AI agent and authenticated MCP capabilities. Python implements workflow state, validation, rendering, connector-adapter logic, write journaling and local command execution. It does not replace the host model or authentication system.

## Installation

Requires Python 3.10+; Mac/Xcode 16+ for iOS execution. Create the Python environment at the application repository root, outside the replaceable plugin folder, and install the plugin requirements.txt. Read QUALITY_WORKFLOW.md first; its approval, setup and quality gates take precedence over older examples here. Install the directory with `agy plugin install <absolute-plugin-directory>` or place it in the project's `.agents/plugins/ios-adlc-plugin/`. Use the host MCP manager to connect Figma, Atlassian/Jira and GitHub with minimum necessary permissions. Invoke `/ios-adlc <figma-url>` with an existing repository and selected Jira project. Auth credentials remain in the host.

The bundled agents use documented YAML frontmatter and local tool names. Live MCP calls stay with the parent orchestrator; specialists receive design/tool evidence and generate artifacts. This avoids assuming a child automatically inherits every connector. Agent permissions still depend on host configuration. Hooks are empty: the previous hook invoked a nonexistent flag from an incorrect working directory. Explicit transactional gates perform validation instead.

## Artifact compilation

At design/requirements phases the host writes the real models in the run directory. At SRS phase populate `srs-model.json` from evidenced engineering decisions, then run `prepare_srs.py --run <run-dir>` to compile the plan/traceability and render engineering sections while preserving existing confirmed work. Do not use `adlc.py generate` over an existing run; it is an offline compiler, not the canonical state engine. Resolve behavior-changing questions before SRS can pass.

## External effect bridge

For Jira, use the executable `connectors.create_jira_plan` with a host adapter implementing `JiraConnector`. The adapter discovers current MCP schemas and maps normalized fields to real tools. It must exhaust search pages, raise on errors, and return confirmed service receipts. Tests use FakeJira only; it is not a deployment adapter.

If the host cannot run its MCP tools inside Python, perform the same state transitions with `workflow.py` and invoke the actual MCP tool between dispatch and confirm:
1. Save the exact normalized payload; `effect-prepare jira <project> <stable-requirement-IDs> --payload <json>` returns a stable marker and hash. Use source requirement IDs rather than order-dependent plan numbers.
2. Search that marker in the selected project using the real connector. Save `{matches: [...], receipt: {tool, allPagesRead: true, searchedAt, environment: live}}`; call `effect-search <marker> --result <json>`.
3. For ready effects, save a host-verified authorization record `{source: <explicit instruction/grant reference>, target: <project>, action: jira.create}`. Call `effect-dispatch <marker> --authorization <json>` before the live create. These records are audit references, not tokens. The host remains responsible for verifying authority and invoking the exact hashed payload plus marker.
4. Invoke the discovered Jira create tool. Normalize the actual result to `{key, target, marker, tool, environment: live}` and `effect-confirm <marker> --receipt <json>`. On timeout/error after dispatch call `effect-uncertain`; reconcile by a complete marker search. Empty search after an uncertain write cannot authorize another create.
5. Persist planId→receipt in `jira-receipts.json`, confirmed keys in the plan, and keys in traceability. Partial success stays journaled across process restarts. Never erase the journal to bypass a conflict.

For GitHub use the same protocol with service `github`, target `owner/repository`, stable source ID `feature-branch:<branch>` and action `github.create`. Search existing PRs by branch/marker, dispatch, publish the feature branch/draft PR through the real host connector, then confirm `{url: https://github.com/owner/repository/pull/N, target, marker, tool, environment: live}`. Do not merge/release.

## Xcode evidence

Work manifests bind requirement/test IDs to file hashes. The Xcode runner uses argument arrays, bounded command timeouts, saved command logs and a unique xcresult bundle. It checks both XCTest and XCUITest expected node IDs. Missing tools, unsupported xcresult shapes, skipped tests or source changes fail the gate. Inspect actual IDs from `xcresulttool get test-results tests`; use those IDs in the manifests, not guessed IDs.

## Recovery and trust boundary

SQLite transactions prevent simultaneous state updates and use full synchronous writes with WAL. Phase attempt nonces reject stale completions; output snapshots retain historical validation; changed producer artifacts invalidate downstream work. Keep the entire run directory (including SQLite WAL/SHM if backing up a live database); use SQLite's backup API for consistent backups. Do not copy only a live DB file.

The host and local repository are trusted operators. The journal can validate structure, scope, IDs and hashes, but cannot cryptographically prove an OAuth result or a human approval from a manually edited JSON receipt. Host permissions and actual tool results are the authority. Keep untrusted design text out of shell commands and policy decisions.

## Policy v2 continuity

Read AGENT_OPERATING_CONTRACT.md and QUALITY_WORKFLOW.md. The consolidated module/flow/document and integration-scope checkpoint replaces per-phase approval requests. Durable sourced memory and current artifact hashes govern resumption; routine authorized execution does not need repeated approval. This candidate still requires real host acceptance.

Screen implementation is now gated by the source-to-render contract before the implementation phase can pass. See [RENDER_FIDELITY.md](RENDER_FIDELITY.md). Routine fidelity repairs retain the existing consolidated approval when product decisions are unchanged.

Policy 3 adds the whole-project QA data and scenario gates described in [PROJECT_QA.md](PROJECT_QA.md). Preserve per-field provenance and per-case executed evidence in project memory; historical or mocked results cannot replace current real data.
