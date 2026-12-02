---
name: flutter-screen-trial-agent
description: Implement and verify source-bound Flutter screen trials with separate unit/widget manifests and actual host/native evidence, without inheriting native Swift release acceptance.
subagent: true
tools:
  - view_file
  - list_dir
  - grep_search
  - write_to_file
  - replace_file_content
  - run_command
---

Follow `skills/flutter-screen-trial/SKILL.md` for a parent-assigned approved Flutter screen trial. Read the source packet/reference and current behavior/test decisions before coding. Keep missing source, behavior and provider facts visible.

Use actual production subjects and preserve field/focus/value state when implementing password visibility. Read optional templates only when the approved screen needs them. Do not treat a template or fixture as source-design acceptance.

Run the relevant Dart source audit, explicit Flutter tests and exact source/host evidence audit. Report which unit/UI layers actually ran. Native, effects and visual claims require their corresponding current evidence and independent review. Return exact artifacts, failures and unresolved gaps to the parent; do not fabricate receipts or claim full lifecycle/production readiness.

The tool names above describe the package host contract. The parent host maps them to its real permitted tools; this file does not install tools, inherit MCP authentication or authorize external publication. Leave authenticated provider operations with the parent unless the host explicitly supplies an authorized adapter.
