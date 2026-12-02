# Quality workflow (policy v2)

This release fixes missing checkpoints; it does not repair an existing generated app automatically. Never delete tickets or run history to migrate. Existing passed phases require an explicit audit and invalidation before they can be claimed as compliant. Use workflow.py for mutations. New CLI init enables quality policy. For an existing run:

```sh
.venv311/bin/python .agents/plugins/ios-adlc-plugin/scripts/workflow.py --run .ios-adlc/current quality-enable
```

## One project intake

Ask once: web/mobile/both; native iOS/Android/both, Flutter or React Native; existing frontend/backend or new project; stack/database preferences; deployment/CI provider; supported languages/themes; Jira project; repository and base branch; SMS/payment production versus explicit demo exceptions. Inspect existing conventions before recommending a stack. Do not choose an ad-hoc stack or handwrite authentication cryptography just to eliminate dependencies. Native iOS default: SwiftUI, MVVM, injected repositories/services and Keychain; agree a maintained backend framework and authentication library, managed database and migrations. These are recommendations until the user chooses.

Save project-profile.json with nonempty appType, mobileStrategy, frontendStack, backendStack, database, repository (absolute path matching run), jiraProject, deploymentTarget, architecture, decisionSource, languages and themeModes. Current runner supports appType mobile, mobileStrategy native-ios, architecture MVVM only. Other targets require new runners, not silent conversion to iOS. languages/themeModes are arrays, e.g. ["en"] and ["light","dark"]. Theme/localization expansion requires approval; do not infer extra modes from a screenshot.

## Consolidated module/flow/document approval

Before Jira writes/application coding prepare: module-plan.json, integration-scope.json, visual-criteria.json, screen-specifications.json, stack-decision.json, project-profile.json, SRS.md, srs-model.json, architecture.md, api-contracts.md, data-model.md, test-plan.json, environment-plan.json, cicd-plan.md, jira-story-details.json. Include screen-by-screen specifications; navigation/states; real API request/response/errors; data ownership/migrations; security; environment variables; accessibility; approved visual tolerances and reference provenance. Preserve questions outside approved scope; don't erase warnings to pass a gate.

Run workflow.py document-digest. Present the package and digest to the user. Only after an explicit host-observed user decision write approval-decision.json containing approved:true, documentDigest, approvedBy, decisionSource (conversation decision reference), approvedAt. Run workflow.py approve-modules --decision approval-decision.json. Material edits to the approved package invalidate approval. JSON whitespace/key ordering and setup-report refreshes do not. Use approval-status to explain changed documents. No separate approval is needed per routine phase, story, test, repair or authorized draft PR. This is a host-attested decision, not a cryptographically verified human identity; the agent must never invent the decision.

## Jira planning before coding

jira-plan.json continues to hold parent work items. jira-story-details.json is keyed by every planId and holds description, branchName (unique feature/...), scope, outOfScope, implementationNotes, dependencies (array), acceptanceCriteria (array), testSubtasks:{unit:[...],ui:[...]}. Every test case holds globally unique caseId, title, preconditions, steps and expectedResult. Include positive/negative/error cases and screen/source references. Use an explicitly approved not-applicable case where a UI test cannot meaningfully apply; don't invent coverage.

Create unit/UI test cases as Jira subtasks under their story using discovered provider issue types. Record provider-observed parentKey in each confirmed receipt, environment live, with the journal marker/target/tool/key. Store these in jira-test-receipts.json keyed by caseId. Parent receipts stay in jira-receipts.json. Duplicate-search every create. Do not mutate the approved story specification with execution receipts. Resolve actual Jira keys into branch names or record the approved mapping; update documentation/approval when its agreed branch plan changes.

## Architecture and resources

Feature folders contain separate Views/Screens, ViewModels, domain models and repositories. Views do not perform networking/storage. ViewModels inject interfaces and expose loading/empty/error states; repositories implement data ownership. Shared code includes UI components, routing, utilities and a resource layer. Do not create empty placeholder modules to claim conformance.

Use asset catalogs for colors/images, a typography abstraction with licensed font registration, String Catalogs/localization keys, locale-aware dates/numbers and accessibility. Central theme tokens implement agreed light/dark modes. Preserve Figma geometry, spacing, typography, assets and component anatomy; generic screens are not a substitute. Environment settings distinguish development/staging/production with documented names, endpoint switching, secret injection and startup validation. CI builds/tests/lints and preserves reports. Secrets never live in the app binary, repository or example config. Fixed OTP is gated server-side to test accounts and forbidden in production; simulated orders never claim paid status.

