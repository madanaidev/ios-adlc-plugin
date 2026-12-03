# ADLC Plugin — 0.5.0-rc.29

Build or update a mobile app from a Figma design using an AI coding agent:

**design → requirements/SRS → Jira → implementation → unit/UI tests → simulator/emulator → draft PR**

Native iOS (Swift/SwiftUI) has the full lifecycle. Android (Kotlin/Compose), Flutter and React Native are experimental runtimes. See [platform support](docs/PLATFORM_SUPPORT.md).

This folder is the installable plugin root. To install it for Antigravity, Claude Code, Codex, Cursor, Gemini CLI, OpenCode or Windsurf, run `../install.sh` (or `python3 scripts/install_hosts.py`). See the [repository README](../README.md).

> **Release candidate, not production-certified.** The engine, validators and regression tests pass locally. Live host, connector and device acceptance remain release blockers. The full Flutter, Android and React Native lifecycles are disabled; those runtimes are limited to experimental preflight and test operations. See [readiness](docs/READINESS.md) and the [changelog](CHANGELOG.md).

## How it works

- **The host AI agent** does the semantic work (design analysis, writing Swift) by following the phase skills in `skills/` and the specialist contracts in `agents/`.
- **Authenticated MCP calls** (Figma, Jira, GitHub) stay with the host. The Python tooling is not a model or an OAuth client.
- **The Python engine** in `scripts/` keeps workflow state, validates artifacts against `schemas/`, renders the SRS and Jira previews, journals external writes and runs Xcode with evidence capture.

## Quick start

From your application repository (keep the Python environment outside the replaceable plugin folder):

```bash
python3 -m venv .venv311
.venv311/bin/pip install -r .agents/plugins/ios-adlc-plugin/requirements.txt
agy plugin install <absolute-path-to-this-plugin-folder>
```

Connect Jira and GitHub (and Figma, for URL input) in the host's MCP manager, then start with either design input:

```text
/mobile-adlc https://www.figma.com/design/<file-key>/<design-name>   # paid Figma plan, Dev/Full seat
/mobile-adlc /absolute/path/to/my-design-export.zip                  # free plan: offline export
/ios-adlc    https://www.figma.com/design/<file-key>/<design-name>   # native iOS directly
```

