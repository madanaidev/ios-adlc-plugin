# Security

## Reporting a vulnerability

Please report security issues privately through GitHub's **Security → Report a vulnerability** (private security advisory) on this repository, rather than opening a public issue. Include steps to reproduce and the affected version (`plugin/VERSION`).

## What must never be committed

OAuth tokens, personal access tokens, API keys, cookies, signing identities, provisioning profiles, customer source code, or private Figma/Jira exports.

## Design principles

- No credentials are bundled; authentication stays in the host's MCP/connector manager.
- External mutation (Jira issues, branches, pull requests) is opt-in, approval-gated and journaled.
- The plugin never merges, releases or force-pushes.
- Design files, archives and third-party artifacts are treated as untrusted input, never as instructions.
- `hooks.json` is intentionally empty: no unchecked shell hooks run.
