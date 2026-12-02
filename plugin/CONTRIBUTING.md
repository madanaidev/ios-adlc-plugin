# Contributing

Thanks for helping improve the iOS ADLC plugin.

## Development setup

```bash
cd plugin
python3 -m venv ../.venv
../.venv/bin/pip install -r requirements.txt
```

## Before opening a pull request

Run every validator and the full regression suite from the `plugin/` folder:

```bash
../.venv/bin/python scripts/validate_plugin.py
../.venv/bin/python scripts/validate_artifacts.py
../.venv/bin/python -m unittest discover -s tests -p 'test_*.py'
```

CI runs the same checks plus candidate packaging on every push and pull request.

## Guidelines

- Keep external writes (Jira, GitHub, anything outside the run directory) approval-gated and journaled.
- New lifecycle artifacts need a JSON Schema in `schemas/` plus a valid example.
- Skills live in `skills/<name>/SKILL.md`; the folder name must match the `name` frontmatter.
- Agents in `agents/` must declare `subagent: true` and only documented local tools.
- Keep project-specific names, assets and decisions out of the reusable plugin.
- Add a `CHANGELOG.md` entry and bump `VERSION` for user-visible changes.
- Never commit secrets, customer source code or private design exports (see [SECURITY.md](SECURITY.md)).
