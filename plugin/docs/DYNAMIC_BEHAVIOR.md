# Dynamic behavior acceptance — rc.8

This revision improves the plugin, not the uploaded app. Source triage cannot prove Swift semantics or a working UI. Keep the existing native consumer, QA execution, test-source review and all-screen visual gates.

## Reproduced source gaps

The supplied ProductDetailView substitutes Heirloom tomatoes after an API failure, calculates from a fixed 4.50 base with multipliers inconsistent with the pack labels, draws three static gallery indicators, and has an empty heart action. CartView substitutes sample items, calculates totals locally, chooses prices/images by product-name substrings and contains empty actions. The current source audit preserves paths, lines and hashes; it is failing evidence rather than a repaired app result.

## Before implementation completion

Run `scripts/behavior_audit.py --repository <app-root> --manifest <run>/implementation.json --out <run>/behavior-source-audit.json`. Exit 2 means source blockers. Exit 0 means independent review is still required. The workflow recomputes the audit from current source at both implementation and final review; a hand-edited audit cannot bypass it.

Repair empty actions and catch blocks that substitute domain examples. Inject preview fixtures through a separate preview/test repository. On API failure expose error/retry state, disable unavailable purchases, preserve known data only under the approved stale-data policy, and test failure followed by recovery. Do not display invented success, stock, prices or orders.

Use backend pack IDs and explicit currency/minor-unit prices. Do not parse formatted display text to calculate totals. Obtain authoritative cart totals/discounts/delivery fees after mutations, or use the approved domain contract where calculation belongs in the client. Test another product, changed price, every pack, quantity boundaries, discount rounding, stock conflict and duplicate checkout. A gallery uses the actual media list and selected index; dots track swipes and disappear when no pagination exists. Favourite actions update observable state and follow the approved persistence/rollback contract. Do not invent a favourite endpoint when none is approved: expose the contract gap.

Prepare `behavior-review.json` with producer, a different reviewer, reviewedAt, sourceHashes (all implementation manifest paths/hashes), inputHashes (raw SHA-256 for screen-specifications.json, qa-data-plan.json, jira-story-details.json), resolutions and screens. Every source finding ID must have a resolution with decision `approved-contract`, a concrete reason and contractReference {path, sha256, locator}. This is limited to review findings such as approved static promotional copy; source blockers must be repaired. Do not label dynamic product prices as static design copy.

The screens object has every screen ID. Each screen has exactly api-error-recovery, price-cart-consistency, gallery-selection, favorite-state, navigation-mutations and safe-area-responsive. Each check has applicable boolean and a specific reason. Applicable checks additionally have status passed, a precise oracle, unitCaseIds and uiCaseIds mapped to that screen's existing Jira cases. Safe-area/responsive is always applicable, API error recovery is mandatory for API screens, and navigation/mutations is mandatory for interactive screens. Plan separate scenario oracles; presence-only UI assertions and a single happy path cannot verify these behaviors. The independent test-quality review remains mandatory.

Implementation completion validates source/review/case mappings; final review additionally requires those exact cases passed in the current qa-test-results.json. Existing execution gates verify report input hashes, native test IDs and hashed execution files. Review actual native reports; these JSON attestations are not proof of honest execution.

## Native repair scenarios

- API: success, empty, timeout, malformed response, expired session, retry success, cancellation and out-of-order response.
- Pricing/cart: non-example product, changed pack/price, currency precision, min/max quantity, remove versus decrement, stock conflict, server total and discount, retry/duplicate mutation.
- Gallery: zero/one/multiple media, swipe next/back, selected-dot index, loading/error media and product replacement resetting selection.
- Favourite: toggle twice, rapid taps, persistence after reload, failed mutation rollback, account isolation.
- Navigation: correct record ID and pack reaches destination, back restores state, checkout outcome follows actual server status.
- Safe area: compact/large devices, keyboard, large text, home indicator, rotation where supported, VoiceOver and approved locales/themes.

These checks refine routine repairs within approved scope and do not add user approval checkpoints. New product behavior, API contracts or references still use the existing consolidated approval. Policy 2 retains compatibility; policy 3 runs must supply the new review before implementation can finish. Preserve prior receipts/history and regenerate stale evidence after repair.

## rc.9 expansion

INTERACTION_CONTRACTS.md expands the six rc.8 screen review checks to ten by adding page-indicator, password-visibility, pull-refresh and load-more. It also requires approved screen interactionInventory plus exact scenario reviews/case mappings for the six component feature types. The inventory is hash-bound through existing screen specifications and rendered in Jira; do not use the older six-check-only review shape for rc.9 policy 3 completion.
