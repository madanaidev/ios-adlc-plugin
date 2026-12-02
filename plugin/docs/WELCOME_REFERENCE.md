> Historical example only. Use the current project’s source nodes and approved specifications; do not inherit this example’s fonts, colors, layout, copy, data or routes.

Below is a **Jira-ready ticket structure** for this Field & Folk onboarding/welcome screen. The screenshot is **390 × 900 px**; exact spacing/font tokens should ultimately come from Figma, while the behavioral routing below is the recommended implementation where the screenshot itself cannot prove navigation behavior.

## Epic: Field & Folk — Authentication & Onboarding

**Epic Goal:** Build the customer entry experience that introduces the Field & Folk brand and routes new and existing users into the appropriate authentication/onboarding journey.

---

## JIRA 1 — Implement Welcome / Landing Screen UI

**Type:** Story  
**Priority:** High  
**Platform:** iOS  
**Suggested Story Points:** 5

### Description

Implement the Field & Folk welcome screen according to the provided design.

The screen is the application's initial customer-facing entry point and contains:

- Full-screen hero photography
- Status bar treatment
- Field & Folk branding
- Brand tagline
- Farm-to-table supporting label
- Primary marketing headline
- Supporting description
- Primary onboarding CTA
- Existing-member login CTA
- Organic/seasonal brand footer
- Home indicator / safe-area handling

The implementation should support different iPhone screen sizes without clipping, overlapping, or incorrectly positioning content.

### Screen Components

| ID | Component | UI / Behavior |
|---|---|---|
| `WELCOME-01` | Hero Background | Full-screen farm/grower image covering the viewport |
| `WELCOME-02` | Gradient Overlay | Dark green/transparent overlay toward lower portion to maintain text readability |
| `WELCOME-03` | Brand Icon | Small plant/sprout icon above content |
| `WELCOME-04` | Brand Name | `field & folk` |
| `WELCOME-05` | Brand Tagline | `GOOD FOOD. ROOTED IN NATURE.` |
| `WELCOME-06` | Eyebrow Icon | Small botanical/farm icon preceding section label |
| `WELCOME-07` | Eyebrow Text | `FROM OUR FARMS TO YOUR TABLE` |
| `WELCOME-08` | Main Heading | `A little closer to the earth.` |
| `WELCOME-09` | Supporting Text | `Seasonal produce, honest growers, and a fresh start for your everyday.` |
| `WELCOME-10` | Primary CTA | `Let’s grow something good` with trailing arrow |
| `WELCOME-11` | Existing User CTA | `Already part of the family? Log in` |
| `WELCOME-12` | Footer | `100% ORGANIC · ALWAYS SEASONAL` |

### Layout Requirements

The hero image must use an aspect-fill/content-fill presentation and cover the complete screen. The primary content should remain visually anchored toward the bottom while adapting to safe areas.

The lower gradient must provide sufficient contrast between the photograph and white text without visually hiding the hero photography.

The CTA should have approximately the visual proportions shown in the reference:

- Large rounded rectangle
- Off-white/light cream background
- Dark green text
- Trailing arrow
- Full-width appearance with horizontal margins
- Minimum accessible tap target of 44pt

Content must remain usable on smaller supported devices and should not rely exclusively on fixed pixel coordinates.

### Acceptance Criteria

**AC-01 — Screen presentation**

Given the user launches the application and no authenticated destination takes precedence, when the welcome experience is presented, then the screen should visually match the approved design.

**AC-02 — Background**

The hero photograph fills the screen without visible empty regions or unintended distortion.

**AC-03 — Content readability**

All foreground copy remains readable over the hero image.

**AC-04 — Safe areas**

The brand header does not collide with the status bar, and bottom content does not collide with the device home indicator.

**AC-05 — Primary CTA**

When the user taps **“Let’s grow something good”**, the application starts the new-user onboarding/registration journey.

**AC-06 — Login**

When the user taps **“Log in”**, the application navigates to the existing-user login experience.

**AC-07 — Dynamic layout**

The screen works across supported iPhone resolutions without truncated content, overlap, or inaccessible controls.

**AC-08 — Accessibility**

VoiceOver identifies interactive elements meaningfully and presents content in a logical reading order.

---

# JIRA 2 — Build Reusable Welcome Screen Components

**Type:** Task  
**Parent:** JIRA 1  
**Suggested Story Points:** 3

### Description

Break the welcome screen into reusable SwiftUI/UI components rather than implementing the entire screen as a monolithic view.

Recommended structure:

