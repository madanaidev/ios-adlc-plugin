---
name: swiftui-implementation
description: Implement or review SwiftUI screens, state ownership, navigation, resources, accessibility and performance within the approved MVVM stack.
---
# swiftui-implementation

Read docs/AGENT_OPERATING_CONTRACT.md. Use current hashed inputs and sourced memory. The parent owns approval, phase state and live connectors.

1. Read the approved story, screen anatomy and source preview before editing. Inventory each visual region, copy, token, asset and interactive element. Mark missing measurements explicitly; never replace a hero, logo or typography with generic styling.
2. Inspect deployment target and existing architecture. Choose state ownership deliberately: view-local transient state in the View; feature state in an injected ViewModel; persisted/session state in an injected repository. Use Observation only where supported by the selected target. Do not mandate a framework upgrade.
3. Model loading/content/empty/error and input validation explicitly. Views emit intents; services own transport/storage. Route through the existing router with guarded repeated taps and documented back behavior. Stable identity for lists; avoid side effects in body or ad hoc nested navigation stacks.
4. Implement safe areas, exported image crop, text wrapping, approved font registration and resource tokens. Do not hardcode device dimensions as the only layout. Give interactive controls stable accessibility identifiers and meaningful labels; validate Dynamic Type and focus order.
5. Run compile and behavioral tests; capture the agreed viewport/state. Use design-fidelity-validation for images and review performance with actual evidence when relevant. Return code paths, component/case IDs and observed test results. A source inspection is not an executed test.

Return task-local artifacts and evidence. Never infer user approval or live success from a template.

## Mandatory source-to-render contract

Read docs/RENDER_FIDELITY.md and design-blueprint.json, its original node trees, reference PNGs and asset variants. Use source node IDs to bind every visible region, exact copy, text color versus fill color, font face/weight, local frame and crop. Never replace a full-bleed hero with a thumbnail, remove branding, invent badges/copy, substitute a system serif, or recolor a CTA. Missing gradient stops remain unresolved; any reconstruction must be identified as derived.

Implementation must stage original resources, confirm target membership, resolve the actual registered font PostScript names without fallback, and capture a running native app. Supply resource-bindings.json, render-audit.json and visual-report.json before finishing implementation. Follow the artifact contracts in RENDER_FIDELITY.md. Match viewports; never resize mismatched screenshots to claim a pass. Pixel metrics alone are insufficient: source-node geometry, copy, typography, appearance, resource lookup and component review must pass. Technical repairs within the approved scope do not need another approval; material scope/stack/flow/reference decisions use the existing consolidated gate. Unavailable runtime evidence is blocked/not-run.

## Current screen contract and V-model

Follow `docs/SCREEN_IMPLEMENTATION_V_MODEL.md`. Before screen coding, read the current implementation-context packet and open that screen’s original PNG and raw node evidence. Bind Jira + SRS + design + scenario tests; design tests before coding. After implementation navigate the running app with XCUITest, capture the explicit simulator, inspect reference/actual/diff and repair every screen. No green status from placeholder assertions, remembered design or fabricated capture. V-model verification complements MVVM architecture. Preserve failed evidence and ask only for material product/module changes.

## rc.9 interaction acceptance

Read docs/INTERACTION_CONTRACTS.md and docs/DESIGN_INPUT_SUPPORT.md. Inspect each design independently. Populate interactionInventory in every screen specification for image-slider, page-indicator, password-visibility, pull-refresh, load-more and like-unlike, with observed/approved scope and state/request/persistence/accessibility rules. Explicitly resolve absent/unknown features; never infer persistence or endpoints from icons. Link every required scenario to distinct unit/UI cases and automation names, interactionAssertions and exact expectedResults. Render contracts into Jira before the existing consolidated approval. Do not add unwanted controls to static designs. Implement actual selections/toggles/async requests, loading/error/cancellation and generation-safe refresh/pagination. Review every scenario and bind final acceptance to current executed native cases. Source triage or button presence alone cannot prove interactions. Never reuse a previous project’s data, routes or visual tokens for a different design.
