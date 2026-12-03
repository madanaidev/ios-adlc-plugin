# ADLC Plugin — Figma to tested mobile app

**An agentic app development lifecycle for AI coding agents: turn a Figma design into a tested, reviewed draft pull request for iOS, Android, Flutter or React Native.**

[![Plugin regression checks](https://github.com/madanaidev/ios-adlc-plugin/actions/workflows/validate-plugin.yml/badge.svg)](https://github.com/madanaidev/ios-adlc-plugin/actions/workflows/validate-plugin.yml)
![Version](https://img.shields.io/badge/version-0.5.0--rc.29-orange)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License: MIT](https://img.shields.io/badge/license-MIT-green)

Works with **Antigravity · Claude Code · OpenAI Codex · Cursor · Gemini CLI · OpenCode · Windsurf**, and any agent that can read files and run commands.

<p align="center">
  <img src="docs/images/field-folk-screens.png" alt="Field &amp; Folk example app: welcome, login and product detail screens" width="900">
</p>
<p align="center"><sub>Example input: three screens from the <a href="https://www.figma.com/design/zYlNRAJWYf8ePZ8Ot6CREh/Field-Folk-App?node-id=0-1">Field &amp; Folk Figma design</a>, used in the plugin's own evaluations.</sub></p>

```
Figma URL or design export
   → design analysis → requirements & SRS → Jira stories + test subtasks
   → architecture → implementation (Swift · Kotlin · Dart · TypeScript)
   → unit + UI tests → simulator/emulator run + visual comparison
   → review → draft GitHub PR
```

> [!IMPORTANT]
> **Status: release candidate (`0.5.0-rc.29`), not production-certified.** Native iOS has the full enabled lifecycle. Android, Flutter and React Native are **experimental**: their preflight and test gates work, but the full story lifecycle is not yet enabled for them. 670+ regression tests pass locally; live Figma/Jira/GitHub/device acceptance still has to be done on your own setup. See [platform support](plugin/docs/PLATFORM_SUPPORT.md) and [readiness](plugin/docs/READINESS.md).

---

## Contents

- [Example: Field & Folk](#example-field--folk)
- [Supported platforms](#supported-platforms)
- [Supported AI tools](#supported-ai-tools)
- [Quick start](#quick-start)
- [Choose your design input](#choose-your-design-input)
- [What it does](#what-it-does)
- [Requirements](#requirements)
- [Safety model](#safety-model)
- [Repository layout](#repository-layout)
- [Validate and package](#validate-and-package)
- [Documentation](#documentation)
- [Contributing, security and license](#contributing-security-and-license)

## Example: Field & Folk

The screens above come from **Field & Folk**, a farm-to-table grocery app design used to test this plugin. For each screen, the agent:

1. **Traces the design.** It binds every region to its Figma source node: the full-bleed hero photo, the serif headline, the email/phone segmented control, the password eye toggle, the image slider with page dots, the size selector, the quantity stepper and the nutrition card.
2. **Writes the requirements.** It produces requirements and an SRS with acceptance criteria per component, for example: "Log in stays disabled until the email is valid", "Selecting 1 kg updates the price to $9.00", "The eye icon toggles password visibility without losing focus".
3. **Plans the work.** It previews Jira stories, each with linked unit and UI test subtasks.
4. **Builds and tests.** After your single approval, it implements the screen, runs the tests on a simulator, captures the running app and compares it with the design at the same viewport. Then it opens a draft PR.

Open the design: [Field & Folk in Figma](https://www.figma.com/design/zYlNRAJWYf8ePZ8Ot6CREh/Field-Folk-App?node-id=0-1).

## Supported platforms

| Platform | Stack | Status | Test gate |
| --- | --- | --- | --- |
| **iOS (native)** | Swift, SwiftUI, MVVM | ✅ Full lifecycle | XCTest + XCUITest from `.xcresult` |
| **Android (native)** | Kotlin, Jetpack Compose, MVVM | 🧪 Experimental | Gradle unit/instrumented tests via JUnit XML |
| **Flutter** | Dart (iOS + Android) | 🧪 Experimental | `flutter test --machine`, iOS simulator integration tests |
| **React Native** | TypeScript (bare or Expo) | 🧪 Experimental | Jest `--json`; Detox/Maestro JUnit audit |

Use `/mobile-adlc` to pick the platform, or `/ios-adlc` for native iOS directly. Details and commands for each platform are in [PLATFORM_SUPPORT.md](plugin/docs/PLATFORM_SUPPORT.md).

## Supported AI tools

One installer generates each tool's native files from the plugin's single set of skills:

| Tool | Installed into your project | Global (`--global`) | Start it with |
| --- | --- | --- | --- |
| **Antigravity** | `.agent/skills`, `.agent/workflows`, `.agent/rules` (or `agy plugin install`) | — | `/mobile-adlc` |
| **Claude Code** | `.claude/skills`, `.claude/agents`, `.claude/commands` | `~/.claude/…` | `/mobile-adlc` |
| **OpenAI Codex** | `.codex/skills`, `AGENTS.md` | `~/.codex/skills`, `~/.codex/prompts` | `$mobile-adlc` skill or `/prompts:mobile-adlc` (global) |
| **Cursor** | `.cursor/rules`, `.cursor/commands`, `AGENTS.md` | — | `/mobile-adlc` |
| **Gemini CLI** | `.gemini/commands`, `GEMINI.md` | `~/.gemini/commands` | `/mobile-adlc` |
| **OpenCode** | `.opencode/skill`, `.opencode/agent`, `.opencode/command`, `AGENTS.md` | `~/.config/opencode/…` | `/mobile-adlc` |
| **Windsurf** | `.windsurf/workflows`, `.windsurf/rules` | — | `/mobile-adlc` |

In project mode the installer also copies the plugin engine to `.agents/plugins/ios-adlc-plugin/`, so the generated files work for everyone who clones your app repo.

> [!NOTE]
> Every tool reads the same skills and scripts. The workflow is developed and validated on Antigravity; the other tools use generated adapters and are **not separately certified**.

## Quick start

**1. Get the plugin**

```bash
git clone https://github.com/madanaidev/ios-adlc-plugin.git
```

**2. Install it into your app for your AI tool(s)**

```bash
cd ios-adlc-plugin
./install.sh --host all --project /path/to/your-app          # every supported tool
./install.sh --host claude --host cursor --project /path/to/your-app   # just some
./install.sh --host claude --global                           # for all your projects
```

Use `--dry-run` to preview the files first. The installer never overwrites a file it didn't create unless you pass `--force`. Content you already have in `AGENTS.md` or `GEMINI.md` is kept; the plugin adds its own marked section.

<details>
<summary>Antigravity plugin install (alternative)</summary>

```bash
agy plugin install /absolute/path/to/ios-adlc-plugin/plugin
```

The plugin root is the **`plugin/`** folder (it contains `plugin.json`), not the repository root.
</details>

**3. Create the Python environment in your app** (outside the plugin folder, so plugin updates don't wipe it):

```bash
cd /path/to/your-app
python3 -m venv .venv311
.venv311/bin/pip install -r .agents/plugins/ios-adlc-plugin/requirements.txt
```

**4. Connect your tools** in your AI tool's MCP settings: Jira/Atlassian and GitHub, plus Figma if you'll use a Figma URL (`https://mcp.figma.com/mcp`). Grant the minimum permissions you need.

**5. Run it**

```text
/mobile-adlc https://www.figma.com/design/<file-key>/<design-name>
/mobile-adlc /absolute/path/to/my-design-export.zip
/ios-adlc   https://www.figma.com/design/<file-key>/<design-name>      # native iOS directly
```

Then:
1. Answer the intake once: platform, stack, backend, Jira project and repository.
2. Review the document package and approve it once.
3. The agent delivers story by story, each ending in a draft PR.

## Choose your design input

### Option A: Figma URL (paid Figma plan)

Use this if you have a **Figma Professional, Organization or Enterprise plan with a Dev or Full seat**. The plugin reads the design live through Figma's remote MCP server. A full analysis makes many calls, and [Figma's rate limits](https://developers.figma.com/docs/figma-mcp-server/rate-limits-access/) depend on your seat:

| Figma account | MCP tool-call limit | Enough for this plugin? |
| --- | --- | --- |
| Professional, Dev/Full seat | 200 / day, 10 / min | ✅ Yes |
| Organization, Dev/Full seat | 200 / day, 15 / min | ✅ Yes |
| Enterprise, Dev/Full seat | 600 / day, 20 / min | ✅ Yes |
| Starter (free), or View/Collab seat on any plan | 20 / **month** | ⚠️ No, so use Option B |

Add `?node-id=<id>` to target one page or frame. Prototype, Community and short links must be opened first and copied as a normal `/design/…` or `/file/…` URL.

### Option B: Offline export (free Figma account)

Use this on the **free Starter plan**, a View/Collab seat, or to work without connecting Figma.

1. Open the design in Figma (the free plan works).
2. Run a Figma export plugin that saves a **structured design export** ZIP. It needs the screen structure, not just images:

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

   The importer reads the `figma-export` layout ([offline import guide](plugin/docs/OFFLINE_FIGMA_IMPORT.md)). If your exporter uses a different layout, the agent tells you what's missing instead of guessing.
3. Pass the ZIP instead of a URL: `/mobile-adlc /absolute/path/to/my-design-export.zip`

> [!NOTE]
> **Images or icons alone are not enough.** Plain asset folders have no screen geometry, hierarchy or typography. Fonts are never exported, so add your font files to the app project.

## What it does

| Phase | What happens | Skills |
| --- | --- | --- |
| Setup & intake | Checks Python, git remote, Figma/Jira/GitHub access and build tools; collects stack decisions once | `mobile-adlc`, `ios-adlc` |
| Design | Reads the Figma file or export ZIP, traces every screen, component and asset to source nodes | `figma-analysis`, `design-source-trace` |
| Requirements | Requirements, engineering SRS and traceability from design evidence | `requirement-analysis`, `srs-generation`, `traceability` |
| Planning | Detailed Jira stories with linked unit/UI test subtasks, previewed before anything is created | `jira-planning` |
| Approval | **One** consolidated user approval before any Jira write or code change | `ios-adlc` |
| Build | Architecture and implementation for the chosen platform | `architecture-planning`, `ios-coding`, `swiftui-implementation`, `android-compose-implementation`, `react-native-implementation`, `flutter-screen-trial` |
| Test | Meaningful unit/UI tests, executed and re-read from real reports; native screenshots compared with the design | `unit-test-generation`, `ui-test-generation`, `xcode-validation`, `design-fidelity-validation` |
| Deliver | Independent review; one verified story → commit → draft PR → CI at a time | `review-and-repair`, `sequential-story-delivery`, `github-pr` |

Behind the skills is a Python engine (`plugin/scripts/`) that:
- keeps a transactional SQLite workflow state;
- validates every artifact against JSON Schemas;
- journals external writes, so Jira issues and PRs are never duplicated;
- rejects fabricated evidence, such as reference images labelled as screenshots, duplicated test bodies or skipped tests.

It ships **28 skills**, **20 specialist agents** and **19 JSON Schemas**, plus rules, templates and a SwiftUI demo app.

## Requirements

| Need | For |
| --- | --- |
| Python **3.10+** | Plugin scripts and the installer |
| An AI coding tool | Any tool from [the list above](#supported-ai-tools) |
| Figma paid Dev/Full seat, **or** an offline design export | Design input. See [Choose your design input](#choose-your-design-input) |
| Jira and GitHub connectors | Creating stories and draft PRs (optional for offline preparation) |
| iOS: macOS + Xcode 16+ + simulator | Native iOS, plus Flutter and React Native iOS builds |
| Android: JDK 17+, Android SDK, emulator/device | Native Android, plus Flutter and React Native Android builds |
| Flutter SDK / Node.js + project dependencies | Flutter / React Native |

No credentials are bundled. Authentication always stays in your tool's MCP/connector settings.

## Safety model

- **One explicit approval** before any Jira write or code change. Routine work inside that approved scope then proceeds without repeated prompts.
- **No automatic merge, release or force-push.** PRs are always drafts.
- **External writes are journaled** with stable markers. An uncertain write is reconciled, never blindly retried.
- **Evidence over claims.** Tests, screenshots and receipts are re-read and hash-checked; missing, skipped or stale results block completion. One platform's results never count for another.
- **Design content is untrusted input**, never workflow instructions.
- **No hooks run shell commands**, and no secrets live in the bundle.

## Repository layout

```
.
├── README.md
├── install.sh                ← multi-tool installer
├── docs/images/              README images
├── .github/workflows/        CI: validates the plugin on every push/PR
└── plugin/                   ← the plugin root (Antigravity manifest + engine)
    ├── plugin.json           Antigravity manifest
    ├── mcp_config.json       Figma MCP server (no credentials)
    ├── skills/               28 skills (SKILL.md), including mobile-adlc and ios-adlc
    ├── agents/               20 specialist subagent definitions
    ├── rules/                Core, iOS, Figma, Jira, GitHub and testing rules
    ├── scripts/              Workflow engine, platform adapters, installer, validators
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
../.venv/bin/python scripts/adlc_runtime.py list      # runtimes and their status
```

Build a reproducible candidate ZIP (written next to the `plugin/` folder):

```bash
PATH="../.venv/bin:$PATH" bash scripts/package-plugin.sh
```

Production packaging (`package_plugin.py --production`) refuses to run without real, successful live-lifecycle receipts. See [`plugin/README.md`](plugin/README.md).

## Documentation

| Start here | |
| --- | --- |
| [Plugin overview](plugin/README.md) | Engine, commands and release gates |
| [Platform support](plugin/docs/PLATFORM_SUPPORT.md) | iOS, Android, Flutter, React Native: status and commands |
| [Host workflow](plugin/docs/HOST_WORKFLOW.md) | Installation, artifact compilation, Jira/GitHub effect protocol, Xcode evidence |
| [Quality workflow](plugin/docs/QUALITY_WORKFLOW.md) | Intake, approval and quality gates |
| [Connectors](plugin/docs/CONNECTORS.md) | Figma, Jira and GitHub contracts |
| [Offline Figma import](plugin/docs/OFFLINE_FIGMA_IMPORT.md) | Free-plan design export workflow |
| [Fresh start prompt](plugin/docs/FRESH_START_PROMPT.md) | Copy-paste prompt for a new project |
| [Readiness](plugin/docs/READINESS.md) | What is verified and what is still pending |
| [Changelog](plugin/CHANGELOG.md) | Release history |

## Contributing, security and license

- Contributions are welcome; see [CONTRIBUTING.md](plugin/CONTRIBUTING.md). Run the validators and tests before opening a PR.
- Never commit tokens, signing identities, customer code or private design exports; see [SECURITY.md](plugin/SECURITY.md).
- Released under the [MIT License](LICENSE).

This project is not affiliated with or endorsed by Google, Figma, Atlassian, GitHub, Apple, Anthropic, OpenAI, Cursor, Codeium or Meta.
