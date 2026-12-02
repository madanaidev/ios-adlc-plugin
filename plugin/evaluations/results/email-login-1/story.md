# Draft Jira story — Login with email

**Status:** offline draft; behavior decisions unresolved; no Jira issue created.

**User story:** As an existing Field & Folk customer, I want an email login interface so I can enter my credentials. Authentication outcomes require a separate approved contract.

**Source:** node `2:3888`, Page 1; 390 × 900 screenshot inspected. Tree origin (275, −450). Screen-relative coordinates below are derived by subtracting that origin.

## Scope and anatomy

One coherent parent story covers all regions below, with unit/UI test specifications as candidate subtasks. Component grouping follows exported containers; visibility is separately tracked because it is an independent affordance.

### EMAIL-screen — Login with email (screen background)

Nodes: 2:3888. Derived relative box: `{'x': 0, 'y': 0, 'w': 390, 'h': 900}`. Exported layout: `{'mode': 'VERTICAL', 'itemSpacing': 0, 'padding': {'t': 0, 'r': 0, 'b': 0, 'l': 0}, 'primaryAxisAlign': 'MIN', 'counterAxisAlign': 'MIN', 'sizingH': 'FIXED', 'sizingV': 'FIXED'}`.

Copy: []

Appearance and typography: `[{"nodeId": "2:3888", "fills": [{"hex": "#faf8f1", "opacity": 1}]}]`

Resources: `[]`

Accessibility: No accessibility metadata or runtime semantics supplied. Proposal: Keep decorative and system elements out of app focus order; expose meaningful text where appropriate.

### EMAIL-status — Status bar (system status region)

Nodes: 2:3889, 2:3890, 2:3891, 2:4534, 2:4535, 2:4537, 2:4538, 2:4540, 2:4541. Derived relative box: `{'x': 0, 'y': 0, 'w': 390, 'h': 50}`. Exported layout: `{'mode': 'HORIZONTAL', 'itemSpacing': 0, 'padding': {'t': 0, 'r': 24, 'b': 0, 'l': 24}, 'primaryAxisAlign': 'SPACE_BETWEEN', 'counterAxisAlign': 'CENTER', 'sizingH': 'FILL', 'sizingV': 'FIXED'}`.

Copy: [{"nodeId": "2:3890", "text": "9:41"}]

Appearance and typography: `[{"nodeId": "2:3889"}, {"nodeId": "2:3890", "font": {"family": "Inter", "style": "Semi Bold", "size": 14, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"nodeId": "2:3891"}, {"nodeId": "2:4534"}, {"nodeId": "2:4535"}, {"nodeId": "2:4537"}, {"nodeId": "2:4538"}, {"nodeId": "2:4540"}, {"nodeId": "2:4541"}]`

Resources: `[{"nodeId": "2:4535", "path": "assets/vector.svg", "variants": {}, "availability": "Reference in tree only; asset file not supplied in task evidence."}, {"nodeId": "2:4538", "path": "assets/vector-2.svg", "variants": {}, "availability": "Reference in tree only; asset file not supplied in task evidence."}, {"nodeId": "2:4541", "path": "assets/vector-4.svg", "variants": {}, "availability": "Reference in tree only; asset file not supplied in task evidence."}]`

Accessibility: No accessibility metadata or runtime semantics supplied. Proposal: Keep decorative and system elements out of app focus order; expose meaningful text where appropriate.

### EMAIL-content — Login content (content container)

Nodes: 2:3895. Derived relative box: `{'x': 0, 'y': 50, 'w': 390, 'h': 820}`. Exported layout: `{'mode': 'VERTICAL', 'itemSpacing': 24, 'padding': {'t': 12, 'r': 24, 'b': 16, 'l': 24}, 'primaryAxisAlign': 'MIN', 'counterAxisAlign': 'MIN', 'sizingH': 'FILL', 'sizingV': 'FILL'}`.

Copy: []

Appearance and typography: `[{"nodeId": "2:3895"}]`

Resources: `[]`

Accessibility: No accessibility metadata or runtime semantics supplied. Proposal: Keep decorative and system elements out of app focus order; expose meaningful text where appropriate.

### EMAIL-navigation — Navigation (header layout with balancing spacer)

Nodes: 2:3896. Derived relative box: `{'x': 24, 'y': 62, 'w': 342, 'h': 27}`. Exported layout: `{'mode': 'HORIZONTAL', 'itemSpacing': 0, 'padding': {'t': 0, 'r': 0, 'b': 0, 'l': 0}, 'primaryAxisAlign': 'SPACE_BETWEEN', 'counterAxisAlign': 'CENTER', 'sizingH': 'FILL', 'sizingV': 'HUG'}`.

Copy: []

Appearance and typography: `[{"nodeId": "2:3896"}]`

Resources: `[]`

Accessibility: No accessibility metadata or runtime semantics supplied. Proposal: Keep decorative and system elements out of app focus order; expose meaningful text where appropriate.

### EMAIL-back — arrow-left (back affordance)

Nodes: 2:4543, 2:4544. Derived relative box: `{'x': 24, 'y': 64.5, 'w': 22, 'h': 22}`. Exported layout: `{'mode': 'NONE', 'sizingH': 'FIXED', 'sizingV': 'FIXED'}`.

Copy: []

Appearance and typography: `[{"nodeId": "2:4543"}, {"nodeId": "2:4544"}]`

Resources: `[{"nodeId": "2:4544", "path": "assets/vector-208.svg", "variants": {}, "availability": "Reference in tree only; asset file not supplied in task evidence."}]`

