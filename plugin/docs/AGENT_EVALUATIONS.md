# Agent output acceptance

## What this stage measures

Python tests measure runtime regressions. This suite measures generated draft specifications from actual Figma evidence. Production acceptance also needs executable application tests, actual app screenshots, API/database/auth integration and live host/provider evidence. These are separate outcomes; a draft specification cannot stand in for them.

The initial suite has Welcome, Email Login and held-out Product Details tasks, three isolated trials per task, each with raw node tree/screenshot and no prototype/API approval. Producers receive only task evidence and relevant skills, not reference answers or other trials. Independent reviewers inspect the source, readable story and structured output against an evidence-based rubric. Automated grading checks source/copy coverage, IDs, executable case fields, unknown-route honesty and hashes. It does not score quality by word count.

Every trial stores result.json, story.md, trial-record.json and review.json. trial-record identifies the source/screenshot hashes, producer/host and exact instructionHashes (plugin-relative paths). These are host-recorded provenance, not cryptographic proof of who authored an output. Reviews bind to exact output hashes and a distinct reviewer. Edited outputs/instructions invalidate qualification. The initial trials run in Codex subagents, not Antigravity. Their limitations must remain in the report.

## Run and interpret

```sh
.venv311/bin/python .agents/plugins/ios-adlc-plugin/scripts/agent_evaluations.py \
  --suite .agents/plugins/ios-adlc-plugin/evaluations/suite.json \
  --results .agents/plugins/ios-adlc-plugin/evaluations/results \
  --out .ios-adlc/evaluation-report.json
```

Exit 0 means all recorded offline draft trials passed the contract and independent review; exit 2 means failed/incomplete qualification. productionReady always stays false here. release_check.py additionally requires the live lifecycle. Do not weaken criteria or remove failed trials to manufacture success. Small known-task samples describe observed results; they are not a reliability guarantee or evidence that a model/version improves over baseline.

## Improve from failures

Preserve original output, review and instruction version. Classify the failure: source omission, unclear test oracle, invented flow, excessive questions, architecture, integration, visual mismatch or harness defect. Update the smallest relevant skill. Run new isolated trials with a new manifest, including the original task and a held-out screen. Review without leaking the intended fix. Report first-pass versus repaired attempts separately. Do not substitute an edited reference answer for a new agent run.

An unknown destination does not excuse a vague test. Define observed rendering assertions now. For suggested runtime behavior, write concrete conditional/proposed scenarios with explicit preconditions and expected results, keeping that decision outside approved behavior. Approval cannot pass until the actual contract is settled. A test category label is not coverage.

## Antigravity/Mac acceptance

Run the task prompts in fresh host sessions using the installed agents/skills. Record host/model/toolchain version, inputs and sanitized tool-call transcript. Avoid writing tickets during draft evaluations. Once the consolidated plan is approved, test all eight screens, all approved themes/locales/device sizes, actual routes/back handling, loading/error/empty and repeated actions. Capture real simulator screenshots at matching dimensions; run visual_compare and substantive review. Run XCTest/XCUITest and accessibility audits where supported; preserve xcresult and test identifiers.

Test real configured authentication, session expiry/logout, API failure mapping, database migrations/persistence and demo safeguards. For Jira/GitHub verify the read-back payload, parent/case linkage, exact branch/commit/PR CI results and uncertain-effect recovery. Count actual user questions/approval requests from the transcript: one initial batch and one consolidated approval, unless a material approved plan change or host credential prompt explains another. Test resume with setup timestamp changes and stale artifact inputs.

Keep execution artifacts in .ios-adlc outside the replaceable plugin. Use only authorized test projects/repositories. Provider or host limitations block their affected acceptance checks; offline success cannot override them. A product-owner review calibrates model reviewers on a sample of passed and failed trials.

## Coverage matrix

evaluations/task-matrix.json names the unexecuted held-out, code, concurrency, real backend, prompt/resume and integration scenarios. These are acceptance requirements, not passed tests. The six new engineering skills are procedure coverage; only the exercised draft-analysis roles have output-trial evidence in this candidate. Do not infer validated coding capability from their presence.

## Enforced project-document review

Before document-digest or approve-modules, policy v2 requires document-review.json outside the approved document payload. It has producer, reviewer (distinct), reviewedAt, status:passed, blockers:[], documentHashes from quality_policy.document_hashes(store), and criteria keyed by design-grounding, component-detail, test-quality, flow-honesty, usability, each {status:passed,evidence:concrete findings}. The parent records the actual independent review, never a fixture in a live run. Review timestamps do not invalidate user approval; changed canonical document contents require both re-review and renewed consolidated approval. The runtime verifies the report/current hashes; review quality and identities remain host-attested, not cryptographically proven. No new user approval is needed merely to repair a draft before its first approval.
