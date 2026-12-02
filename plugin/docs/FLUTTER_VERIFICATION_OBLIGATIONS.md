# Criterion-level Flutter verification obligations

The earlier interaction audit supports six interaction families; it cannot qualify every layout, route, business rule, accessibility or provider requirement. These operations prepare a complete **planning graph** for all canonical criteria/screens without inventing functionality or execution.

```bash
python scripts/adlc_runtime.py obligation-plan-draft \
  --import-root <STRUCTURED_IMPORT_DIRECTORY> \
  --requirements <REQUIREMENTS_JSON> --srs-model <HISTORICAL_SRS_MODEL_JSON> \
  --output <FRESH_DRAFT_DIRECTORY>
python scripts/adlc_runtime.py obligation-plan-audit \
  --import-root <STRUCTURED_IMPORT_DIRECTORY> \
  --requirements <REQUIREMENTS_JSON> --srs-model <HISTORICAL_SRS_MODEL_JSON> \
  --plan <VERIFICATION_PLAN_JSON> --out <OBLIGATION_REPORT_JSON>
```

`obligation-plan-draft` creates:

- `verification-plan.json`: one stable obligation per requirement, exact criterion text and declared target screen, plus proposed unit/UI/native/visual case skeletons. IDs use an explicit content key and are independent of array order. Changing criterion text or screen scope changes the expected identities.
- `srs-model-draft.json`: a copy of the historical SRS with unit/UI references set to those declared case drafts and an explicit unresolved-review question. Original requirements/SRS files are never rewritten. Historical prose/navigation still require current decision review; new IDs do not make that prose current.
- `case-plan-draft.json`: the declared case definitions, initially without setup/actions/oracles/automation. These are planning placeholders, not test source files or executed cases.
- `jira-story-previews.json`: local requirement-grouped story descriptions, screen/criterion/source bindings and unit/UI/native/visual test details. Jira keys and branch names stay null; write/branch/implementation authorization stays false. These are **not** Jira creation payloads or existing Jira records.
- `REVIEW.md`: readable criterion/screen/ID overview.

The canonical plan embeds `proposedSrsModel`. Edit the plan as a review candidate, then export synchronized copies into a new directory:

```bash
python scripts/adlc_runtime.py obligation-plan-export \
  --plan <EDITED_VERIFICATION_PLAN_JSON> --output <FRESH_REVIEW_DIRECTORY>
```

Export validates schema and produces draft documents; it does not replace the full graph audit or authorize writes. Always run `obligation-plan-audit` against the exported plan. Draft/export refuse an existing destination.

## Authoring and constraints

Every obligation preserves the exact requirement ID, target screen, criterion and imported source/reference hashes. A requirement applied to three screens needs three separate obligations for each criterion. Source-node candidates copied from an existing citation are suggestions only; `sourceNodeIds` starts empty. Source elements, including minor tree nodes, must have declared criterion bindings across the screen. Coverage is a declaration, not proof those nodes rendered correctly.

Choose a category and rationale: layout, navigation, interaction, business-rule, integration, accessibility or other. Interaction obligations also declare one supported family. Explicit exported control roles cannot be hidden solely in layout obligations: they need a matching family obligation. Names alone do not establish absent or approved functionality. Source assumptions/open questions remain gaps. An observed source citation must exist in the import; cross-screen application needs explicit rationale and actual target-screen node bindings.

Declare effect scope. Durable-local, remote and native-permission scopes remain execution-qualification gaps regardless of planning completeness. Functional behavior cannot be waived as `not-applicable`; that scope is available only for layout/accessibility declarations. `other` stays unsupported pending a reviewed adapter.

All test layers require an applicability decision and reason. Conservative minimum planning layers are:

| Category | Required planning layers |
| --- | --- |
| Layout | UI, native, visual |
| Navigation, interaction, business-rule, integration | Unit, UI, native |
| Accessibility | UI, native |
| Other | All four; unsupported adapter remains a gap |

An optional unit layer can be explicitly inapplicable for a static layout criterion rather than generating a redundant test. Remove its proposed cases from the layer, case dictionary and embedded SRS references together. An inapplicable layer cannot retain case coverage; an applicable layer needs cases. Unlinked cases cannot inflate counts and case IDs cannot be reused between obligations/layers.

For each retained case, author preconditions, fixed test data, detailed actions, observable expected results, an automation target and a boundary/failure plan. The criterion must appear in rendered expected results; add actual observable state/value/error assertions rather than treating the criterion text as an implemented oracle. Cases must preserve exact obligation/kind/screen/criterion identity. Distinct case targets are required within a layer; leading/trailing spaces or an empty `()` suffix cannot disguise aliases. Native/visual draft targets do not establish real captures or independent reviews.

The proposed SRS must retain canonical requirement/screen scope and exactly match the graph's unit/UI references. Invented/stale/missing obligations, wrong source/oracle identities, dangling cases, altered scope and aliases fail validation (exit 1). Unresolved category/source/layer/case decisions, omitted source elements, unsupported adapters, open questions and effects qualification remain reported gaps (exit 2 / `needs-verification-obligations`). An authored graph with no structural gaps **still** returns exit 2 / `needs-independent-obligation-review-and-execution`.

No result sets implementation, semantic-oracle, execution, visual, lifecycle or production acceptance true. This operation does not execute tests, grade assertions semantically, create branches/Jira records, infer API contracts from icons, replace the interaction inventory, validate scroll-state references or enable the full Flutter workflow. Its minimum-layer policy is a planning floor, not a complete adequacy proof. Combine it with current decision/source review, existing interaction and native/visual audits, [scroll reference contracts](FLUTTER_EVIDENCE_PLAN.md) and [portable execution evidence](FLUTTER_PORTABLE_EVIDENCE.md).

## Real input trial

The existing eight-screen export has 10 requirements and 31 unique criteria. Accounting for multi-screen business rules yields 37 obligations, 148 proposed case/evidence skeletons and 74 unit/UI SRS references. The new draft references are internally consistent; none are executed or approved mappings. Ten local story previews group the obligations by requirement. The initial audit reports 570 unresolved planning gaps, many repeated per draft case: these are missing authoring decisions, not 570 independent product defects. New regression tests are offline graph fixtures; this revision claims no new SDK/native execution or live Figma acceptance.