Accessibility: No accessibility metadata or runtime semantics supplied. Proposal: Use meaningful labels and logical reading order; hide decorative imagery/icons; expand small action targets to at least 44pt after design review.

### EMAIL-brand — Brand (branding)

Nodes: 2:3898, 2:4546, 2:4547, 2:3900. Derived relative box: `{'x': 125, 'y': 62, 'w': 140, 'h': 27}`. Exported layout: `{'mode': 'HORIZONTAL', 'itemSpacing': 8, 'padding': {'t': 0, 'r': 0, 'b': 0, 'l': 0}, 'primaryAxisAlign': 'MIN', 'counterAxisAlign': 'CENTER', 'sizingH': 'HUG', 'sizingV': 'HUG'}`.

Copy: [{"nodeId": "2:3900", "text": "field & folk"}]

Appearance and typography: `[{"nodeId": "2:3898"}, {"nodeId": "2:4546"}, {"nodeId": "2:4547"}, {"nodeId": "2:3900", "font": {"family": "Lora", "style": "SemiBold", "size": 21, "weight": 600, "lineHeight": "auto", "letterSpacing": -0.699999988079071, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}]`

Resources: `[{"nodeId": "2:4547", "path": "assets/vector-210.svg", "variants": {}, "availability": "Reference in tree only; asset file not supplied in task evidence."}]`

Accessibility: No accessibility metadata or runtime semantics supplied. Proposal: Keep decorative and system elements out of app focus order; expose meaningful text where appropriate.

### EMAIL-hero — Seasonal harvest (harvest photograph)

Nodes: 2:3902. Derived relative box: `{'x': 24, 'y': 113, 'w': 342, 'h': 142}`. Exported layout: `{'mode': 'NONE', 'sizingH': 'FILL', 'sizingV': 'FIXED'}`.

Copy: []

Appearance and typography: `[{"nodeId": "2:3902", "cornerRadius": 24}]`

Resources: `[{"nodeId": "2:3902", "path": "assets/seasonal-harvest@2x.png", "variants": {"2x": "assets/seasonal-harvest@2x.png", "3x": "assets/seasonal-harvest@3x.png"}, "availability": "Reference in tree only; asset file not supplied in task evidence."}]`

Accessibility: No accessibility metadata or runtime semantics supplied. Proposal: Keep decorative and system elements out of app focus order; expose meaningful text where appropriate.

### EMAIL-intro — Introduction (introductory copy)

Nodes: 2:3903, 2:3904, 2:3905. Derived relative box: `{'x': 24, 'y': 279, 'w': 342, 'h': 70}`. Exported layout: `{'mode': 'VERTICAL', 'itemSpacing': 8, 'padding': {'t': 0, 'r': 0, 'b': 0, 'l': 0}, 'primaryAxisAlign': 'MIN', 'counterAxisAlign': 'MIN', 'sizingH': 'FILL', 'sizingV': 'HUG'}`.

Copy: [{"nodeId": "2:3904", "text": "Welcome back."}, {"nodeId": "2:3905", "text": "Good things are growing. Let’s get you in."}]

Appearance and typography: `[{"nodeId": "2:3903"}, {"nodeId": "2:3904", "font": {"family": "Lora", "style": "Regular", "size": 32, "weight": 400, "lineHeight": "auto", "letterSpacing": -1, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"nodeId": "2:3905", "font": {"family": "Inter", "style": "Regular", "size": 14, "weight": 400, "lineHeight": 21, "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}]`

Resources: `[]`

Accessibility: No accessibility metadata or runtime semantics supplied. Proposal: Keep decorative and system elements out of app focus order; expose meaningful text where appropriate.

### EMAIL-method — Login method (segmented selector container)

Nodes: 2:3906. Derived relative box: `{'x': 24, 'y': 373, 'w': 342, 'h': 46}`. Exported layout: `{'mode': 'HORIZONTAL', 'itemSpacing': 4, 'padding': {'t': 4, 'r': 4, 'b': 4, 'l': 4}, 'primaryAxisAlign': 'MIN', 'counterAxisAlign': 'MIN', 'sizingH': 'FILL', 'sizingV': 'FIXED'}`.

Copy: []

Appearance and typography: `[{"nodeId": "2:3906", "fills": [{"hex": "#f1f0e6", "opacity": 1}], "cornerRadius": 12}]`

Resources: `[]`

Accessibility: No accessibility metadata or runtime semantics supplied. Proposal: Keep decorative and system elements out of app focus order; expose meaningful text where appropriate.

### EMAIL-email-tab — Method tab (selected method tab)

Nodes: 2:3907, 2:3908. Derived relative box: `{'x': 28, 'y': 377, 'w': 165, 'h': 38}`. Exported layout: `{'mode': 'HORIZONTAL', 'itemSpacing': 0, 'padding': {'t': 0, 'r': 0, 'b': 0, 'l': 0}, 'primaryAxisAlign': 'CENTER', 'counterAxisAlign': 'CENTER', 'sizingH': 'FILL', 'sizingV': 'FILL'}`.

Copy: [{"nodeId": "2:3908", "text": "Email"}]

Appearance and typography: `[{"nodeId": "2:3907", "fills": [{"hex": "#ffffff", "opacity": 1}], "cornerRadius": 9}, {"nodeId": "2:3908", "font": {"family": "Inter", "style": "Semi Bold", "size": 13, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}]`

Resources: `[]`

