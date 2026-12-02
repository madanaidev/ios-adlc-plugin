# Executable tests, not passing labels

The supplied unit source has 94 test methods: 93 contain unconditional passing assertions. Its remaining email-login-named case decodes a product payload, so passing that case is not email-login coverage. The supplied UI source has 104 methods with unconditional passing assertions and never constructs or launches XCUIApplication. These files are rejected by rc.6. Reports preserve the observations under evaluations/placeholder-regression. Markdown HTML spaces were decoded only for auditing the attachment; actual source must be valid Swift.

## Mandatory source check

Run test_source_quality.py --source <real .swift> --kind unit-tests|ui-tests --out <report.json>. The workflow unit/UI gate and xcode_runner also invoke it; historical passed test outputs are rechecked on resumption. It rejects unconditional assertions, simple local constants, constant/self comparisons, absent assertions, missing manifest methods, explicit skips, non-Swift sources and UI files without app creation/launch. Comment/string masking prevents a fake assertion in explanatory text from counting as code. Current test hashes are checked.

This is conservative textual inspection, not a compiler or full semantic proof. Helper-only or ambiguous duplicate method names are blocked for explicit refactoring/review. It cannot infer whether every variable assertion is meaningful or every fault was actually injected. Native execution and independent review are separate requirements. Do not rename methods or hide constants behind helpers to evade the check.

## Semantic review in policy 3

Before a unit/UI phase passes, write unit-tests-quality-review.json or ui-tests-quality-review.json. Required fields: producer, reviewer (different), reviewedAt, status passed, blockers [], inputHashes for the raw bytes of the respective test manifest, jira-story-details.json, edge-case-matrix.json and implementation.json; testSourceHashes mapping every manifest test path to its current SHA-256; cases keyed by every planned Jira caseId of that kind.

Each reviewed case has testId matching the planned automationName and manifest, subjectEvidence {path,sha256} pointing to current production implementation, and criteria keyed exactly: subject, scenario-setup, action, observable-oracle, negative-control, screen-requirement-linkage. Each criterion has status and specific evidence. Reviewer must read actual test/helper and production code, not repeat a category label. A login case decoding ProductDTO fails subject/scenario checks. Mocks are injected into the real production SUT, never a duplicate business algorithm defined inside the test.

For negative-control evidence, execute a relevant controlled failure where practical: broken decoder key, wrong price, missing font, rejected auth, expired session, timeout, wrong route or a known-bad screenshot. Confirm the corresponding oracle detects that defect; restore the healthy code/environment and re-run. If this is unavailable, record a review blocker rather than inventing evidence. Review JSON is a host attestation, not cryptographic execution proof; inspect underlying commands, logs and xcresult.

## Production test writing loop

Read the current implementation before creating tests. Use its actual types, injected interfaces, accessibility identifiers and approved endpoint/seed values. One meaningful scenario may cover several requirement IDs; do not duplicate identical BR/FR tests merely to inflate counts. Test methods must contain an outcome oracle and exercise the named scenario.

Unit examples of required behavior:
- Email auth: invalid/whitespace input sends no request; valid credentials produce the approved route/session; 401 never authenticates; timeout leaves loading false and a specific recoverable error.
- Phone auth: incorrect/expired OTP, exact QA allowlist, resend cooldown and bounded attempts; successful verification creates a real session.
- Register: first/last name, validation boundaries, terms, duplicate account and persisted profile.
- Catalog: captured production decoder response, malformed/null/type-invalid payloads, category/search result identities and ordering; a late previous response must not replace the latest query.
- Detail/cart: 500 g and 1 kg prices agree with the API; quantity bounds, 18.00 subtotal/3.60 QA discount/3.50 delivery/17.90 total, owner isolation, restart persistence and explicitly unpaid demo checkout. Do not reproduce the same calculation independently inside a test and assert that duplicate alone.

UI cases launch the actual app, establish controlled QA state, perform input/tap/navigation and assert resulting data/state. Use actual accounts and API persistence for critical journeys. Fault fixtures must alter transport/environment, not bypass the application action or set its acceptance flags. A button-exists assertion alone cannot verify checkout, login, timeout, VoiceOver or a visual design.

## Visual acceptance is separate

For each of the eight source screens and approved states, map source node IDs, measured frames, safe-area/scroll positions, font PostScript name/weight/size, text and fill colors, spacing/alignment, source asset/crop, and copy to the current view implementation. Native resource lookup and actual screenshots are mandatory. Run the existing fidelity comparator with matching dimensions plus component review; no stretched image, design PNG used as app output or fabricated passing visual-report.json. Functional XCTest passes alone do not certify design matching. Preserve mismatch overlays and repair/recapture until the approved thresholds and component checks pass; otherwise remain blocked.

## Existing run repair

Preserve repository, approvals, Jira and run history. Invalidate implementation and dependent verification/delivery phases with reason 'Placeholder XCTest assertions and unverified visual matching'; use workflow.py, never direct SQLite editing. Repair the existing app/tests, update current manifests and semantic reviews, re-run real Xcode/QA/visual checks, and synchronize existing Jira cases. Routine corrections within approved scope do not require another user approval. Material product/stack/flow changes still use the consolidated gate.
