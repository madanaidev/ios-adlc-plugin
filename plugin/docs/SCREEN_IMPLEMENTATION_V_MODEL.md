# Screen implementation and V-model verification

Every screen requires its original reference PNG, raw design node tree, typography, resource bindings, approved behavior, Jira story and executable test scenarios. A remembered description is insufficient. MVVM is the application architecture; V-model maps each specification layer to its corresponding verification layer.

| Approved input | Verification | Required evidence |
| --- | --- | --- |
| SRS and requirement IDs | Acceptance journeys | Production flow, observable UI assertions, current native test result |
| Screen specification and Figma | UI and visual verification | Real screen capture, pixel diff, geometry/font/color/asset audit |
| Architecture and domain rules | Unit verification | Production ViewModel/domain subject, error and boundary assertions |
| API and data contracts | Integration verification | Real QA server/DB responses, mutation, ownership and persistence checks |

Test design happens before screen coding. Reuse approved Jira case IDs and QA seed data. Do not invent backend responses solely to make the screen pass. API failures must produce specified loading/error/retry states. Extracted design examples are QA fixtures, never production defaults.

## Mandatory current screen packet

After approved documentation and Jira planning, run from the workspace root:

```bash
.venv311/bin/python .agents/plugins/ios-adlc-plugin/scripts/agent_context.py \
  --run .ios-adlc/current --phase implementation --output implementation-context.json
```

This builds screen-scoped packets containing complete source blueprint, specifications, linked stories, unit/UI cases and hashes of SRS, API, architecture, QA and Jira inputs. Policy 3 implementation completion now rejects a missing or changed packet. Read the packet and OPEN each reference PNG before implementing that screen. Packet generation is a deterministic input binding, not proof the agent followed it. Native receipts and independent review remain necessary.

## Per-screen capture → inspect → repair loop

1. Read the assigned packet and reference. Verify actual installed font PostScript names, image variants, source strings, safe areas and design viewport. Report missing source evidence; never silently substitute a font or placeholder asset.
2. Write scenario tests against production code. Implement the approved story with real QA API data. Launch the current build using the explicit simulator UDID.
3. Use XCUITest to navigate to the exact screen/state with deterministic seed data, locale and theme. Record the build identity and test result. A simulator screenshot alone cannot establish foreground app identity or freshness.
4. Capture using `scripts/capture_simulator.py`: supply `--device UDID --bundle-id BUNDLE --implementation .ios-adlc/current/implementation.json --reference REFERENCE.png --out NEW_CAPTURE_DIRECTORY --screen SCREEN_ID --state STATE --theme THEME --locale LOCALE --channel-tolerance APPROVED_VALUE --max-mismatch-fraction APPROVED_VALUE`. Use unique output directory each attempt. Tolerances must come from approved visual criteria, not chosen to turn a failure green.
5. Open the reference, actual and diff side by side. Inspect typography, colors, assets, copy, geometry, alignment and clipping. Pixel score alone is insufficient; verify rendered node/component audit and screen functionality.
6. Repair the production screen, build again and repeat. Preserve failed attempts. Do not stretch, resize, mask, substitute the reference for a capture, or relax thresholds. A full-scroll design and a physical device viewport require an explicitly approved comparison target or accurate segmented capture plan.
7. Attach the hashes/capture evidence to the existing visual report format and maintain runtime render/resource audits. Cover every screen and required state/theme/locale, including interactive transitions and errors. Run real unit/UI/integration tests, then independent review and Jira synchronization.

The capture helper verifies installed bundle identity and executes `xcrun simctl`; it does not navigate, launch, prove the installed binary matches source, or replace XCUITest. It rejects Linux and ambiguous `booted` targeting. Failed dimensions are blocked, never resized.

## Antigravity instruction

Preserve the project, Jira tickets, run history and approvals. Read this document and regenerate the current implementation packet. For each screen open its source PNG and raw node tree, then implement only its approved Jira/SRS/design/test contract. Run the real app, navigate with XCUITest, capture the explicit simulator, compare reference/actual/diff, inspect all source components and repair until the approved criteria pass. Keep failures visible. Replace placeholder tests with production-subject assertions and run native tests. Do not mark a screen complete from plugin regression tests, screenshots alone or hand-written passed labels. Seek user approval only for changed product behavior, stack, module scope or reference transformations requiring a decision.

## Release limitation

This plugin enforces current inputs and comparison artifacts. It cannot guarantee visual fidelity without executing and reviewing the generated application on macOS. No new successful Field & Folk simulator capture is established by this release.