Accessibility: No accessibility metadata or runtime semantics supplied. Proposal: Use meaningful labels and logical reading order; hide decorative imagery/icons; expand small action targets to at least 44pt after design review.

### EMAIL-phone-tab — Method tab (unselected method tab)

Nodes: 2:3909, 2:3910. Derived relative box: `{'x': 197, 'y': 377, 'w': 165, 'h': 38}`. Exported layout: `{'mode': 'HORIZONTAL', 'itemSpacing': 0, 'padding': {'t': 0, 'r': 0, 'b': 0, 'l': 0}, 'primaryAxisAlign': 'CENTER', 'counterAxisAlign': 'CENTER', 'sizingH': 'FILL', 'sizingV': 'FILL'}`.

Copy: [{"nodeId": "2:3910", "text": "Phone"}]

Appearance and typography: `[{"nodeId": "2:3909", "fills": [{"hex": "#f1f0e6", "opacity": 1}], "cornerRadius": 9}, {"nodeId": "2:3910", "font": {"family": "Inter", "style": "Regular", "size": 13, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}]`

Resources: `[]`

Accessibility: No accessibility metadata or runtime semantics supplied. Proposal: Use meaningful labels and logical reading order; hide decorative imagery/icons; expand small action targets to at least 44pt after design review.

### EMAIL-credentials — Email credentials (credentials container)

Nodes: 2:3911. Derived relative box: `{'x': 24, 'y': 443, 'w': 342, 'h': 201}`. Exported layout: `{'mode': 'VERTICAL', 'itemSpacing': 18, 'padding': {'t': 0, 'r': 0, 'b': 0, 'l': 0}, 'primaryAxisAlign': 'MIN', 'counterAxisAlign': 'MIN', 'sizingH': 'FILL', 'sizingV': 'HUG'}`.

Copy: []

Appearance and typography: `[{"nodeId": "2:3911"}]`

Resources: `[]`

Accessibility: No accessibility metadata or runtime semantics supplied. Proposal: Keep decorative and system elements out of app focus order; expose meaningful text where appropriate.

### EMAIL-email — Form field (email field)

Nodes: 2:3912, 2:3913, 2:3914, 2:4549, 2:4550, 2:3916. Derived relative box: `{'x': 24, 'y': 443, 'w': 342, 'h': 75}`. Exported layout: `{'mode': 'VERTICAL', 'itemSpacing': 8, 'padding': {'t': 0, 'r': 0, 'b': 0, 'l': 0}, 'primaryAxisAlign': 'MIN', 'counterAxisAlign': 'MIN', 'sizingH': 'FILL', 'sizingV': 'HUG'}`.

Copy: [{"nodeId": "2:3913", "text": "Email address"}, {"nodeId": "2:3916", "text": "emma.wilson@email.com"}]

Appearance and typography: `[{"nodeId": "2:3912"}, {"nodeId": "2:3913", "font": {"family": "Inter", "style": "Semi Bold", "size": 12, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"nodeId": "2:3914", "fills": [{"hex": "#ffffff", "opacity": 1}], "strokes": [{"hex": "#e1e4d8", "opacity": 1}], "strokeWeight": 1, "cornerRadius": 12}, {"nodeId": "2:4549"}, {"nodeId": "2:4550"}, {"nodeId": "2:3916", "font": {"family": "Inter", "style": "Regular", "size": 14, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}]`

Resources: `[{"nodeId": "2:4550", "path": "assets/vector-228.svg", "variants": {}, "availability": "Reference in tree only; asset file not supplied in task evidence."}]`

Accessibility: No accessibility metadata or runtime semantics supplied. Proposal: Use meaningful labels and logical reading order; hide decorative imagery/icons; expand small action targets to at least 44pt after design review.

### EMAIL-password — Form field (password field)

Nodes: 2:3917, 2:3918, 2:3919, 2:4552, 2:4553, 2:3921, 2:4555, 2:4556. Derived relative box: `{'x': 24, 'y': 536, 'w': 342, 'h': 75}`. Exported layout: `{'mode': 'VERTICAL', 'itemSpacing': 8, 'padding': {'t': 0, 'r': 0, 'b': 0, 'l': 0}, 'primaryAxisAlign': 'MIN', 'counterAxisAlign': 'MIN', 'sizingH': 'FILL', 'sizingV': 'HUG'}`.

Copy: [{"nodeId": "2:3918", "text": "Password"}, {"nodeId": "2:3921", "text": "••••••••••"}]

Appearance and typography: `[{"nodeId": "2:3917"}, {"nodeId": "2:3918", "font": {"family": "Inter", "style": "Semi Bold", "size": 12, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"nodeId": "2:3919", "fills": [{"hex": "#ffffff", "opacity": 1}], "strokes": [{"hex": "#e1e4d8", "opacity": 1}], "strokeWeight": 1, "cornerRadius": 12}, {"nodeId": "2:4552"}, {"nodeId": "2:4553"}, {"nodeId": "2:3921", "font": {"family": "Inter", "style": "Regular", "size": 14, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"nodeId": "2:4555"}, {"nodeId": "2:4556"}]`

Resources: `[{"nodeId": "2:4553", "path": "assets/vector-190.svg", "variants": {}, "availability": "Reference in tree only; asset file not supplied in task evidence."}, {"nodeId": "2:4556", "path": "assets/vector-192.svg", "variants": {}, "availability": "Reference in tree only; asset file not supplied in task evidence."}]`

Accessibility: No accessibility metadata or runtime semantics supplied. Proposal: Use meaningful labels and logical reading order; hide decorative imagery/icons; expand small action targets to at least 44pt after design review.

