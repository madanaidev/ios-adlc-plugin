# Production acceptance status — 0.5.0-rc.29

The package is a locally tested candidate. Production acceptance is blocked. Full Flutter story workflow is disabled because its build/source/consumer/story gates are not yet integrated into a versioned platform-neutral lifecycle. Native gates must not be reused to claim Flutter acceptance. See LOCAL_VALIDATION.json for this revision's checks, and RUNTIME_ADAPTER_CONTRACT.md for the implementation boundary.

## Current implementation and evidence

| Area | Available | Remaining qualification |
| --- | --- | --- |
| Design input | Structured export importer, source/reference hashes, URL scope warnings; bounded paths, trees and archive sizes | Authenticated live Figma input and another independently reviewed design; assets without structure cannot specify behavior |
| Requirements/SRS | Criterion/screen obligations, synchronized proposed case references, missing-decision and source coverage audits | Actual authored assertions, source bindings, effects and independent semantic review |
| Interaction features | Slider, indicator, password visibility, refresh, pagination and like/unlike contracts with failure/boundary scenarios | Current per-screen implementation and executed case mappings; contract fixtures are not product feature acceptance |
| Flutter host execution | Dart source/layer/identity checks, exact source-manifest/host-execution binding, locked explicit tests, JSON event parser, source-bound receipts and portable evidence | Adequate actual product tests and independent assertion review |
| Flutter iOS execution | Explicit booted simulator, actual framework case results, capture plans and hash checks | Current source run, cold relaunch, effects/permissions, all requirement mappings and independent review |
| Flutter visuals | Registered capture/source-node diagnostics and scroll reference planning | Reviewed viewport/state references; actual layout repair and review; thresholds do not grant approval |
| Android (Flutter target) | Declared target and environment preflight | Build/device execution and lifecycle integration |
| Native Android runtime | Preflight, Gradle unit/instrumented test runner with fresh JUnit XML audit, source-bound receipts (offline-tested with simulated Gradle) | Real Gradle/emulator trials, capture registration, visual comparison and story-lifecycle integration |
| React Native runtime | Preflight, Jest JSON test runner, external JUnit (Detox/Maestro) consistency audit (offline-tested with simulated Jest) | Real Jest/device trials, capture registration, visual comparison and story-lifecycle integration |
| Sequential delivery | Existing native story state/effect journal and local Flutter story previews | Flutter story gates and real Jira/search/reconcile/branch/commit/draft-PR/CI qualification |
| Hosts | Shared CLI/artifact contracts, Antigravity package metadata, generated adapters for Antigravity, Claude Code, Codex, Cursor, Gemini CLI, OpenCode and Windsurf (`install_hosts.py`) | Actual installation/invocation and authenticated connector mapping for each supported host; Claude/other hosts are contracts, not certified deployments |
| Packaging | Reproducible ZIP; explicit runtime-scoped fail-closed production checks | Every selected runtime must have an enabled workflow and matching real lifecycle evidence |

Historical actual Mac trials include generic Flutter simulator cases and an eight-screen reference trial (43 host cases, four native scenarios, 18 captures). They do not certify the current checkout: a temporary source tree used by the older reference trial is absent. Portable archival now preserves exact receipt sources for future trials. Read the per-trial reports for provenance rather than converting old numbers into current coverage.

The reference visual trial compared three compatible walkthrough frames and blocked five tall frames for missing viewport/scroll-state references. It found real visual diagnostics. The latest obligation graph contains 37 obligations and 148 draft cases, with 570 missing authoring decisions. These are pending specification/mapping work, not passing tests or 570 independent product bugs.

## Release scope

`release_check.py` and `package_plugin.py --production` default to all advertised runtimes. `--runtime native-ios` or `--runtime flutter` selects an explicit scope. A live run qualifies only its own runtime; a native lifecycle cannot satisfy Flutter. The current checker rejects a multi-runtime release backed by only one live run. Separate complete runtime qualifications and a future reviewed aggregation mechanism are needed before a combined release can pass.

Production packaging stays blocked when a selected workflow is disabled, real gates are missing, local checks fail or current live rendering/host invocation is not qualified. The release checker never derives production status from version strings, archive existence, generated plans, host names or the number of passing unit tests.

The trusted host operator must preserve original authenticated service results and current hashes. Local JSON/hashes are consistency evidence, not cryptographic provider or CI attestation. No live Jira/GitHub write is performed by a local preview export.

## Execution cleanup boundary

Flutter host/native commands start in a dedicated POSIX session. Timeout and interruption terminate that owned process group and then kill remaining members, including descendants that ignore termination after the leader exits. Logs remain available and no success receipt is generated for failed commands. Commands and SDK/device probes use explicit arguments, no shell, and closed stdin. Probes use temporary files with at most 1 MiB per stream read into memory; oversized output fails with code 125. Log disk usage is not bounded by this read limit. Detached descendants, simulator applications and external build services are outside this process-group boundary. Windows fallback terminates only the direct child; Windows process-tree qualification is pending.

## Required completion sequence

1. Author/reconcile the current requirements, source bindings, test details and effect scopes; resolve behavior-changing uncertainty against real evidence or confirmed user decisions.
2. Integrate Flutter-specific source/test/build/QA/story gates into a versioned lifecycle, preserving old native runs and rejecting incompatible receipts.
3. Execute current product and alternate-design trials, preserve exact sources, verify effects and review all screen/state references independently.
4. Install/invoke in each claimed host, connect actual Figma/Jira/GitHub tools, and exercise sequential story delivery with confirmed service and CI receipts.
5. Re-run production release checks for the explicitly qualified runtime scope. Missing evidence is blocked, never waived to obtain a release label.
