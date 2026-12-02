# Native and host coupling inventory — rc.12

This inventory defines the refactor boundary. A row marked pending prevents claiming full Flutter lifecycle support.

| Area | Current implementation | rc.12 boundary / remaining task |
| --- | --- | --- |
| Runtime selection | `quality_policy.profile` | Delegates runtime/profile policy to `runtime_contract`; unknown or experimental runtime fails closed |
| Native test source gate | `run_store.check_outputs`, `run_store.gate` | Routed through runtime adapter to unchanged Swift validator |
| Build acceptance | `run_store.gate('xcode')` | Extracted into `native_build_gate`; native receipt semantics preserved |
| Phase DAG/output names | `run_store.DEPENDENCIES`, `OUTPUTS`, run schema | Pending versioned `build-tests`/target matrix migration; do not rename existing SQLite phases silently |
| Build/test execution | `xcode_runner`, `native_receipt` | Native helpers retained; Flutter host runner added experimentally; real Flutter build/device aggregation pending |
| Semantic test review | `test_source_quality`, `test_quality_review` | Swift method/body/oracle parsing remains native; Dart-aware review pending |
| Sequential stories | `story_lifecycle.verify` | Native receipt/evidence paths remain coupled; target-independent story evidence interface pending |
| QA consumer execution | `project_qa` | Native `xcodebuild`/xcresult requirements remain; Flutter QA consumer adapter pending |
| Resources | `stage_design_resources` | Xcode asset/string catalogs remain native; Flutter pubspec/fonts/assets staging pending |
| Visual evidence | `fidelity_contract`, `capture_simulator`, `capture_registry` | Native captures/runtime bindings remain; Flutter device capture and lookup verification pending |
| Runtime behavior audit | `behavior_audit` | Swift source patterns remain native; Dart-specific triage plus actual interaction tests pending |
| Host package | `plugin.json`, `agents`, `mcp_config.json` | Antigravity-oriented candidate definitions retained; Codex manual CLI guide added; certified host packages pending |
| Host context | `agent_context`, `screen_work_contract`, operational skills | Existing native references retained; runtime-specific instructions/context generation pending |
| Release qualification | `release_check` | Native live acceptance still required; Flutter matrix qualification pending; no production claim |

Shared components retained: design import/blueprint, requirements, SRS, document digest/approval, external-effect journal, source traceability and connector normalization. Their runtime-specific consumers must still be audited when Flutter gates are enabled.

## Architecture decisions

- One core workflow/state/journal implementation; host packaging does not fork acceptance logic.
- One explicit runtime registry. Never infer the runtime from a source filename or silently convert a project.
- Preserve old native run semantics first. Introduce a new versioned workflow only with migration tests and explicit compatibility policy.
- Native receipts and experimental Flutter host receipts remain distinct. Normalization never erases platform/test-scope identity.
- A skill, declared reviewer name, local receipt or hash is not independent execution proof. Live qualification requires actual host/worker/provider evidence.
- Reference applications, their assets and app-specific decisions stay outside the reusable engine.