### EMAIL-visibility — eye-off (password visibility affordance)

Nodes: 2:4555, 2:4556. Derived relative box: `{'x': 332, 'y': 576, 'w': 18, 'h': 18}`. Exported layout: `{'mode': 'NONE', 'sizingH': 'FIXED', 'sizingV': 'FIXED'}`.

Copy: []

Appearance and typography: `[{"nodeId": "2:4555"}, {"nodeId": "2:4556"}]`

Resources: `[{"nodeId": "2:4556", "path": "assets/vector-192.svg", "variants": {}, "availability": "Reference in tree only; asset file not supplied in task evidence."}]`

Accessibility: No accessibility metadata or runtime semantics supplied. Proposal: Use meaningful labels and logical reading order; hide decorative imagery/icons; expand small action targets to at least 44pt after design review.

### EMAIL-forgot — Forgot password (recovery link affordance)

Nodes: 2:3923. Derived relative box: `{'x': 24, 'y': 629, 'w': 342, 'h': 15}`. Exported layout: `{}`.

Copy: [{"nodeId": "2:3923", "text": "Forgot password?"}]

Appearance and typography: `[{"nodeId": "2:3923", "font": {"family": "Inter", "style": "Semi Bold", "size": 12, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "RIGHT"}, "color": {"hex": "#315d3d", "opacity": 1}}]`

Resources: `[]`

Accessibility: No accessibility metadata or runtime semantics supplied. Proposal: Use meaningful labels and logical reading order; hide decorative imagery/icons; expand small action targets to at least 44pt after design review.

### EMAIL-login — Button (primary action)

Nodes: 2:3924, 2:3925, 2:4558, 2:4559. Derived relative box: `{'x': 24, 'y': 668, 'w': 342, 'h': 52}`. Exported layout: `{'mode': 'HORIZONTAL', 'itemSpacing': 9, 'padding': {'t': 0, 'r': 0, 'b': 0, 'l': 0}, 'primaryAxisAlign': 'CENTER', 'counterAxisAlign': 'CENTER', 'sizingH': 'FILL', 'sizingV': 'FIXED'}`.

Copy: [{"nodeId": "2:3925", "text": "Log in"}]

Appearance and typography: `[{"nodeId": "2:3924", "fills": [{"hex": "#315d3d", "opacity": 1}], "strokes": [{"hex": "#315d3d", "opacity": 1}], "strokeWeight": 0, "cornerRadius": 12}, {"nodeId": "2:3925", "font": {"family": "Inter", "style": "Semi Bold", "size": 14, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#faf8f1", "opacity": 1}}, {"nodeId": "2:4558"}, {"nodeId": "2:4559"}]`

Resources: `[{"nodeId": "2:4559", "path": "assets/vector-36.svg", "variants": {}, "availability": "Reference in tree only; asset file not supplied in task evidence."}]`

Accessibility: No accessibility metadata or runtime semantics supplied. Proposal: Use meaningful labels and logical reading order; hide decorative imagery/icons; expand small action targets to at least 44pt after design review.

### EMAIL-account — Account prompt (account footer container)

Nodes: 2:3927. Derived relative box: `{'x': 24, 'y': 744, 'w': 342, 'h': 49}`. Exported layout: `{'mode': 'VERTICAL', 'itemSpacing': 18, 'padding': {'t': 0, 'r': 0, 'b': 0, 'l': 0}, 'primaryAxisAlign': 'MIN', 'counterAxisAlign': 'CENTER', 'sizingH': 'FILL', 'sizingV': 'HUG'}`.

Copy: []

Appearance and typography: `[{"nodeId": "2:3927"}]`

Resources: `[]`

Accessibility: No accessibility metadata or runtime semantics supplied. Proposal: Keep decorative and system elements out of app focus order; expose meaningful text where appropriate.

### EMAIL-signup — Sign up link (account creation link affordance)

Nodes: 2:3928. Derived relative box: `{'x': 82.5, 'y': 744, 'w': 225, 'h': 16}`. Exported layout: `{}`.

Copy: [{"nodeId": "2:3928", "text": "New to the farm? Create an account"}]

Appearance and typography: `[{"nodeId": "2:3928", "font": {"family": "", "style": "", "size": 13, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}}]`

Resources: `[]`

Accessibility: No accessibility metadata or runtime semantics supplied. Proposal: Use meaningful labels and logical reading order; hide decorative imagery/icons; expand small action targets to at least 44pt after design review.

### EMAIL-trust — Trust message (trust message)

Nodes: 2:3929, 2:4561, 2:4562, 2:3931. Derived relative box: `{'x': 92, 'y': 778, 'w': 206, 'h': 15}`. Exported layout: `{'mode': 'HORIZONTAL', 'itemSpacing': 6, 'padding': {'t': 0, 'r': 0, 'b': 0, 'l': 0}, 'primaryAxisAlign': 'MIN', 'counterAxisAlign': 'CENTER', 'sizingH': 'HUG', 'sizingV': 'HUG'}`.

Copy: [{"nodeId": "2:3931", "text": "Your information stays safe with us."}]

Appearance and typography: `[{"nodeId": "2:3929"}, {"nodeId": "2:4561"}, {"nodeId": "2:4562"}, {"nodeId": "2:3931", "font": {"family": "Inter", "style": "Regular", "size": 11, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}]`

Resources: `[{"nodeId": "2:4562", "path": "assets/vector-236.svg", "variants": {}, "availability": "Reference in tree only; asset file not supplied in task evidence."}]`