architecture-audit.json maps these exact checks to {status:"passed",rationale,files:[{path,sha256}]}: mvvm, screen-isolation, dependency-injection, shared-components, utilities, fonts, colors, localized-strings, theme-modes, environment-config, secret-exclusion, cicd. Paths refer to repository files. Hashes prove current evidence files; architectural correctness still requires substantive review, not filenames alone.

## Visual acceptance

visual-report.json contains entries covering every screen × agreed theme × agreed language. Each has screenId,theme,language,device,viewport,referenceDimensions,actualDimensions,reference/actual/diff:{path,sha256},status,reviewer,unresolvedDifferences:[]. Evidence paths are run-relative. Capture the real app at matching viewport/state/font settings. Preserve Figma reference screenshots and compare layout, colors, typography, assets, clipping and interactions. Include metrics returned by visual_compare.py in each entry. visual-criteria.json is keyed by screenId|theme|language with channelTolerance (integer 0..255) and maxMismatchFraction (0..1). Select meaningful tolerances during consolidated approval. The runtime recomputes metrics from hashed reference/actual images; dimensions must match. For modes/languages absent in Figma, use user-approved derived references; never claim those are observed Figma designs. Any unresolved differences block review. The gate verifies coverage, hashes, recomputed pixel differences and reviewer attestation. Pixel thresholds supplement substantive geometry/typography/accessibility review; they do not prove design correctness alone.

## Continuous Jira synchronization

After each story's code/tests change, update its test subtasks with actual test IDs/results, branch/commit and report reference using authenticated provider tools. Journal each update with a revision-specific source ID and jira.update authorization; verify updates by read-back. jira-sync-report.json is keyed by requirementId, with sourceFiles/testIds exactly matching manifests, branch, commit, testReport:{path,sha256}, receipt (confirmed live journal receipt). The receipt must correspond to the actual update, not a reused creation receipt. Re-run affected checks when source changes; no success claims from test source text alone. Current gate validates the reported sync evidence; it doesn't poll Jira for later external edits.

## Existing run migration

Enable policy; inspect current source and tickets; populate profile/document package; present it for approval; invalidate jira (which invalidates review/github), architecture (which invalidates implementation/tests/build/review/github) when those phases must be revalidated. Preserve receipts; reconcile existing issues rather than recreating them. Codebase discovery and documentation preparation may proceed before approval. Implementation cannot start until approved Jira parents and test subtasks pass. Review requires architecture audit, visual evidence, live Jira sync and existing Xcode/traceability checks. Do not modify an external repo or tickets without existing task authorization.

## Setup and selected stack evidence

setup-report.json maps interpreter, repository, design-input, jira, github and xcode to {status:"passed",checkedAt,tool,evidence}. Use actual read responses and local tool outputs; never insert fixture claims in a live run. Record unavailable credentials as blocked/pending, with dated evidence. Offline design and documentation can proceed; Jira checks are required at Jira, Xcode at Xcode and GitHub at delivery. Interpreter/repository must pass for all transactional phases. The report records setup checks once; refresh any invalidated connection or changed repository/toolchain.

stack-decision.json contains selected:{frontendStack,backendStack,database,architecture}, rationale, alternatives (human-readable string) and userDecisionSource. Its selected values must match project-profile.json. Record the platform selection too in profile, including unsupported targets. For unsupported choices the current runtime blocks native iOS phases; it does not implement Flutter, Android or web.

## Confirmed delivery

delivery-report.json contains repository (OWNER/REPO), branch, headCommit, baseBranch, verifiedAt, tool, prUrl, ciChecks:[{status:"passed",headCommit,url}], releaseBlockers:[...]. Read these from the published draft PR/provider CI for the exact current head. Repository/PR must match the confirmed journal receipt. Review the actual remote before push; a plugin repo is not automatically the app delivery target. A report or PR body claiming CI passed is not a provider result. This gate uses host-supplied evidence and does not independently query GitHub.

Screen implementation is now gated by the source-to-render contract before the implementation phase can pass. See [RENDER_FIDELITY.md](RENDER_FIDELITY.md). Routine fidelity repairs retain the existing consolidated approval when product decisions are unchanged.

Policy 3 adds the whole-project QA data and scenario gates described in [PROJECT_QA.md](PROJECT_QA.md). Preserve per-field provenance and per-case executed evidence in project memory; historical or mocked results cannot replace current real data.