```text
WelcomeView
│
├── HeroBackgroundView
│   ├── HeroImage
│   └── GradientOverlay
│
├── BrandHeaderView
│   ├── BrandIcon
│   ├── BrandName
│   └── BrandTagline
│
└── WelcomeContentView
    ├── EyebrowView
    ├── WelcomeHeadline
    ├── WelcomeDescription
    ├── PrimaryCTAButton
    ├── LoginPromptView
    └── BrandFooterView
```

### Component Responsibilities

**`HeroBackgroundView`**

Responsible only for:

```swift
Image
    → Aspect Fill
    → Full Screen
    → Clipping

Gradient
    → Transparent
    → Dark Green
```

It should not contain business/navigation logic.

**`BrandHeaderView`**

Contains:

```text
Plant icon
field & folk
GOOD FOOD. ROOTED IN NATURE.
```

The component should use typography/design-system tokens where available rather than scattered font constants.

**`WelcomeContentView`**

Responsible for arranging the lower-page content while allowing the parent screen to determine navigation actions.

**`PrimaryCTAButton`**

Reusable button component supporting:

```swift
title
trailingIcon
action
accessibilityLabel
enabledState
```

**`LoginPromptView`**

The visual sentence may appear as one line:

> Already part of the family? Log in

but **“Log in” must function as the interactive action**.

### Definition of Done

No business/navigation logic should be embedded inside visual leaf components.

Components must support previews for:

- Standard device
- Small device
- Large device
- Dynamic Type where supported

---

# JIRA 3 — Implement Welcome Screen Navigation Flow

**Type:** Story  
**Priority:** High  
**Suggested Story Points:** 3

### Description

Implement navigation from the welcome screen into the appropriate authentication/onboarding journeys.

### Recommended Prototype Flow

```text
                    APP LAUNCH
                        │
                        ▼
                ┌────────────────┐
                │ Welcome Screen │
                └───────┬────────┘
                        │
             ┌──────────┴──────────┐
             │                     │
             ▼                     ▼
   "Let's grow something      "Log in"
          good"
             │                     │
             ▼                     ▼
      Onboarding /             Login
      Sign-up Flow             Screen
             │                     │
             ▼                     ▼
       Registration          Authentication
             │                     │
             └──────────┬──────────┘
                        ▼
                  Main App/Home
```

The exact intermediate onboarding screens should follow the approved Figma prototype. The screenshot only establishes the two visible entry actions, so screens after those actions should not be assumed to be final until matched against the prototype.

### Navigation Rules

**Primary CTA**

```text
Tap "Let's grow something good"
             ↓
New-user onboarding
             ↓
Account creation
             ↓
Required profile/preferences
             ↓
Home
```

**Login CTA**

```text
Tap "Log in"
       ↓
Login
       ↓
Successful authentication
       ↓
Home
```

Navigation should preferably be owned by the coordinator/router rather than directly instantiated inside reusable views.

---

# JIRA 4 — Welcome Screen ViewModel & Business Logic

**Type:** Task  
**Suggested Story Points:** 2

### Description

Create testable presentation/navigation logic for the welcome screen.

Example responsibilities:

```swift
final class WelcomeViewModel {

    func didTapGetStarted()

    func didTapLogin()

    func trackScreenViewed()

    func trackGetStartedTapped()

    func trackLoginTapped()
}
```

Avoid placing navigation decisions directly inside button implementations.

### Unit Test Cases

| Test ID | Scenario | Expected Result |
|---|---|---|
| `UT-WEL-001` | Initialize ViewModel | Initial state is valid |
| `UT-WEL-002` | Tap Get Started | Onboarding navigation event generated |
| `UT-WEL-003` | Tap Login | Login navigation event generated |
| `UT-WEL-004` | Welcome displayed | Screen-view analytics generated once |
| `UT-WEL-005` | Get Started tapped | CTA analytics generated once |
| `UT-WEL-006` | Login tapped | Login analytics generated once |
| `UT-WEL-007` | Re-render screen | Analytics does not accidentally duplicate |
| `UT-WEL-008` | Navigation callback | Correct coordinator/router method invoked |
| `UT-WEL-009` | Rapid CTA taps | Multiple screens are not pushed |
| `UT-WEL-010` | Rapid Login taps | Duplicate login navigation prevented |

### Suggested XCTest Naming

```swift
func test_initialState_isValid()

func test_getStartedTapped_routesToOnboarding()

func test_loginTapped_routesToLogin()

func test_screenAppeared_tracksWelcomeScreen()

func test_getStartedTapped_tracksAnalytics()

func test_loginTapped_tracksAnalytics()

func test_multipleGetStartedTaps_doNotNavigateMultipleTimes()
```

---

# JIRA 5 — Welcome Screen UI Automation Tests

**Type:** QA / Automation  
**Priority:** High  
**Suggested Story Points:** 3

### UI Test Cases