Accessibility: No accessibility metadata or runtime semantics supplied. Proposal: Keep decorative and system elements out of app focus order; expose meaningful text where appropriate.

### EMAIL-home — Home indicator (system home indicator region)

Nodes: 2:3932, 2:3933. Derived relative box: `{'x': 0, 'y': 870, 'w': 390, 'h': 30}`. Exported layout: `{'mode': 'HORIZONTAL', 'itemSpacing': 0, 'padding': {'t': 0, 'r': 0, 'b': 8, 'l': 0}, 'primaryAxisAlign': 'CENTER', 'counterAxisAlign': 'MAX', 'sizingH': 'FILL', 'sizingV': 'FIXED'}`.

Copy: []

Appearance and typography: `[{"nodeId": "2:3932"}, {"nodeId": "2:3933", "fills": [{"hex": "#263c2d", "opacity": 1}], "cornerRadius": 100}]`

Resources: `[]`

Accessibility: No accessibility metadata or runtime semantics supplied. Proposal: Keep decorative and system elements out of app focus order; expose meaningful text where appropriate.

## Requirements and acceptance criteria

REQ-EMAIL-01 / AC-EMAIL-01: Given the matching reference state, when displayed at 390 × 900, then all listed components, exact copy, colors, fonts, geometry and asset appearance match the source. Covers every component.

REQ-EMAIL-02 / AC-EMAIL-02: Given the supplied state, when examining method tabs and credentials, then Email has the selected visual treatment, Phone is muted, the supplied email is visible and the password is represented by ten dots. This does not prescribe production defaults.

REQ-EMAIL-03: Resolve each action and state contract before behavioral implementation acceptance. There is no approved navigation acceptance criterion.

Proposed AC-EMAIL-03: After accessibility and responsive requirements are approved, verify semantic labels, selected/secure states, focus order, accessible targets and keyboard/device behavior with the proposed UI cases.

## Flow inventory

- Tap arrow-left [EMAIL-back]: destination **unknown**, sourceKind **unknown**; visible node evidence only. Guard and back behavior unknown.
- Tap Method tab [EMAIL-email-tab]: destination **unknown**, sourceKind **unknown**; visible node evidence only. Guard and back behavior unknown.
- Tap Method tab [EMAIL-phone-tab]: destination **unknown**, sourceKind **unknown**; visible node evidence only. Guard and back behavior unknown.
- Edit/focus Form field [EMAIL-email]: destination **unknown**, sourceKind **unknown**; visible node evidence only. Guard and back behavior unknown.
- Edit/focus Form field [EMAIL-password]: destination **unknown**, sourceKind **unknown**; visible node evidence only. Guard and back behavior unknown.
- Tap eye-off [EMAIL-visibility]: destination **unknown**, sourceKind **unknown**; visible node evidence only. Guard and back behavior unknown.
- Tap Forgot password [EMAIL-forgot]: destination **unknown**, sourceKind **unknown**; visible node evidence only. Guard and back behavior unknown.
- Tap Button [EMAIL-login]: destination **unknown**, sourceKind **unknown**; visible node evidence only. Guard and back behavior unknown.
- Tap Sign up link [EMAIL-signup]: destination **unknown**, sourceKind **unknown**; visible node evidence only. Guard and back behavior unknown.

## Questions

- What is the destination and back behavior of the back arrow, Phone tab, recovery and Create an account actions?
- What does tapping selected Email do, and are entered credentials preserved when switching methods?
- Is the email shown example content, placeholder, prefilled account data, or a required initial value? What is the empty state?
- Does eye-off toggle visibility? What are the exposed/hidden icon states and accessibility announcements?
- What are approved email/password validation rules, whitespace handling, button enabled rules and exact error copy?
- What API, request/response and authentication failure contracts apply? What is the success destination and session storage policy?
- What are loading, repeat-tap, offline, timeout, cancellation, retry and lifecycle policies?
- What devices, keyboard avoidance, scrolling, Dynamic Type, themes and locales are supported?
- What are the mixed typography/color spans for the signup sentence? The tree omits family/style/color; screenshot shows a muted prefix and green emphasized action.
- Can original SVGs, harvest variants and licensed fonts be supplied, and what is the exact image crop/content mode?
- Are analytics required? None have been approved.

## Implementation notes and impacts

Proposed implementation separation: reference view/resources, presentation state and injected authentication/routing interfaces. This is architecture advice, not approved stack selection. Preserve Inter/Lora typography and resource references; obtain original assets and missing mixed-text spans. No screenshot copy may be used as a fake app capture.

API impact: unknown; authentication is suggested by the screen, but no endpoint contract exists. Data impact: unknown credential/session ownership and retention. Security impact: unknown authentication/storage contract; proposed secure input and secret exclusion require implementation review. Environment impact: unknown backend and native execution environments. No analytics scope is approved.

Out of scope for this draft: remote issue creation, app implementation, deciding downstream destinations, adding analytics, and claiming executed tests. Dependencies: behavior answers, original assets/fonts, supported device/locale/theme decisions and an app implementation.

## Test specifications — not execution receipts

### Unit cases

**UT-EMAIL-001 — Reference presentation model preserves observed copy and selected appearance** (observed; initial-state)
Components: EMAIL-intro, EMAIL-brand, EMAIL-email-tab, EMAIL-phone-tab, EMAIL-email, EMAIL-password, EMAIL-login, EMAIL-signup, EMAIL-trust. Preconditions: Reference design model available; no app launch state asserted.

