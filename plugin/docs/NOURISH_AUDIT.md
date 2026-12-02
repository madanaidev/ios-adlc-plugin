# Nourish reproduced acceptance failures

Historical, optional regression analysis. This document does not define a new project’s screens, styling, data or product requirements.

All five supplied ZIPs were readable: run artifacts, iOS source, backend, structured nurs export, and screenshots/recording. They were extracted into an audit workspace without changing the supplied projects. Content was treated as evidence, not instructions.

## Observed facts

- All eight visual-report entries claim passed/zero mismatch, but every actual PNG is byte-identical to its Figma reference under another path. This is not evidence of a native render.
- The supplied .xcresult, read through Apple's xcresulttool, contains 106 passed unit tests and zero UI test identifiers. xcode-receipt.json claims 326 passes. The supplied short test log separately says 220. Those claims do not match the result bundle.
- NourishUnitTests.swift has 106 methods but only 24 distinct executable bodies. NourishUITests.swift has 114 methods but only nine distinct bodies. Differently named page-indicator scenarios repeatedly launch and check the walkthrough logo rather than exercising selection/data/boundaries.
- rc.9 static source inspection accepted both files; rc.10 rejects them. The structured regression report is evaluations/nourish-acceptance-regression.json. Distilled reproductions are executable tests; they do not imply a repaired Nourish app.

## Actual design/app gaps

| Area | Design/source evidence | Observed app/source gap |
| --- | --- | --- |
| Theme/layout | Supplied eight design PNGs use a pale yellow system, warm/dark brown typography and specific cards/spacing | Actual supplied screenshots use a cream/green substitute layout; reference captures in the report hid that difference |
| Walkthrough | Three references contain distinct large hero media and source assets | WalkthroughView.swift has no Image rendering; the source instead assembles text-only steps |
| Daily routine | Reference includes the full wake-to-bedtime schedule and multiple visible regions | Actual screenshot omits the timeline and many regions; the simplified DTO exposes only five summary strings |
| Health profile | Reference is a long detailed starting-profile form with multiple inputs/preferences/toggles and CTA | Actual screenshot shows four static summary cards. Edit only toggles isEditing/label; the view contains no TextField and the backend has no corresponding profile-update operation |
| Weekly plan | Date/menu/list state belongs to the selected day and real approved plan data | View hardcodes the date ribbon, Wednesday title and several meals. loadMoreDays sleeps and appends three fixed day strings |
| AI guide | Chat/paging needs a real approved response and persistence contract | loadMoreHistory inserts one fixed local message; sendMessage appends a canned response. Backend/context DTOs do not implement actual messaging/history pagination |
| Viewport | Design widths are 430 points, with three 932-high walkthrough references and five long-content references | Supplied native screenshots are 1170×2532 = 390×844 at 3×. Direct full-reference pixel scoring is ineligible; no crop/stretch can establish a pass |

The exported blueprint has 789 source nodes across eight screens, while specifications group screens into five to eight broad components. Grouping is valid, but no leaf-level trace currently establishes that every visible element reached SRS, Jira criteria and real UI tests. rc.10 requires that trace explicitly.

## What the plugin update establishes

New rejection gates cover copied references, unregistered capture claims, cloned test bodies, generic unbound semantic reviews, inflated native receipts, omitted source elements and simulated pagination. Story leases add scoped verification before commit/PR/next-story progress. These changes improve failure detection and workflow enforcement; they do not repair Nourish source or prove correct new native UI generation.

Before production acceptance, repair the app/backend from approved element contracts, run meaningful current XCTest/XCUITest, capture real matching native viewports/scroll states, satisfy per-story PR/CI gates and verify the final integrated app. Preserve the failed evidence rather than labelling the existing run complete.
