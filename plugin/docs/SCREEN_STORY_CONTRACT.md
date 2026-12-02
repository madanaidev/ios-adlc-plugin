# Screen-to-Jira quality contract

Read WELCOME_REFERENCE.md as the user's desired detail level, not proof of Figma navigation or approval of analytics. Apply the structure to every screen. Do not force exactly seven tickets: use a parent per coherent screen/feature with provider-supported subtasks, or split stories with documented dependencies. Story points are estimates, not observations.

## Screen specification

screen-specifications.json is keyed by every design-model screen ID. Each screen holds name, figmaNodeId, purpose, sourceEvidence, layoutRules, safeAreas, responsiveRules, themeRules, localizationRules, accessibilityRules, components, acceptanceCriteria, requiredUnitTestCategories, requiredUITestCategories.

Each component holds globally stable id, name, role, sourceEvidence, layout, appearance, accessibility, resourceRefs (array), interactive (boolean), optional copy. Include hero image, overlays, branding, all copy, buttons, footers and system-safe-area treatment. Preserve node/resource references and exact measurements where exported; record unknowns instead of substituting approximations. Group source nodes only with an explained component boundary. Interactive components additionally hold interaction:{trigger,destination,guard,backBehavior,decisionSource,sourceKind}. sourceKind must be observed or approved; do not turn a recommended prototype into an observed route.

Each acceptance criterion holds globally unique id, given, when, then, componentIds and sourceEvidence. Every story's UI cases must cover all its screen components and criteria. Choose required categories from actual scope; common UI categories are presence, navigation, responsive, accessibility, visual, localization and theme; common unit categories are initial-state, navigation, rapid-tap, validation, errors and lifecycle. Do not add analytics cases unless analytics is approved.

## Story and test contract

In addition to quality workflow fields, each jira-story-details entry holds requirementIds, screenIds, componentResponsibilities, definitionOfDone, apiImpact, dataImpact, securityImpact and environmentImpact. Explicitly say none with a reason when an impact is absent. Keep requirements matched to the corresponding plan item.

Each test case retains caseId,title,preconditions,steps,expectedResult and also holds screenIds,componentIds,acceptanceCriteriaIds,testData,priority,automationName,categories,stepsDetailed (ordered nonempty string array),expectedResults (nonempty assertion array). cases are design specifications until execution receipts exist. Include negative, repeat-tap, loading/error, navigation/back, accessibility and device-size coverage according to agreed scope. A case listing several categories needs assertions for each; category labels alone don't prove coverage.

Run render_jira_stories.py --run <run> to preview exact story payloads before approval. Review previews alongside screen screenshots. The renderer includes each component, layout/resource/a11y details, source evidence, flows, Given/When/Then criteria, definition of done and detailed test cases. Generic one-line descriptions fail the new contract.

## Host MCP adapter

The parent adapts discovered current provider tool schemas, not hard-coded MCP names. create_jira_plan now sends rendered descriptions for quality runs. JiraConnector must implement read_issue(project,key) yielding the normalized full description; lossless normalization from Jira's rich-text representation is the adapter's responsibility. Never silently drop tables/steps during rich-text conversion. A creation response alone is insufficient: read back before confirmation and store descriptionSha256.

Use create_jira_test_subtasks for the test cases. Discover subtask_issue_type(project), create each case under the verified story key, and read back full description plus parentKey. Persist case-keyed receipts including descriptionSha256. Reconcile existing tickets explicitly when approved payloads change; uncertain creates cannot be retried blindly. Legacy receipts without read-back hashes do not satisfy this contract. No live Jira calls are bundled into these offline scripts; the host supplies authenticated adapter methods.

## Durable specialist context

Run agent_context.py --run <run> --phase <phase> before delegation. It emits an allowlisted manifest of current input paths/hashes and parent-only connector/user-only approval boundaries. Add task-local source/preview references, story IDs, writable paths and validation commands to the assignment. Specialists re-read current input artifacts; stale conversational memory must not override them. Persist product decisions and approval in the canonical run; do not copy credentials or unrestricted environment data into context.

Maintain the chain: component → criterion → requirement/story → test-case subtask → source/test ID → branch/commit → executed report. A validated description is not a claim of pixel-perfect UI; actual comparison evidence remains necessary.

Draft previews may use interaction sourceKind unknown with destination/guard/backBehavior explicitly written as unresolved. They are rendered for discussion but fail the strict approval/Jira gate. Do not convert unresolved text into a production contract. For split stories, componentIds and acceptanceCriteriaIds in story details may restrict their coverage; the combined story scopes must still cover the full screen. Each linked case remains explicit. Existing confirmed receipts lacking content hashes require explicit reconciliation rather than editing journal receipts silently.

## Policy v2 continuity

Read AGENT_OPERATING_CONTRACT.md and QUALITY_WORKFLOW.md. The consolidated module/flow/document and integration-scope checkpoint replaces per-phase approval requests. Durable sourced memory and current artifact hashes govern resumption; routine authorized execution does not need repeated approval. This candidate still requires real host acceptance.