1. Build reference-state presentation model.
2. Compare source strings and selected-style tokens with source nodes.

Expected:
- Exact supplied copy is preserved; Email uses white/semibold green appearance and Phone muted appearance.
- Example email and masked dots are reference evidence; production initialization is unresolved.

**UT-EMAIL-002 — Validation boundaries pending agreement** (proposed; validation)
Components: EMAIL-email, EMAIL-password, EMAIL-login. Preconditions: Future implementation and approved behavior contract available; case is specified, not executed.

1. After validation approval, parameterize empty, malformed, valid and whitespace email; empty and boundary passwords.
2. Submit each vector.

Expected:
- Results match the approved rules and exact messages; rules are currently unknown.

**UT-EMAIL-003 — Submission success and failure contracts pending agreement** (proposed; errors, navigation)
Components: EMAIL-email, EMAIL-password, EMAIL-login. Preconditions: Future implementation and approved behavior contract available; case is specified, not executed.

1. Inject service doubles for approved success, invalid credentials, timeout, offline and server error.
2. Submit and inspect emitted state/actions.

Expected:
- States, requests, retries and destination match approved API/routing contracts; none are supplied.
- Credential secrets are excluded from diagnostics under an approved security policy.

**UT-EMAIL-004 — Rapid submission and loading policy pending agreement** (proposed; rapid-tap)
Components: EMAIL-login. Preconditions: Future implementation and approved behavior contract available; case is specified, not executed.

1. Use a delayed service double.
2. Tap repeatedly during pending request.

Expected:
- Request count and loading/enabled state conform to the agreed repeat-tap policy; single-flight is a proposal, not a sourced requirement.

**UT-EMAIL-005 — Visibility and method state pending agreement** (proposed; initial-state, navigation)
Components: EMAIL-email-tab, EMAIL-phone-tab, EMAIL-password, EMAIL-visibility. Preconditions: Future implementation and approved behavior contract available; case is specified, not executed.

1. Enter test credentials.
2. Activate visibility and alternate method; return to Email.

Expected:
- Visibility, selected state and field retention match approved policy; all are unresolved.

**UT-EMAIL-006 — Lifecycle and navigation ownership pending agreement** (proposed; navigation, lifecycle)
Components: EMAIL-back, EMAIL-forgot, EMAIL-signup, EMAIL-login. Preconditions: Future implementation and approved behavior contract available; case is specified, not executed.

1. Inject route spy.
2. Activate each action and simulate dismiss/reappear with pending work.

Expected:
- Only approved route events occur.
- Cancellation, state restoration and back behavior match the agreed lifecycle contract.

### UI cases

**UI-EMAIL-001 — Reference anatomy: Login with email** (observed; presence, visual)
Components: EMAIL-screen. Preconditions: Reference-state app capture required; no implementation or executed capture supplied.

1. Present the matching 390 × 900 reference state.
2. Compare geometry, exact copy, typography, colors and resources with listed source nodes.

Expected:
- Component matches its exported source geometry and observed appearance.
- Referenced assets match the supplied screenshot appearance; original asset/crop verification remains blocked until files are available.

**UI-EMAIL-002 — Reference anatomy: Status bar** (observed; presence, visual)
Components: EMAIL-status. Preconditions: Reference-state app capture required; no implementation or executed capture supplied.

1. Present the matching 390 × 900 reference state.
2. Compare geometry, exact copy, typography, colors and resources with listed source nodes.

Expected:
- Component matches its exported source geometry and observed appearance.
- Referenced assets match the supplied screenshot appearance; original asset/crop verification remains blocked until files are available.

**UI-EMAIL-003 — Reference anatomy: Login content** (observed; presence, visual)
Components: EMAIL-content. Preconditions: Reference-state app capture required; no implementation or executed capture supplied.

1. Present the matching 390 × 900 reference state.
2. Compare geometry, exact copy, typography, colors and resources with listed source nodes.

Expected:
- Component matches its exported source geometry and observed appearance.
- Referenced assets match the supplied screenshot appearance; original asset/crop verification remains blocked until files are available.

**UI-EMAIL-004 — Reference anatomy: Navigation** (observed; presence, visual)
Components: EMAIL-navigation. Preconditions: Reference-state app capture required; no implementation or executed capture supplied.

1. Present the matching 390 × 900 reference state.
2. Compare geometry, exact copy, typography, colors and resources with listed source nodes.

Expected:
- Component matches its exported source geometry and observed appearance.
- Referenced assets match the supplied screenshot appearance; original asset/crop verification remains blocked until files are available.

**UI-EMAIL-005 — Reference anatomy: arrow-left** (observed; presence, visual)
Components: EMAIL-back. Preconditions: Reference-state app capture required; no implementation or executed capture supplied.

1. Present the matching 390 × 900 reference state.
2. Compare geometry, exact copy, typography, colors and resources with listed source nodes.

Expected:
- Component matches its exported source geometry and observed appearance.
- Referenced assets match the supplied screenshot appearance; original asset/crop verification remains blocked until files are available.

**UI-EMAIL-006 — Reference anatomy: Brand** (observed; presence, visual)
Components: EMAIL-brand. Preconditions: Reference-state app capture required; no implementation or executed capture supplied.

1. Present the matching 390 × 900 reference state.
2. Compare geometry, exact copy, typography, colors and resources with listed source nodes.

Expected:
- Component matches its exported source geometry and observed appearance.
- Referenced assets match the supplied screenshot appearance; original asset/crop verification remains blocked until files are available.