| ID | Test | Expected Result |
|---|---|---|
| `UIT-WEL-001` | Launch app | Welcome screen displayed |
| `UIT-WEL-002` | Verify logo | Field & Folk branding visible |
| `UIT-WEL-003` | Verify tagline | Correct tagline visible |
| `UIT-WEL-004` | Verify eyebrow | Farm-to-table text visible |
| `UIT-WEL-005` | Verify heading | Main headline visible |
| `UIT-WEL-006` | Verify description | Supporting description visible |
| `UIT-WEL-007` | Verify CTA | Primary CTA exists and is enabled |
| `UIT-WEL-008` | Tap primary CTA | New-user flow opens |
| `UIT-WEL-009` | Verify login CTA | Login action exists |
| `UIT-WEL-010` | Tap Login | Login screen opens |
| `UIT-WEL-011` | Small device | No clipping/overlap |
| `UIT-WEL-012` | Large device | Layout remains aligned |
| `UIT-WEL-013` | VoiceOver identifiers | Required controls expose accessibility IDs |
| `UIT-WEL-014` | Rapid primary CTA taps | Only one destination appears |
| `UIT-WEL-015` | Back navigation | Returning from login restores welcome screen correctly |

### Suggested XCUITest Methods

```swift
func testWelcomeScreenElementsAreVisible()

func testGetStartedButtonOpensOnboarding()

func testLoginButtonOpensLogin()

func testWelcomeScreenOnSmallDevice()

func testWelcomeScreenSupportsAccessibilityIdentifiers()

func testGetStartedCannotTriggerDuplicateNavigation()

func testReturningFromLoginDisplaysWelcomeScreen()
```

### Accessibility Identifiers

I recommend defining stable identifiers immediately:

```swift
enum WelcomeAccessibilityID {
    static let screen = "welcome.screen"
    static let logo = "welcome.logo"
    static let headline = "welcome.headline"
    static let description = "welcome.description"
    static let getStartedButton = "welcome.getStarted.button"
    static let loginButton = "welcome.login.button"
    static let footer = "welcome.footer"
}
```

This keeps XCUITests independent of localized display strings.

---

# JIRA 6 — Welcome Screen Accessibility & Responsive UI

**Type:** Task  
**Suggested Story Points:** 2

### Requirements

The implementation must support:

- VoiceOver
- Accessible button labels
- Logical focus order
- Sufficient foreground/background contrast
- Safe areas
- Different iPhone heights
- Display Zoom
- Dynamic Type where compatible with the approved design
- Reduced Motion if future animation is introduced

Recommended VoiceOver order:

```text
1. Field & Folk
2. Good food. Rooted in nature.
3. From our farms to your table
4. A little closer to the earth.
5. Supporting description
6. Let's grow something good
7. Already part of the family? Log in
8. 100% organic. Always seasonal.
```

The decorative background photograph should generally **not** become a VoiceOver focus element unless product/design explicitly requires an image description.

---

# JIRA 7 — Add Welcome Screen Analytics

**Type:** Task  
**Suggested Story Points:** 1

### Events

Recommended analytics contract:

| Event | Trigger |
|---|---|
| `welcome_screen_viewed` | Screen becomes visible |
| `welcome_get_started_tapped` | Primary CTA |
| `welcome_login_tapped` | Login CTA |

Example parameters:

```json
{
  "screen_name": "welcome",
  "source": "app_launch"
}
```

Analytics must not control navigation. Failure to send an analytics event must never block the user.

---

## Final Screen Specification

For your **iOS ADLC plugin**, I would represent this screen internally as something close to:

```yaml
screen:
  id: welcome
  name: Welcome
  type: authentication_entry

visual_source:
  image_size:
    width: 390
    height: 900

components:
  - id: hero_background
    type: image
    interaction: none

  - id: brand_header
    type: branding
    interaction: none

  - id: eyebrow
    type: label
    interaction: none

  - id: headline
    type: text
    value: "A little closer to the earth."

  - id: description
    type: text
    value: "Seasonal produce, honest growers, and a fresh start for your everyday."

  - id: get_started
    type: primary_button
    title: "Let's grow something good"
    action: navigate
    destination: onboarding

  - id: login
    type: text_button
    title: "Log in"
    action: navigate
    destination: login

navigation:
  get_started:
    destination: onboarding
  login:
    destination: login
```

That structure is particularly useful for the **Figma → SRS → Jira → Coding → Unit Tests → UI Tests** pipeline you've been building for your iOS ADLC plugin, because every detected component receives an ID and can be traced from requirement through implementation and testing. 

For this single screen, I would create **1 parent story + 6 child Jira tickets (7 tickets total)** rather than one huge ticket. That gives design, development, QA, accessibility, navigation, and analytics independently traceable acceptance criteria.