Figma's remote MCP allows only 20 calls a month on Starter plans and View/Collab seats, which isn't enough for a full design analysis. On those accounts, export the design with a Figma export plugin and use the ZIP. See [design input options](../README.md#choose-your-design-input) and [offline import](docs/OFFLINE_FIGMA_IMPORT.md).

Xcode phases need macOS, Xcode 16+, an installed simulator and real app/test targets; Android needs a JDK, the Android SDK and the project's Gradle wrapper. See [host workflow](docs/HOST_WORKFLOW.md).

## Main commands

| Command | Purpose |
| --- | --- |
| `scripts/workflow.py` | Initialize, resume and advance the SQLite-backed phase graph (`next`, `begin`, `finish`, `approve-modules`, `effect-*`, …) |
| `scripts/install_hosts.py` | Generate skills/commands/agents/rules for Antigravity, Claude Code, Codex, Cursor, Gemini CLI, OpenCode and Windsurf |
| `scripts/adlc_runtime.py` | Runtime capabilities, preflight, design readiness, experimental Flutter operations, `android-host-tests`, `react-native-host-tests` and `junit-audit` (`list` shows all) |
| `scripts/import_figma_export.py` | Import a structured design-export ZIP into a new evidence directory |
| `scripts/prepare_srs.py` / `render_srs.py` | Compile and render the engineering SRS |
| `scripts/render_jira_stories.py` | Preview Jira story/subtask payloads before approval |
| `scripts/xcode_runner.py` | Run XCTest/XCUITest with bounded commands, logs and a unique xcresult |
| `scripts/visual_compare.py` | Compare native captures with design references |
| `scripts/release_check.py` | Production release gate |

## Validate locally

```bash
python3 scripts/validate_plugin.py
python3 scripts/validate_artifacts.py
python3 -m unittest discover -s tests -p 'test_*.py'
bash scripts/package-plugin.sh
```

Packaging creates a reproducible, versioned candidate ZIP next to this folder and excludes runtime state, caches and Git data. The Mac demo lives in [`examples/demo-ios-app/`](examples/demo-ios-app/README.md).

## Production release gate

```bash
python3 scripts/release_check.py --live-run <completed-run-directory> --out <report.json>
python3 scripts/package_plugin.py --production --live-run <completed-run-directory>
```

Without real, successful lifecycle receipts the release check exits 2 and production packaging refuses to proceed. Candidate packaging never bypasses this gate or publishes anything.

## Key guarantees

- **One consolidated approval.** Documents, module/flow plan and Jira/GitHub integration scope are approved once; material changes require renewed approval. See [agent operating contract](docs/AGENT_OPERATING_CONTRACT.md).
- **Transactional state.** Phase nonces prevent stale writers; snapshots and source/test hashes bind artifacts to validation. Never edit the SQLite database directly.
- **Write journal.** Duplicate search, scoped dispatch and service receipts for every Jira/GitHub write. Uncertain creates are reconciled, never automatically redispatched.
- **Source-to-render fidelity.** Every visible region is bound to source design nodes; native captures are compared at matching viewports. See [render fidelity](docs/RENDER_FIDELITY.md).
- **Evidence integrity.** Reference images labelled as screenshots, cloned test bodies, inflated receipts and skipped tests are rejected. See [evidence and story delivery](docs/EVIDENCE_AND_STORY_DELIVERY.md).
- **Sequential delivery.** One verified story → commit → draft PR → passing CI before the next. No force push, merge or release.

## Documentation map

| Topic | Document |
| --- | --- |
| Installation and host protocol | [HOST_WORKFLOW.md](docs/HOST_WORKFLOW.md) |
| Intake, approval and quality gates | [QUALITY_WORKFLOW.md](docs/QUALITY_WORKFLOW.md) |
| Figma / Jira / GitHub contracts | [CONNECTORS.md](docs/CONNECTORS.md) |
| Screen-specific Jira stories | [SCREEN_STORY_CONTRACT.md](docs/SCREEN_STORY_CONTRACT.md) |
| Screen implementation V-model | [SCREEN_IMPLEMENTATION_V_MODEL.md](docs/SCREEN_IMPLEMENTATION_V_MODEL.md) |
| Whole-project QA data and tests | [PROJECT_QA.md](docs/PROJECT_QA.md) |
| Dynamic behavior and image density | [DYNAMIC_BEHAVIOR.md](docs/DYNAMIC_BEHAVIOR.md) |
| Interaction contracts | [INTERACTION_CONTRACTS.md](docs/INTERACTION_CONTRACTS.md) |
| Supported design inputs | [DESIGN_INPUT_SUPPORT.md](docs/DESIGN_INPUT_SUPPORT.md), [OFFLINE_FIGMA_IMPORT.md](docs/OFFLINE_FIGMA_IMPORT.md) |
| Agent output evaluations | [AGENT_EVALUATIONS.md](docs/AGENT_EVALUATIONS.md) |
| Platform support (iOS / Android / Flutter / React Native) | [PLATFORM_SUPPORT.md](docs/PLATFORM_SUPPORT.md) |
| Runtime adapter contract | [RUNTIME_ADAPTER_CONTRACT.md](docs/RUNTIME_ADAPTER_CONTRACT.md) |
| Flutter source gates (experimental) | [FLUTTER_SOURCE_QUALITY.md](docs/FLUTTER_SOURCE_QUALITY.md) |
| Fresh project prompt | [FRESH_START_PROMPT.md](docs/FRESH_START_PROMPT.md) |
| Codex CLI entry point | [hosts/codex/README.md](hosts/codex/README.md) |
| Current readiness | [READINESS.md](docs/READINESS.md) |

## License

[MIT](LICENSE)