**UI-EMAIL-007 — Reference anatomy: Seasonal harvest** (observed; presence, visual)
Components: EMAIL-hero. Preconditions: Reference-state app capture required; no implementation or executed capture supplied.

1. Present the matching 390 × 900 reference state.
2. Compare geometry, exact copy, typography, colors and resources with listed source nodes.

Expected:
- Component matches its exported source geometry and observed appearance.
- Referenced assets match the supplied screenshot appearance; original asset/crop verification remains blocked until files are available.

**UI-EMAIL-008 — Reference anatomy: Introduction** (observed; presence, visual)
Components: EMAIL-intro. Preconditions: Reference-state app capture required; no implementation or executed capture supplied.

1. Present the matching 390 × 900 reference state.
2. Compare geometry, exact copy, typography, colors and resources with listed source nodes.

Expected:
- Component matches its exported source geometry and observed appearance.
- Referenced assets match the supplied screenshot appearance; original asset/crop verification remains blocked until files are available.

**UI-EMAIL-009 — Reference anatomy: Login method** (observed; presence, visual)
Components: EMAIL-method. Preconditions: Reference-state app capture required; no implementation or executed capture supplied.

1. Present the matching 390 × 900 reference state.
2. Compare geometry, exact copy, typography, colors and resources with listed source nodes.

Expected:
- Component matches its exported source geometry and observed appearance.
- Referenced assets match the supplied screenshot appearance; original asset/crop verification remains blocked until files are available.

**UI-EMAIL-010 — Reference anatomy: Method tab** (observed; presence, visual)
Components: EMAIL-email-tab. Preconditions: Reference-state app capture required; no implementation or executed capture supplied.

1. Present the matching 390 × 900 reference state.
2. Compare geometry, exact copy, typography, colors and resources with listed source nodes.

Expected:
- Component matches its exported source geometry and observed appearance.
- Referenced assets match the supplied screenshot appearance; original asset/crop verification remains blocked until files are available.

**UI-EMAIL-011 — Reference anatomy: Method tab** (observed; presence, visual)
Components: EMAIL-phone-tab. Preconditions: Reference-state app capture required; no implementation or executed capture supplied.

1. Present the matching 390 × 900 reference state.
2. Compare geometry, exact copy, typography, colors and resources with listed source nodes.

Expected:
- Component matches its exported source geometry and observed appearance.
- Referenced assets match the supplied screenshot appearance; original asset/crop verification remains blocked until files are available.

**UI-EMAIL-012 — Reference anatomy: Email credentials** (observed; presence, visual)
Components: EMAIL-credentials. Preconditions: Reference-state app capture required; no implementation or executed capture supplied.

1. Present the matching 390 × 900 reference state.
2. Compare geometry, exact copy, typography, colors and resources with listed source nodes.

Expected:
- Component matches its exported source geometry and observed appearance.
- Referenced assets match the supplied screenshot appearance; original asset/crop verification remains blocked until files are available.

**UI-EMAIL-013 — Reference anatomy: Form field** (observed; presence, visual)
Components: EMAIL-email. Preconditions: Reference-state app capture required; no implementation or executed capture supplied.

1. Present the matching 390 × 900 reference state.
2. Compare geometry, exact copy, typography, colors and resources with listed source nodes.

Expected:
- Component matches its exported source geometry and observed appearance.
- Referenced assets match the supplied screenshot appearance; original asset/crop verification remains blocked until files are available.

**UI-EMAIL-014 — Reference anatomy: Form field** (observed; presence, visual)
Components: EMAIL-password. Preconditions: Reference-state app capture required; no implementation or executed capture supplied.

1. Present the matching 390 × 900 reference state.
2. Compare geometry, exact copy, typography, colors and resources with listed source nodes.

Expected:
- Component matches its exported source geometry and observed appearance.
- Referenced assets match the supplied screenshot appearance; original asset/crop verification remains blocked until files are available.

**UI-EMAIL-015 — Reference anatomy: eye-off** (observed; presence, visual)
Components: EMAIL-visibility. Preconditions: Reference-state app capture required; no implementation or executed capture supplied.

1. Present the matching 390 × 900 reference state.
2. Compare geometry, exact copy, typography, colors and resources with listed source nodes.

Expected:
- Component matches its exported source geometry and observed appearance.
- Referenced assets match the supplied screenshot appearance; original asset/crop verification remains blocked until files are available.

**UI-EMAIL-016 — Reference anatomy: Forgot password** (observed; presence, visual)
Components: EMAIL-forgot. Preconditions: Reference-state app capture required; no implementation or executed capture supplied.

1. Present the matching 390 × 900 reference state.
2. Compare geometry, exact copy, typography, colors and resources with listed source nodes.

Expected:
- Component matches its exported source geometry and observed appearance.
- Referenced assets match the supplied screenshot appearance; original asset/crop verification remains blocked until files are available.

**UI-EMAIL-017 — Reference anatomy: Button** (observed; presence, visual)
Components: EMAIL-login. Preconditions: Reference-state app capture required; no implementation or executed capture supplied.

1. Present the matching 390 × 900 reference state.
2. Compare geometry, exact copy, typography, colors and resources with listed source nodes.

Expected:
- Component matches its exported source geometry and observed appearance.
- Referenced assets match the supplied screenshot appearance; original asset/crop verification remains blocked until files are available.

**UI-EMAIL-018 — Reference anatomy: Account prompt** (observed; presence, visual)
Components: EMAIL-account. Preconditions: Reference-state app capture required; no implementation or executed capture supplied.

