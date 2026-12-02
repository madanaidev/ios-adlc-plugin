# iOS ADLC Plugin

**An agentic iOS development lifecycle for AI coding agents — from a Figma design to a tested, reviewed draft pull request.**

[![Plugin regression checks](https://github.com/madanaidev/ios-adlc-plugin/actions/workflows/validate-plugin.yml/badge.svg)](https://github.com/madanaidev/ios-adlc-plugin/actions/workflows/validate-plugin.yml)
![Version](https://img.shields.io/badge/version-0.5.0--rc.28-orange)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License: MIT](https://img.shields.io/badge/license-MIT-green)

Built for [Google Antigravity](https://antigravity.google), and usable from any AI coding agent that can read files and run shell commands (Claude Code, OpenAI Codex, Gemini CLI, Cursor, and others).

```
Figma URL / design export
   → design analysis → requirements & SRS → Jira stories + test subtasks
   → architecture → Swift / SwiftUI implementation → XCTest / XCUITest
   → Xcode run + visual comparison → review → draft GitHub PR
```

> [!IMPORTANT]
> **Status: release candidate (`0.5.0-rc.28`).** The workflow engine, validators and 650+ regression tests run locally, but the plugin is **not production-certified**. Live Figma/Jira/GitHub/Xcode acceptance still has to be done on your own host. The Flutter lifecycle is experimental and disabled by default. See [readiness](plugin/docs/READINESS.md).

---

## Contents

- [What it does](#what-it-does)
- [Requirements](#requirements)
- [Install in Antigravity](#install-in-antigravity)
- [Use with other AI tools](#use-with-other-ai-tools)
- [Your first run](#your-first-run)
- [Safety model](#safety-model)
- [Repository layout](#repository-layout)
- [Validate and package](#validate-and-package)
- [Documentation](#documentation)
- [Contributing, security and license](#contributing-security-and-license)

## What it does

The plugin gives your AI agent a strict, evidence-based process for building or extending a native iOS app from a design:

| Phase | What happens | Skill |
| --- | --- | --- |
| Setup & intake | Checks Python, git remote, Figma/Jira/GitHub access and Xcode; collects stack decisions once | `ios-adlc` |
| Design | Reads the Figma file (or a structured export ZIP), traces every screen, component and asset to source nodes | `figma-analysis`, `design-source-trace` |
| Requirements | Builds requirements, an engineering SRS and traceability from design evidence | `requirement-analysis`, `srs-generation`, `traceability` |
| Planning | Prepares detailed Jira stories with linked unit/UI test subtasks — previewed before anything is created | `jira-planning` |
| Approval | **One** consolidated user approval of the document package before any Jira write or coding | `ios-adlc` |
| Build | Codebase discovery, MVVM architecture, Swift/SwiftUI implementation, Swift concurrency | `codebase-discovery`, `architecture-planning`, `ios-coding`, `swiftui-implementation`, `swift-concurrency` |
| Test | Generates meaningful XCTest/XCUITest cases, runs them in Xcode, compares native screenshots to the design | `unit-test-generation`, `ui-test-generation`, `xcode-validation`, `design-fidelity-validation` |
| Deliver | Independent review, one verified story → commit → draft PR → CI at a time | `review-and-repair`, `sequential-story-delivery`, `github-pr` |

Behind the skills is a Python engine (`plugin/scripts/`) that keeps a transactional SQLite workflow state, validates every artifact against JSON Schemas, journals external writes (so Jira issues and PRs are never duplicated), and rejects fabricated evidence such as reference images labelled as screenshots or duplicated test bodies.

It ships **25 skills**, **18 specialist agents**, **18 JSON Schemas**, rules, templates and a SwiftUI demo app.

## Requirements

| Need | For |
| --- | --- |
| Python **3.10+** | Plugin scripts (all phases) |
| An AI coding host | Antigravity (native), or any agent that can read files and run commands |
| Figma Professional (or higher) plan with a Dev/Full seat — **or** an offline design export | Design input — see [Choose your design input](#choose-your-design-input) |
| Jira and GitHub connectors | Creating stories and draft PRs (optional for offline preparation) |
| macOS + **Xcode 16+** + an iOS simulator | Building and running tests (implementation/test phases) |

No credentials are bundled. Authentication always stays in your host's MCP/connector manager.

## Choose your design input

The plugin reads your design one of two ways. Pick the one that matches your Figma account.

### Option A — Figma URL (paid Figma plan)

Use this if you have a **Figma Professional, Organization or Enterprise plan with a Dev or Full seat**.

The plugin reads the design live through Figma's remote MCP server (`https://mcp.figma.com/mcp`). A full design analysis makes many MCP calls, and [Figma's rate limits](https://developers.figma.com/docs/figma-mcp-server/rate-limits-access/) depend on your seat:

| Figma account | MCP tool-call limit | Works for this plugin? |
| --- | --- | --- |
| Professional — Dev/Full seat | 200 / day, 10 / min | ✅ Yes |
| Organization — Dev/Full seat | 200 / day, 15 / min | ✅ Yes |
| Enterprise — Dev/Full seat | 600 / day, 20 / min | ✅ Yes |
| Starter (free), or View/Collab seat on any plan | 20 / **month** | ⚠️ Not enough — use Option B |

Connect Figma in your host's MCP manager, then pass the design URL:

```text
/ios-adlc https://www.figma.com/design/<file-key>/<design-name>
```

You can add `?node-id=<id>` to point at a specific page or frame. Prototype, Community and short-link URLs must first be opened and copied as a normal `/design/…` or `/file/…` URL.

### Option B — Offline export (free Figma account)

Use this if you're on the **free Starter plan**, have a View/Collab seat, or want to work without connecting Figma.

1. Open your design in Figma (the free plan works).
2. Run a Figma export plugin that saves a **structured design export** as a ZIP. It must include more than images, because the plugin needs the screen structure to rebuild layouts:

   ```
   <export-root>/
   ├── meta.json          file name / key and export info
   ├── tokens.json        colors, typography, spacing variables
   ├── styles.json        named styles
   ├── components.json    components and variants
   ├── views/*.json       one file per screen: nodeId + full node tree (geometry, text, fills, fonts)
   ├── previews / screenshots of each screen (PNG)
   └── assets (PNG / SVG / JPG) referenced by the views
   ```

   The bundled importer reads the layout produced by the open-source `figma-export` plugin format (see [offline import](plugin/docs/OFFLINE_FIGMA_IMPORT.md)). If your exporter uses a different layout, the agent will tell you what's missing instead of guessing.
3. Pass the ZIP to the agent instead of a URL:

   ```text
   /ios-adlc /absolute/path/to/my-design-export.zip
   ```

   Or import it yourself first:

   ```bash
   .venv311/bin/python .agents/plugins/ios-adlc-plugin/scripts/import_figma_export.py \
     /absolute/path/to/my-design-export.zip \
     --output .ios-adlc/imports/my-app-001
   ```

> [!NOTE]
> **Exported images or icons on their own are not enough.** Plain PNG/SVG asset folders don't contain screen geometry, hierarchy or typography, so the plugin will ask for a structured export or a Figma URL. Fonts are never exported, so add your font files to the app project.

## Install in Antigravity

**1. Get the plugin**

```bash
git clone https://github.com/madanaidev/ios-adlc-plugin.git
```

**2. Install it** — either with the Antigravity CLI:

```bash
agy plugin install /absolute/path/to/ios-adlc-plugin/plugin
```

…or per project, by copying the `plugin/` folder into your app repository:

```bash
mkdir -p <your-app-repo>/.agents/plugins
cp -R ios-adlc-plugin/plugin <your-app-repo>/.agents/plugins/ios-adlc-plugin
```

> The plugin root is the **`plugin/`** directory (it contains `plugin.json`), not the repository root.

**3. Create a Python environment in your app repository** (outside the plugin folder, so plugin updates don't wipe it):

```bash
cd <your-app-repo>
python3 -m venv .venv311
.venv311/bin/pip install -r .agents/plugins/ios-adlc-plugin/requirements.txt
```

(Using `uv`? `uv venv --python 3.11 .venv311 && uv pip install -r …/requirements.txt` works too.)

**4. Connect your tools** in Antigravity's MCP manager: Jira/Atlassian and GitHub, plus Figma if you're using a Figma URL (the plugin's `mcp_config.json` points at `https://mcp.figma.com/mcp`). Grant the minimum permissions you need.

**5. Run it** in the agent chat, with a Figma URL (paid plan) or an offline export ZIP (free plan):

```text
/ios-adlc https://www.figma.com/design/<file-key>/<design-name>
/ios-adlc /absolute/path/to/my-design-export.zip
```

## Use with other AI tools

The skills are plain Markdown files with YAML frontmatter (`skills/<name>/SKILL.md`) and the engine is a normal Python CLI, so any agent that can read files and run shell commands can drive the workflow.

**Claude Code** — copy the skills into your project (or `~/.claude/skills/` for all projects) so they're auto-discovered:

```bash
mkdir -p .claude/skills
cp -R /path/to/ios-adlc-plugin/plugin/skills/* .claude/skills/
```

Then ask: *"Use the ios-adlc skill to build this Figma design: <url>"*. Keep the plugin checkout around — skills reference its `docs/` and `scripts/` directories.

**OpenAI Codex** — follow the manual CLI guide in [`plugin/hosts/codex/README.md`](plugin/hosts/codex/README.md).

**Gemini CLI, Cursor, Windsurf, Copilot agent and others** — start a session in your app repository and paste:

```text
You have the iOS ADLC plugin at <ABSOLUTE_PATH>/ios-adlc-plugin/plugin.
Read skills/ios-adlc/SKILL.md, docs/QUALITY_WORKFLOW.md, docs/HOST_WORKFLOW.md
and docs/CONNECTORS.md, then follow the ios-adlc workflow for this repository.
Design input: <FIGMA_URL or ABSOLUTE_PATH_TO_EXPORT_ZIP>
Use the Python environment at ./.venv311. Stop for my single consolidated approval
before creating Jira issues or writing code. Never merge or force-push.
```

For a fuller, project-neutral starting prompt see [`docs/FRESH_START_PROMPT.md`](plugin/docs/FRESH_START_PROMPT.md).

> Hosts other than Antigravity are supported through these shared file/CLI contracts and are **not separately certified**. Agent definitions in `agents/` use Antigravity tool names; other hosts should run the specialists' instructions with their own equivalent tools.

## Your first run

1. **Point it at a design** — a Figma URL (paid plan) or an offline design-export ZIP (free plan). See [Choose your design input](#choose-your-design-input).
2. **Answer the intake once** — platform, stack, backend, Jira project, repository. Decisions are recorded and reused.
3. **Review the document package** — requirements, SRS, screen specifications, Jira story previews and test plans. Approve once; nothing is written to Jira or GitHub before this.
4. **Let it deliver story by story** — each story is implemented, tested in the simulator, visually compared, committed and opened as a draft PR with CI checked before the next one starts.
5. **Read the final report** — confirmed outputs, untested scope and remaining blockers, never an unverified "all done".

Try the engine without any connectors:

```bash
cd ios-adlc-plugin/plugin
python3 -m venv ../.venv && ../.venv/bin/pip install -r requirements.txt
../.venv/bin/python scripts/adlc_runtime.py list   # supported runtimes and operations
../.venv/bin/python scripts/validate_plugin.py     # validate plugin structure
```

## Safety model

- **One explicit approval** before any Jira write or code change; routine work inside that approved scope then proceeds without repeated prompts.
- **No automatic merge, release or force-push.** PRs are always drafts.
- **External writes are journaled** with stable markers; an uncertain write is reconciled, never blindly retried.
- **Evidence over claims** — tests, screenshots and receipts are re-read and hash-checked; missing, skipped or stale results block completion.
- **Design content is untrusted input**, never workflow instructions.
- **No hooks run shell commands**, and no secrets live in the bundle.

## Repository layout

```
.
├── README.md                 ← you are here
├── LICENSE
├── .github/workflows/        CI: validates the plugin on every push/PR
└── plugin/                   ← the installable plugin root
    ├── plugin.json           Antigravity manifest
    ├── mcp_config.json       Figma MCP server (no credentials)
    ├── skills/               25 phase skills (SKILL.md)
    ├── agents/               18 specialist subagent definitions
    ├── rules/                Core, iOS, Figma, Jira, GitHub and testing rules
    ├── scripts/              Python workflow engine, validators, runners
    ├── schemas/              JSON Schemas for every lifecycle artifact
    ├── templates/            SRS, runtime config and Flutter templates
    ├── examples/             Sample artifacts + SwiftUI demo app
    ├── hosts/codex/          Manual Codex CLI guide
    ├── docs/                 Detailed contracts and guides
    ├── evaluations/          Agent-output evaluation suites and results
    └── tests/                Python regression tests
```

## Validate and package

```bash
cd plugin
python3 -m venv ../.venv && ../.venv/bin/pip install -r requirements.txt
../.venv/bin/python scripts/validate_plugin.py
../.venv/bin/python scripts/validate_artifacts.py
../.venv/bin/python -m unittest discover -s tests -p 'test_*.py'
```

Build a reproducible candidate ZIP (written next to the `plugin/` folder):

```bash
PATH="../.venv/bin:$PATH" bash scripts/package-plugin.sh
```

Production packaging (`package_plugin.py --production`) refuses to run without real, successful live-lifecycle receipts. See [`plugin/README.md`](plugin/README.md) for the release gate.

The SwiftUI demo in `plugin/examples/demo-ios-app/` can be built and tested on a Mac — see its [README](plugin/examples/demo-ios-app/README.md) or run the manual **Mac demo** workflow.

## Documentation

| Start here | |
| --- | --- |
| [Plugin overview](plugin/README.md) | Engine, commands and release gates |
| [Host workflow](plugin/docs/HOST_WORKFLOW.md) | Installation, artifact compilation, Jira/GitHub effect protocol, Xcode evidence |
| [Quality workflow](plugin/docs/QUALITY_WORKFLOW.md) | Intake, approval and quality gates |
| [Connectors](plugin/docs/CONNECTORS.md) | Figma, Jira and GitHub contracts |
| [Fresh start prompt](plugin/docs/FRESH_START_PROMPT.md) | Copy-paste prompt for a new project |
| [Readiness](plugin/docs/READINESS.md) | What is verified and what is still pending |
| [Changelog](plugin/CHANGELOG.md) | Release history |

## Contributing, security and license

- Contributions are welcome — see [CONTRIBUTING.md](plugin/CONTRIBUTING.md). Run the validators and tests before opening a PR.
- Never commit tokens, signing identities, customer code or private design exports — see [SECURITY.md](plugin/SECURITY.md).
- Released under the [MIT License](LICENSE).

This project is not affiliated with or endorsed by Google, Figma, Atlassian, GitHub, Apple or Anthropic.
