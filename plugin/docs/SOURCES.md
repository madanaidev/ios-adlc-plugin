# Implementation references

Reviewed 2026-10-06:
- Host plugin directory, manifest and installation: https://antigravity.google/docs/plugins
- Agent YAML frontmatter and tool declarations: https://antigravity.google/docs/subagents/
- Hook input/output and command contracts: https://antigravity.google/docs/hooks/
- MCP serverUrl, configuration and host authentication: https://antigravity.google/docs/mcp/
- Xcode test-results commands: https://developer.apple.com/documentation/xcode-release-notes/xcode-16_3-release-notes
- Demo project specification: https://github.com/yonaskolb/XcodeGen/blob/master/Docs/ProjectSpec.md

Host documentation includes `$schema` in its manifest example while its displayed strict schema lists only name/description properties. The local validator supports the documented manifest metadata example; a live host installation remains the compatibility acceptance check. No provider secrets or transport assumptions are embedded.

## Specialist/evaluation research — reviewed 2026-10-07

- https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents — repeated trials, outcome grading, transcript review and separate code/model/human graders.
- https://github.com/AvdLee/SwiftUI-Agent-Skill — focused SwiftUI workflows and on-demand reference organization (MIT repository).
- https://github.com/AvdLee/Swift-Concurrency-Agent-Skill — focused async/isolation/migration guidance.
- https://github.com/AvdLee/Swift-Testing-Agent-Skill — testing specialization; do not automatically migrate existing XCTest projects.
- https://developer.apple.com/documentation/accessibility/performing-accessibility-audits-for-your-app — UI accessibility acceptance in addition to visual comparisons.

Research references informed original project-specific procedures; no upstream skill code/files were vendored. Future imports must pin revisions, preserve license notices and resolve policy conflicts. Repository popularity is not evaluation evidence. Some individual GitHub file fetches were unavailable; we relied only on retrieved repository guidance and primary documentation, not guessed file contents.