1. Present the matching 390 × 900 reference state.
2. Compare geometry, exact copy, typography, colors and resources with listed source nodes.

Expected:
- Component matches its exported source geometry and observed appearance.
- Referenced assets match the supplied screenshot appearance; original asset/crop verification remains blocked until files are available.

**UI-EMAIL-019 — Reference anatomy: Sign up link** (observed; presence, visual)
Components: EMAIL-signup. Preconditions: Reference-state app capture required; no implementation or executed capture supplied.

1. Present the matching 390 × 900 reference state.
2. Compare geometry, exact copy, typography, colors and resources with listed source nodes.

Expected:
- Component matches its exported source geometry and observed appearance.
- Referenced assets match the supplied screenshot appearance; original asset/crop verification remains blocked until files are available.

**UI-EMAIL-020 — Reference anatomy: Trust message** (observed; presence, visual)
Components: EMAIL-trust. Preconditions: Reference-state app capture required; no implementation or executed capture supplied.

1. Present the matching 390 × 900 reference state.
2. Compare geometry, exact copy, typography, colors and resources with listed source nodes.

Expected:
- Component matches its exported source geometry and observed appearance.
- Referenced assets match the supplied screenshot appearance; original asset/crop verification remains blocked until files are available.

**UI-EMAIL-021 — Reference anatomy: Home indicator** (observed; presence, visual)
Components: EMAIL-home. Preconditions: Reference-state app capture required; no implementation or executed capture supplied.

1. Present the matching 390 × 900 reference state.
2. Compare geometry, exact copy, typography, colors and resources with listed source nodes.

Expected:
- Component matches its exported source geometry and observed appearance.
- Referenced assets match the supplied screenshot appearance; original asset/crop verification remains blocked until files are available.

**UI-EMAIL-022 — All affordances have unresolved behavior coverage** (proposed; navigation)
Components: EMAIL-back, EMAIL-email-tab, EMAIL-phone-tab, EMAIL-email, EMAIL-password, EMAIL-visibility, EMAIL-forgot, EMAIL-login, EMAIL-signup. Preconditions: Future implementation and approved behavior contract available; case is specified, not executed.

1. After contracts are approved, focus/edit fields and activate each visible affordance.
2. Check each approved destination/state and return behavior.

Expected:
- Every action matches its approved contract; no route may be asserted from the static screenshot.

**UI-EMAIL-023 — Credential negative, loading and repeat-tap states** (proposed; validation, errors, rapid-tap)
Components: EMAIL-email, EMAIL-password, EMAIL-login. Preconditions: Future implementation and approved behavior contract available; case is specified, not executed.

1. After approval, submit empty/malformed/invalid credentials and inject offline/server failure.
2. Submit with delayed response and tap repeatedly.

Expected:
- Validation/error copy and loading appearance match approved designs.
- Repeat submission behavior matches the approved policy.

**UI-EMAIL-024 — VoiceOver and accessible targets** (proposed; accessibility)
Components: EMAIL-back, EMAIL-brand, EMAIL-hero, EMAIL-intro, EMAIL-email-tab, EMAIL-phone-tab, EMAIL-email, EMAIL-password, EMAIL-visibility, EMAIL-forgot, EMAIL-login, EMAIL-signup, EMAIL-trust. Preconditions: Future implementation and approved behavior contract available; case is specified, not executed.

1. Run VoiceOver through approved reading order.
2. Inspect labels, selected tab state, secure text semantics and action target sizes.

Expected:
- Proposed: meaningful labels, selected state and secure input semantics are announced.
- Proposed: decorative icons/image do not duplicate focus and small targets are expanded to accessible sizes; confirm these requirements before adoption.

**UI-EMAIL-025 — Device size, keyboard and text scaling** (proposed; responsive)
Components: EMAIL-screen, EMAIL-status, EMAIL-content, EMAIL-navigation, EMAIL-hero, EMAIL-intro, EMAIL-method, EMAIL-credentials, EMAIL-account, EMAIL-home. Preconditions: Future implementation and approved behavior contract available; case is specified, not executed.

1. After supported device/text scales are approved, capture small and large devices and largest approved text setting.
2. Focus each field and display keyboard.

Expected:
- No clipping/overlap; focused fields and actions remain reachable according to approved scroll/keyboard behavior.
- Content respects system safe areas; responsive rules remain proposals.

## Definition of done

Source IDs and exact observed anatomy remain traceable; all component visual cases pass against a real matching app capture; missing behavior decisions are explicitly approved before converting proposed cases into acceptance obligations; actual unit/UI execution reports and screenshot comparison metrics are attached; unresolved fidelity differences are fixed. Jira creation/read-back and native test execution are not completed by this draft.

## Evidence and limits

- `evaluations/tasks/email-login/design.json` SHA-256 `a3602c71be6d421ea49255fe53716dc3e93844342e4db7404d30445dbcf3ca56`
- `evaluations/tasks/email-login/design.png` SHA-256 `1e3c00b80c95a44b526b057c5c03e14661ac3aae6ddfbb5d0e744efe86f15751`
- Offline supplied export and screenshot inspected; no authenticated Figma/prototype/API/Jira access attempted or evidenced.
- No run/agent manifest supplied; workflow transactions were not started and shared state was not modified.
- No app capture, simulator, executed unit/UI tests or pixel comparison available; design-fidelity outcome is not-run.
- No remote writes, app source changes, approved routes or analytics.
- Signup mixed styling visually observed, but exact text span metadata absent.
