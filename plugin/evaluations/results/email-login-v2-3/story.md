# Draft Jira story — Email login screen

As a returning Field & Folk customer, I want an email login interface so I can provide credentials. Authentication and routing remain unresolved; this draft is reviewable documentation, not an approved implementation contract.

**Design:** Page 1 / Login with email / node `2:3888`; 390×900 reference. Screenshot visually inspected. Exact source geometry and node typography are retained in result.json.

## Scope and acceptance criteria

1. Given the supplied reference state, render every listed component with the exported copy, typography, colors, asset references and geometry.
2. Preserve the selected Email appearance, observed example email and ten masked glyphs as design evidence; do not treat them as production credentials or approved initial data.
3. Keep all nine interaction destinations unknown until decisions are supplied.
4. Preserve status/home regions, content spacing, harvest crop appearance and signup mixed visual emphasis; unresolved asset/crop/font metadata must be resolved before fidelity approval.
5. Proposed runtime and accessibility cases below need product approval; no execution or measured fidelity is claimed.

## Component specification

### emailLogin.screen — Login with email

**Role:** screen background; **nodes:** 2:3888.
**Layout:** {"sourceBox": {"x": 275, "y": -450, "w": 390, "h": 900}, "sourceLayout": {"mode": "VERTICAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenRelativeBox": {"x": 0, "y": 0, "w": 390, "h": 900}, "derivation": "Derived by subtracting root origin (275,-450); source units preserved; not responsive behavior."}
**Copy:** []
**Resources:** None exported for this boundary.
**Appearance:** {"sourceNodeDetails": [{"nodeId": "2:3888", "name": "Login with email", "box": {"x": 275, "y": -450, "w": 390, "h": 900}, "appearance": {"fills": [{"hex": "#faf8f1", "opacity": 1}]}, "layout": {"mode": "VERTICAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FIXED", "sizingV": "FIXED"}}]}
**Accessibility:** {"observed": "No exported accessibility metadata or verified runtime semantics.", "proposed": "Decorative icons/spacers should not create duplicate VoiceOver stops; confirm image description and system ownership."}

### emailLogin.status — Status bar

**Role:** system status region; **nodes:** 2:3889, 2:3890, 2:3891, 2:4534, 2:4535, 2:4537, 2:4538, 2:4540, 2:4541.
**Layout:** {"sourceBox": {"x": 275, "y": -450, "w": 390, "h": 50}, "sourceLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 24, "b": 0, "l": 24}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedScreenRelativeBox": {"x": 0, "y": 0, "w": 390, "h": 50}, "derivation": "Derived by subtracting root origin (275,-450); source units preserved; not responsive behavior."}
**Copy:** ["9:41"]
**Resources:** assets/vector.svg, assets/vector-2.svg, assets/vector-4.svg
**Appearance:** {"sourceNodeDetails": [{"nodeId": "2:3889", "name": "Status bar", "box": {"x": 275, "y": -450, "w": 390, "h": 50}, "appearance": {}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 24, "b": 0, "l": 24}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}}, {"nodeId": "2:3890", "name": "Time", "box": {"x": 299, "y": -433.5, "w": 30, "h": 17}, "appearance": {"font": {"family": "Inter", "style": "Semi Bold", "size": 14, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, "layout": {}}, {"nodeId": "2:3891", "name": "Device status", "box": {"x": 572, "y": -433.5, "w": 69, "h": 17}, "appearance": {}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 5, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}}, {"nodeId": "2:4534", "name": "ios-signal", "box": {"x": 572, "y": -433.5, "w": 17, "h": 17}, "appearance": {}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4535", "name": "Vector", "box": {"x": 572, "y": -429.77191162109375, "w": 16.31999969482422, "h": 10.393799781799316}, "appearance": {}, "layout": {}}, {"nodeId": "2:4537", "name": "ios-wifi-signal", "box": {"x": 594, "y": -433.5, "w": 17, "h": 17}, "appearance": {}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4538", "name": "Vector", "box": {"x": 594.8499755859375, "y": -430.6643981933594, "w": 14.570448875427246, "h": 10.479022979736328}, "appearance": {}, "layout": {}}, {"nodeId": "2:4540", "name": "ios-battery-full", "box": {"x": 616, "y": -433.5, "w": 25, "h": 17}, "appearance": {}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4541", "name": "Vector", "box": {"x": 616, "y": -430.1000061035156, "w": 24.400089263916016, "h": 11.050000190734863}, "appearance": {}, "layout": {}}]}
**Accessibility:** {"observed": "No exported accessibility metadata or verified runtime semantics.", "proposed": "Decorative icons/spacers should not create duplicate VoiceOver stops; confirm image description and system ownership."}

### emailLogin.content — Login content

**Role:** content layout; **nodes:** 2:3895.
**Layout:** {"sourceBox": {"x": 275, "y": -400, "w": 390, "h": 820}, "sourceLayout": {"mode": "VERTICAL", "itemSpacing": 24, "padding": {"t": 12, "r": 24, "b": 16, "l": 24}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "FILL"}, "derivedScreenRelativeBox": {"x": 0, "y": 50, "w": 390, "h": 820}, "derivation": "Derived by subtracting root origin (275,-450); source units preserved; not responsive behavior."}
**Copy:** []
**Resources:** None exported for this boundary.
**Appearance:** {"sourceNodeDetails": [{"nodeId": "2:3895", "name": "Login content", "box": {"x": 275, "y": -400, "w": 390, "h": 820}, "appearance": {}, "layout": {"mode": "VERTICAL", "itemSpacing": 24, "padding": {"t": 12, "r": 24, "b": 16, "l": 24}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "FILL"}}]}
**Accessibility:** {"observed": "No exported accessibility metadata or verified runtime semantics.", "proposed": "Decorative icons/spacers should not create duplicate VoiceOver stops; confirm image description and system ownership."}

### emailLogin.navigation — Navigation

**Role:** navigation layout; **nodes:** 2:3896.
**Layout:** {"sourceBox": {"x": 299, "y": -388, "w": 342, "h": 27}, "sourceLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "HUG"}, "derivedScreenRelativeBox": {"x": 24, "y": 62, "w": 342, "h": 27}, "derivation": "Derived by subtracting root origin (275,-450); source units preserved; not responsive behavior."}
**Copy:** []
**Resources:** None exported for this boundary.
**Appearance:** {"sourceNodeDetails": [{"nodeId": "2:3896", "name": "Navigation", "box": {"x": 299, "y": -388, "w": 342, "h": 27}, "appearance": {}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "HUG"}}]}
**Accessibility:** {"observed": "No exported accessibility metadata or verified runtime semantics.", "proposed": "Decorative icons/spacers should not create duplicate VoiceOver stops; confirm image description and system ownership."}

### emailLogin.back — arrow-left

**Role:** back affordance; **nodes:** 2:4543, 2:4544.
**Layout:** {"sourceBox": {"x": 299, "y": -385.5, "w": 22, "h": 22}, "sourceLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenRelativeBox": {"x": 24, "y": 64.5, "w": 22, "h": 22}, "derivation": "Derived by subtracting root origin (275,-450); source units preserved; not responsive behavior."}
**Copy:** []
**Resources:** assets/vector-208.svg
**Appearance:** {"sourceNodeDetails": [{"nodeId": "2:4543", "name": "arrow-left", "box": {"x": 299, "y": -385.5, "w": 22, "h": 22}, "appearance": {}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4544", "name": "Vector", "box": {"x": 303.5826110839844, "y": -380.9173889160156, "w": 12.834800720214844, "h": 12.834800720214844}, "appearance": {}, "layout": {}}]}
**Accessibility:** {"observed": "No exported accessibility metadata or verified runtime semantics.", "proposed": "Expose a labeled accessible control with stable identifier emailLogin.back. Confirm traits, target size and focus order."}

### emailLogin.brand — Brand

**Role:** branding; **nodes:** 2:3898, 2:4546, 2:4547, 2:3900.
**Layout:** {"sourceBox": {"x": 400, "y": -388, "w": 140, "h": 27}, "sourceLayout": {"mode": "HORIZONTAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}, "derivedScreenRelativeBox": {"x": 125, "y": 62, "w": 140, "h": 27}, "derivation": "Derived by subtracting root origin (275,-450); source units preserved; not responsive behavior."}
**Copy:** ["field & folk"]
**Resources:** assets/vector-210.svg
**Appearance:** {"sourceNodeDetails": [{"nodeId": "2:3898", "name": "Brand", "box": {"x": 400, "y": -388, "w": 140, "h": 27}, "appearance": {}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}}, {"nodeId": "2:4546", "name": "sprout", "box": {"x": 400, "y": -387, "w": 25, "h": 25}, "appearance": {}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4547", "name": "Vector", "box": {"x": 404.1675109863281, "y": -383.875, "w": 16.66499900817871, "h": 18.75}, "appearance": {}, "layout": {}}, {"nodeId": "2:3900", "name": "Wordmark", "box": {"x": 433, "y": -388, "w": 107, "h": 27}, "appearance": {"font": {"family": "Lora", "style": "SemiBold", "size": 21, "weight": 600, "lineHeight": "auto", "letterSpacing": -0.699999988079071, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}, "layout": {}}]}
**Accessibility:** {"observed": "No exported accessibility metadata or verified runtime semantics.", "proposed": "Decorative icons/spacers should not create duplicate VoiceOver stops; confirm image description and system ownership."}

### emailLogin.balance — Balance

**Role:** navigation balance spacer; **nodes:** 2:3901.
**Layout:** {"sourceBox": {"x": 619, "y": -385.5, "w": 22, "h": 22}, "sourceLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenRelativeBox": {"x": 344, "y": 64.5, "w": 22, "h": 22}, "derivation": "Derived by subtracting root origin (275,-450); source units preserved; not responsive behavior."}
**Copy:** []
**Resources:** None exported for this boundary.
**Appearance:** {"sourceNodeDetails": [{"nodeId": "2:3901", "name": "Balance", "box": {"x": 619, "y": -385.5, "w": 22, "h": 22}, "appearance": {}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FIXED", "sizingV": "FIXED"}}]}
**Accessibility:** {"observed": "No exported accessibility metadata or verified runtime semantics.", "proposed": "Decorative icons/spacers should not create duplicate VoiceOver stops; confirm image description and system ownership."}

### emailLogin.hero — Seasonal harvest

**Role:** harvest photograph; **nodes:** 2:3902.
**Layout:** {"sourceBox": {"x": 299, "y": -337, "w": 342, "h": 142}, "sourceLayout": {"mode": "NONE", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedScreenRelativeBox": {"x": 24, "y": 113, "w": 342, "h": 142}, "derivation": "Derived by subtracting root origin (275,-450); source units preserved; not responsive behavior."}
**Copy:** []
**Resources:** assets/seasonal-harvest@2x.png, assets/seasonal-harvest@3x.png
**Appearance:** {"sourceNodeDetails": [{"nodeId": "2:3902", "name": "Seasonal harvest", "box": {"x": 299, "y": -337, "w": 342, "h": 142}, "appearance": {"cornerRadius": 24}, "layout": {"mode": "NONE", "sizingH": "FILL", "sizingV": "FIXED"}}], "uncertainty": "Screenshot shows basket and produce on table; image fill mode, crop transform and original asset dimensions not supplied."}
**Accessibility:** {"observed": "No exported accessibility metadata or verified runtime semantics.", "proposed": "Decorative icons/spacers should not create duplicate VoiceOver stops; confirm image description and system ownership."}

### emailLogin.intro — Introduction

**Role:** introductory copy; **nodes:** 2:3903, 2:3904, 2:3905.
**Layout:** {"sourceBox": {"x": 299, "y": -171, "w": 342, "h": 70}, "sourceLayout": {"mode": "VERTICAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}, "derivedScreenRelativeBox": {"x": 24, "y": 279, "w": 342, "h": 70}, "derivation": "Derived by subtracting root origin (275,-450); source units preserved; not responsive behavior."}
**Copy:** ["Welcome back.", "Good things are growing. Let’s get you in."]
**Resources:** None exported for this boundary.
**Appearance:** {"sourceNodeDetails": [{"nodeId": "2:3903", "name": "Introduction", "box": {"x": 299, "y": -171, "w": 342, "h": 70}, "appearance": {}, "layout": {"mode": "VERTICAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}, {"nodeId": "2:3904", "name": "Headline", "box": {"x": 299, "y": -171, "w": 342, "h": 41}, "appearance": {"font": {"family": "Lora", "style": "Regular", "size": 32, "weight": 400, "lineHeight": "auto", "letterSpacing": -1, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, "layout": {}}, {"nodeId": "2:3905", "name": "Description", "box": {"x": 299, "y": -122, "w": 342, "h": 21}, "appearance": {"font": {"family": "Inter", "style": "Regular", "size": 14, "weight": 400, "lineHeight": 21, "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}, "layout": {}}]}
**Accessibility:** {"observed": "No exported accessibility metadata or verified runtime semantics.", "proposed": "Decorative icons/spacers should not create duplicate VoiceOver stops; confirm image description and system ownership."}

### emailLogin.methods — Login method

**Role:** method selector container; **nodes:** 2:3906.
**Layout:** {"sourceBox": {"x": 299, "y": -77, "w": 342, "h": 46}, "sourceLayout": {"mode": "HORIZONTAL", "itemSpacing": 4, "padding": {"t": 4, "r": 4, "b": 4, "l": 4}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedScreenRelativeBox": {"x": 24, "y": 373, "w": 342, "h": 46}, "derivation": "Derived by subtracting root origin (275,-450); source units preserved; not responsive behavior."}
**Copy:** []
**Resources:** None exported for this boundary.
**Appearance:** {"sourceNodeDetails": [{"nodeId": "2:3906", "name": "Login method", "box": {"x": 299, "y": -77, "w": 342, "h": 46}, "appearance": {"fills": [{"hex": "#f1f0e6", "opacity": 1}], "cornerRadius": 12}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 4, "padding": {"t": 4, "r": 4, "b": 4, "l": 4}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "FIXED"}}]}
**Accessibility:** {"observed": "No exported accessibility metadata or verified runtime semantics.", "proposed": "Decorative icons/spacers should not create duplicate VoiceOver stops; confirm image description and system ownership."}

### emailLogin.emailTab — Method tab

**Role:** selected email tab; **nodes:** 2:3907, 2:3908.
**Layout:** {"sourceBox": {"x": 303, "y": -73, "w": 165, "h": 38}, "sourceLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FILL"}, "derivedScreenRelativeBox": {"x": 28, "y": 377, "w": 165, "h": 38}, "derivation": "Derived by subtracting root origin (275,-450); source units preserved; not responsive behavior."}
**Copy:** ["Email"]
**Resources:** None exported for this boundary.
**Appearance:** {"sourceNodeDetails": [{"nodeId": "2:3907", "name": "Method tab", "box": {"x": 303, "y": -73, "w": 165, "h": 38}, "appearance": {"fills": [{"hex": "#ffffff", "opacity": 1}], "cornerRadius": 9}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FILL"}}, {"nodeId": "2:3908", "name": "Label", "box": {"x": 368.5, "y": -62, "w": 34, "h": 16}, "appearance": {"font": {"family": "Inter", "style": "Semi Bold", "size": 13, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}, "layout": {}}]}
**Accessibility:** {"observed": "No exported accessibility metadata or verified runtime semantics.", "proposed": "Expose a labeled accessible control with stable identifier emailLogin.emailTab. Confirm traits, target size and focus order."}

### emailLogin.phoneTab — Method tab

**Role:** phone tab; **nodes:** 2:3909, 2:3910.
**Layout:** {"sourceBox": {"x": 472, "y": -73, "w": 165, "h": 38}, "sourceLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FILL"}, "derivedScreenRelativeBox": {"x": 197, "y": 377, "w": 165, "h": 38}, "derivation": "Derived by subtracting root origin (275,-450); source units preserved; not responsive behavior."}
**Copy:** ["Phone"]
**Resources:** None exported for this boundary.
**Appearance:** {"sourceNodeDetails": [{"nodeId": "2:3909", "name": "Method tab", "box": {"x": 472, "y": -73, "w": 165, "h": 38}, "appearance": {"fills": [{"hex": "#f1f0e6", "opacity": 1}], "cornerRadius": 9}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FILL"}}, {"nodeId": "2:3910", "name": "Label", "box": {"x": 535, "y": -62, "w": 39, "h": 16}, "appearance": {"font": {"family": "Inter", "style": "Regular", "size": 13, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}, "layout": {}}]}
**Accessibility:** {"observed": "No exported accessibility metadata or verified runtime semantics.", "proposed": "Expose a labeled accessible control with stable identifier emailLogin.phoneTab. Confirm traits, target size and focus order."}

### emailLogin.credentials — Email credentials

**Role:** credentials layout; **nodes:** 2:3911.
**Layout:** {"sourceBox": {"x": 299, "y": -7, "w": 342, "h": 201}, "sourceLayout": {"mode": "VERTICAL", "itemSpacing": 18, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}, "derivedScreenRelativeBox": {"x": 24, "y": 443, "w": 342, "h": 201}, "derivation": "Derived by subtracting root origin (275,-450); source units preserved; not responsive behavior."}
**Copy:** []
**Resources:** None exported for this boundary.
**Appearance:** {"sourceNodeDetails": [{"nodeId": "2:3911", "name": "Email credentials", "box": {"x": 299, "y": -7, "w": 342, "h": 201}, "appearance": {}, "layout": {"mode": "VERTICAL", "itemSpacing": 18, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}]}
**Accessibility:** {"observed": "No exported accessibility metadata or verified runtime semantics.", "proposed": "Decorative icons/spacers should not create duplicate VoiceOver stops; confirm image description and system ownership."}

### emailLogin.email — Form field

**Role:** email input; **nodes:** 2:3912, 2:3913, 2:3914, 2:4549, 2:4550, 2:3916.
**Layout:** {"sourceBox": {"x": 299, "y": -7, "w": 342, "h": 75}, "sourceLayout": {"mode": "VERTICAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}, "derivedScreenRelativeBox": {"x": 24, "y": 443, "w": 342, "h": 75}, "derivation": "Derived by subtracting root origin (275,-450); source units preserved; not responsive behavior."}
**Copy:** ["Email address", "emma.wilson@email.com"]
**Resources:** assets/vector-228.svg
**Appearance:** {"sourceNodeDetails": [{"nodeId": "2:3912", "name": "Form field", "box": {"x": 299, "y": -7, "w": 342, "h": 75}, "appearance": {}, "layout": {"mode": "VERTICAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}, {"nodeId": "2:3913", "name": "Label", "box": {"x": 299, "y": -7, "w": 81, "h": 15}, "appearance": {"font": {"family": "Inter", "style": "Semi Bold", "size": 12, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, "layout": {}}, {"nodeId": "2:3914", "name": "Input", "box": {"x": 299, "y": 16, "w": 342, "h": 52}, "appearance": {"fills": [{"hex": "#ffffff", "opacity": 1}], "strokes": [{"hex": "#e1e4d8", "opacity": 1}], "strokeWeight": 1, "cornerRadius": 12}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 10, "padding": {"t": 0, "r": 16, "b": 0, "l": 16}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}}, {"nodeId": "2:4549", "name": "mail", "box": {"x": 315, "y": 33, "w": 18, "h": 18}, "appearance": {}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4550", "name": "Vector", "box": {"x": 316.4993896484375, "y": 36.0005989074707, "w": 15.001199722290039, "h": 11.998800277709961}, "appearance": {}, "layout": {}}, {"nodeId": "2:3916", "name": "Value", "box": {"x": 343, "y": 33.5, "w": 282, "h": 17}, "appearance": {"font": {"family": "Inter", "style": "Regular", "size": 14, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, "layout": {}}]}
**Accessibility:** {"observed": "No exported accessibility metadata or verified runtime semantics.", "proposed": "Expose a labeled accessible control with stable identifier emailLogin.email. Confirm traits, target size and focus order."}

### emailLogin.password — Form field

**Role:** password input; **nodes:** 2:3917, 2:3918, 2:3919, 2:4552, 2:4553, 2:3921, 2:4555, 2:4556.
**Layout:** {"sourceBox": {"x": 299, "y": 86, "w": 342, "h": 75}, "sourceLayout": {"mode": "VERTICAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}, "derivedScreenRelativeBox": {"x": 24, "y": 536, "w": 342, "h": 75}, "derivation": "Derived by subtracting root origin (275,-450); source units preserved; not responsive behavior."}
**Copy:** ["Password", "••••••••••"]
**Resources:** assets/vector-190.svg, assets/vector-192.svg
**Appearance:** {"sourceNodeDetails": [{"nodeId": "2:3917", "name": "Form field", "box": {"x": 299, "y": 86, "w": 342, "h": 75}, "appearance": {}, "layout": {"mode": "VERTICAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}, {"nodeId": "2:3918", "name": "Label", "box": {"x": 299, "y": 86, "w": 57, "h": 15}, "appearance": {"font": {"family": "Inter", "style": "Semi Bold", "size": 12, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, "layout": {}}, {"nodeId": "2:3919", "name": "Input", "box": {"x": 299, "y": 109, "w": 342, "h": 52}, "appearance": {"fills": [{"hex": "#ffffff", "opacity": 1}], "strokes": [{"hex": "#e1e4d8", "opacity": 1}], "strokeWeight": 1, "cornerRadius": 12}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 10, "padding": {"t": 0, "r": 16, "b": 0, "l": 16}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}}, {"nodeId": "2:4552", "name": "lock-keyhole", "box": {"x": 315, "y": 126, "w": 18, "h": 18}, "appearance": {}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4553", "name": "Vector", "box": {"x": 317.25, "y": 127.49939727783203, "w": 13.5, "h": 15.001199722290039}, "appearance": {}, "layout": {}}, {"nodeId": "2:3921", "name": "Value", "box": {"x": 343, "y": 126.5, "w": 254, "h": 17}, "appearance": {"font": {"family": "Inter", "style": "Regular", "size": 14, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, "layout": {}}, {"nodeId": "2:4555", "name": "eye-off", "box": {"x": 607, "y": 126, "w": 18, "h": 18}, "appearance": {}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4556", "name": "Vector", "box": {"x": 608.4993896484375, "y": 127.49939727783203, "w": 15.001199722290039, "h": 15.001199722290039}, "appearance": {}, "layout": {}}], "uncertainty": "Ten displayed bullet glyphs are observed; actual secret, length and initialization are unknown. Visibility separately modeled with shared descendant IDs intentionally."}
**Accessibility:** {"observed": "No exported accessibility metadata or verified runtime semantics.", "proposed": "Expose a labeled accessible control with stable identifier emailLogin.password. Confirm traits, target size and focus order."}

### emailLogin.visibility — eye-off

**Role:** password visibility affordance; **nodes:** 2:4555, 2:4556.
**Layout:** {"sourceBox": {"x": 607, "y": 126, "w": 18, "h": 18}, "sourceLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenRelativeBox": {"x": 332, "y": 576, "w": 18, "h": 18}, "derivation": "Derived by subtracting root origin (275,-450); source units preserved; not responsive behavior."}
**Copy:** []
**Resources:** assets/vector-192.svg
**Appearance:** {"sourceNodeDetails": [{"nodeId": "2:4555", "name": "eye-off", "box": {"x": 607, "y": 126, "w": 18, "h": 18}, "appearance": {}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4556", "name": "Vector", "box": {"x": 608.4993896484375, "y": 127.49939727783203, "w": 15.001199722290039, "h": 15.001199722290039}, "appearance": {}, "layout": {}}]}
**Accessibility:** {"observed": "No exported accessibility metadata or verified runtime semantics.", "proposed": "Expose a labeled accessible control with stable identifier emailLogin.visibility. Confirm traits, target size and focus order."}

### emailLogin.forgot — Forgot password

**Role:** password recovery affordance; **nodes:** 2:3923.
**Layout:** {"sourceBox": {"x": 299, "y": 179, "w": 342, "h": 15}, "sourceLayout": {}, "derivedScreenRelativeBox": {"x": 24, "y": 629, "w": 342, "h": 15}, "derivation": "Derived by subtracting root origin (275,-450); source units preserved; not responsive behavior."}
**Copy:** ["Forgot password?"]
**Resources:** None exported for this boundary.
**Appearance:** {"sourceNodeDetails": [{"nodeId": "2:3923", "name": "Forgot password", "box": {"x": 299, "y": 179, "w": 342, "h": 15}, "appearance": {"font": {"family": "Inter", "style": "Semi Bold", "size": 12, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "RIGHT"}, "color": {"hex": "#315d3d", "opacity": 1}}, "layout": {}}]}
**Accessibility:** {"observed": "No exported accessibility metadata or verified runtime semantics.", "proposed": "Expose a labeled accessible control with stable identifier emailLogin.forgot. Confirm traits, target size and focus order."}

### emailLogin.login — Button

**Role:** primary action; **nodes:** 2:3924, 2:3925, 2:4558, 2:4559.
**Layout:** {"sourceBox": {"x": 299, "y": 218, "w": 342, "h": 52}, "sourceLayout": {"mode": "HORIZONTAL", "itemSpacing": 9, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedScreenRelativeBox": {"x": 24, "y": 668, "w": 342, "h": 52}, "derivation": "Derived by subtracting root origin (275,-450); source units preserved; not responsive behavior."}
**Copy:** ["Log in"]
**Resources:** assets/vector-36.svg
**Appearance:** {"sourceNodeDetails": [{"nodeId": "2:3924", "name": "Button", "box": {"x": 299, "y": 218, "w": 342, "h": 52}, "appearance": {"fills": [{"hex": "#315d3d", "opacity": 1}], "strokes": [{"hex": "#315d3d", "opacity": 1}], "strokeWeight": 0, "cornerRadius": 12}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 9, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}}, {"nodeId": "2:3925", "name": "Label", "box": {"x": 436, "y": 235.5, "w": 41, "h": 17}, "appearance": {"font": {"family": "Inter", "style": "Semi Bold", "size": 14, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#faf8f1", "opacity": 1}}, "layout": {}}, {"nodeId": "2:4558", "name": "arrow-right", "box": {"x": 486, "y": 235, "w": 18, "h": 18}, "appearance": {}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4559", "name": "Vector", "box": {"x": 489.7493896484375, "y": 238.74940490722656, "w": 10.501199722290039, "h": 10.501199722290039}, "appearance": {}, "layout": {}}]}
**Accessibility:** {"observed": "No exported accessibility metadata or verified runtime semantics.", "proposed": "Expose a labeled accessible control with stable identifier emailLogin.login. Confirm traits, target size and focus order."}

### emailLogin.account — Account prompt

**Role:** account footer layout; **nodes:** 2:3927.
**Layout:** {"sourceBox": {"x": 299, "y": 294, "w": 342, "h": 49}, "sourceLayout": {"mode": "VERTICAL", "itemSpacing": 18, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "HUG"}, "derivedScreenRelativeBox": {"x": 24, "y": 744, "w": 342, "h": 49}, "derivation": "Derived by subtracting root origin (275,-450); source units preserved; not responsive behavior."}
**Copy:** []
**Resources:** None exported for this boundary.
**Appearance:** {"sourceNodeDetails": [{"nodeId": "2:3927", "name": "Account prompt", "box": {"x": 299, "y": 294, "w": 342, "h": 49}, "appearance": {}, "layout": {"mode": "VERTICAL", "itemSpacing": 18, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "HUG"}}]}
**Accessibility:** {"observed": "No exported accessibility metadata or verified runtime semantics.", "proposed": "Decorative icons/spacers should not create duplicate VoiceOver stops; confirm image description and system ownership."}

### emailLogin.signup — Sign up link

**Role:** account creation affordance; **nodes:** 2:3928.
**Layout:** {"sourceBox": {"x": 357.5, "y": 294, "w": 225, "h": 16}, "sourceLayout": {}, "derivedScreenRelativeBox": {"x": 82.5, "y": 744, "w": 225, "h": 16}, "derivation": "Derived by subtracting root origin (275,-450); source units preserved; not responsive behavior."}
**Copy:** ["New to the farm? Create an account"]
**Resources:** None exported for this boundary.
**Appearance:** {"sourceNodeDetails": [{"nodeId": "2:3928", "name": "Sign up link", "box": {"x": 357.5, "y": 294, "w": 225, "h": 16}, "appearance": {"font": {"family": "", "style": "", "size": 13, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}}, "layout": {}}], "uncertainty": "Export has empty font family/style and no color or mixed text runs; screenshot shows muted prefix and green emphasized Create an account. Exact attributed run metrics unknown."}
**Accessibility:** {"observed": "No exported accessibility metadata or verified runtime semantics.", "proposed": "Expose a labeled accessible control with stable identifier emailLogin.signup. Confirm traits, target size and focus order."}

### emailLogin.trust — Trust message

**Role:** trust footer; **nodes:** 2:3929, 2:4561, 2:4562, 2:3931.
**Layout:** {"sourceBox": {"x": 367, "y": 328, "w": 206, "h": 15}, "sourceLayout": {"mode": "HORIZONTAL", "itemSpacing": 6, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}, "derivedScreenRelativeBox": {"x": 92, "y": 778, "w": 206, "h": 15}, "derivation": "Derived by subtracting root origin (275,-450); source units preserved; not responsive behavior."}
**Copy:** ["Your information stays safe with us."]
**Resources:** assets/vector-236.svg
**Appearance:** {"sourceNodeDetails": [{"nodeId": "2:3929", "name": "Trust message", "box": {"x": 367, "y": 328, "w": 206, "h": 15}, "appearance": {}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 6, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}}, {"nodeId": "2:4561", "name": "shield-check", "box": {"x": 367, "y": 328, "w": 15, "h": 15}, "appearance": {}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4562", "name": "Vector", "box": {"x": 369.50048828125, "y": 329.24951171875, "w": 9.99899959564209, "h": 12.5024995803833}, "appearance": {}, "layout": {}}, {"nodeId": "2:3931", "name": "Message", "box": {"x": 388, "y": 329, "w": 185, "h": 13}, "appearance": {"font": {"family": "Inter", "style": "Regular", "size": 11, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}, "layout": {}}]}
**Accessibility:** {"observed": "No exported accessibility metadata or verified runtime semantics.", "proposed": "Decorative icons/spacers should not create duplicate VoiceOver stops; confirm image description and system ownership."}

### emailLogin.home — Home indicator

**Role:** system home region; **nodes:** 2:3932, 2:3933.
**Layout:** {"sourceBox": {"x": 275, "y": 420, "w": 390, "h": 30}, "sourceLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 8, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "MAX", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedScreenRelativeBox": {"x": 0, "y": 870, "w": 390, "h": 30}, "derivation": "Derived by subtracting root origin (275,-450); source units preserved; not responsive behavior."}
**Copy:** []
**Resources:** None exported for this boundary.
**Appearance:** {"sourceNodeDetails": [{"nodeId": "2:3932", "name": "Home indicator", "box": {"x": 275, "y": 420, "w": 390, "h": 30}, "appearance": {}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 8, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "MAX", "sizingH": "FILL", "sizingV": "FIXED"}}, {"nodeId": "2:3933", "name": "Gesture handle", "box": {"x": 407, "y": 438, "w": 126, "h": 4}, "appearance": {"fills": [{"hex": "#263c2d", "opacity": 1}], "cornerRadius": 100}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}]}
**Accessibility:** {"observed": "No exported accessibility metadata or verified runtime semantics.", "proposed": "Decorative icons/spacers should not create duplicate VoiceOver stops; confirm image description and system ownership."}

## Flows

- Tap emailLogin.back → **unknown**; sourceKind unknown. Visual affordance is observed, destination/guard/back behavior absent.
- Tap emailLogin.emailTab → **unknown**; sourceKind unknown. Visual affordance is observed, destination/guard/back behavior absent.
- Tap emailLogin.phoneTab → **unknown**; sourceKind unknown. Visual affordance is observed, destination/guard/back behavior absent.
- Edit/focus emailLogin.email → **unknown**; sourceKind unknown. Visual affordance is observed, destination/guard/back behavior absent.
- Edit/focus emailLogin.password → **unknown**; sourceKind unknown. Visual affordance is observed, destination/guard/back behavior absent.
- Tap emailLogin.visibility → **unknown**; sourceKind unknown. Visual affordance is observed, destination/guard/back behavior absent.
- Tap emailLogin.forgot → **unknown**; sourceKind unknown. Visual affordance is observed, destination/guard/back behavior absent.
- Tap emailLogin.login → **unknown**; sourceKind unknown. Visual affordance is observed, destination/guard/back behavior absent.
- Tap emailLogin.signup → **unknown**; sourceKind unknown. Visual affordance is observed, destination/guard/back behavior absent.

## Decisions needed

- What are approved destinations and back-stack rules for Back, Phone, Forgot password and Create an account?
- Does tapping selected Email retain field state; what happens when switching methods and returning?
- Which authentication endpoint, payload, success destination, failure codes, cancellation and session-storage contract are approved?
- Is the displayed email example data, a placeholder or a prefilled runtime value; what is the approved empty state?
- What are validation/normalization, maximum input lengths, paste/autofill and keyboard/return-key rules?
- Does eye-off toggle visibility; what are initial secure mode, remasking, selection and background/restore rules?
- What disabled/loading/retry, rapid-tap and error copy states are approved?
- What hit regions apply to Create an account versus its prefix, and to Back/eye-off/link affordances?
- Which device sizes, safe-area ownership, scroll/keyboard avoidance, Dynamic Type, locale and themes are supported?
- Provide actual referenced assets/font licenses and signup mixed style runs/crop metadata; is hero decorative for VoiceOver?

## Engineering scope

Recommended SwiftUI/MVVM with injected authentication interface and reusable resource tokens, pending project stack decision. No implementation branch or Jira key created. API impact: authentication contract unresolved. Data impact: credentials/session retention and ownership unresolved. Security impact: password masking observed; secure storage, logging exclusion and privacy protections require approved contract. Environment impact: endpoints and environment switching unresolved. Analytics excluded because none approved. Other screens, backend implementation and additional themes/locales excluded from this draft.

Dependencies: actual assets/fonts, mixed signup text runs, routing/API decisions, supported device/accessibility policy, app capture toolchain and document approval. Definition of done: resolve material decisions, approve linked criteria/cases, implement approved scope, execute unit/UI tests and matching reference screenshot comparison with recorded results; reconcile Jira only within authorized scope.

## Unit and UI test subtasks

### UT-EL-001 — Observed fixture content and selected-state specification
**Behavior source:** observed; **categories:** initial-state
**Components:** emailLogin.intro, emailLogin.emailTab, emailLogin.phoneTab, emailLogin.email, emailLogin.password
**Preconditions:** Raw supplied design fixture only; this checks specification evidence, not app behavior.

**Steps**

1. Load supplied design.json fixture.
2. Extract exact text nodes and method fills.

**Expected results**

- Headline is Welcome back.; description preserves curly apostrophe in Let’s.
- Email selected tab fill #ffffff; Phone #f1f0e6.
- Email text is emma.wilson@email.com and password display contains exactly ten U+2022 glyphs; no real password inferred.

### UT-EL-002 — Unresolved routing cannot be presented as observed
**Behavior source:** unknown; **categories:** navigation
**Components:** emailLogin.back, emailLogin.emailTab, emailLogin.phoneTab, emailLogin.forgot, emailLogin.signup, emailLogin.login, emailLogin.email, emailLogin.password, emailLogin.visibility
**Preconditions:** No routing/API/prototype evidence provided.

**Steps**

1. Enumerate all interactive components in result.
2. Inspect each flow destination/sourceKind.

**Expected results**

- Every interactive component has a flow entry.
- All nine destinations are unknown and sourceKind unknown; no inferred route or API is approved.

### UT-EL-003 — Proposed local input rejection
**Behavior source:** proposed; **categories:** validation
**Components:** emailLogin.email, emailLogin.password, emailLogin.login
**Preconditions:** Draft proposed oracle; requires product approval and app/test harness. No execution performed.

**Steps**

1. Submit email empty and password empty.
2. Submit email emma@ and password x.
3. Submit email emma.wilson@email.com and password TestSecret1!.

**Expected results**

- Recommended: first two submissions issue zero API requests and expose field-specific errors.
- Recommended: third sends one request with typed values; exact syntax/minimum rules and payload require approval.

### UT-EL-004 — Proposed boundary/normalization oracle
**Behavior source:** proposed; **categories:** validation
**Components:** emailLogin.email, emailLogin.password
**Preconditions:** Draft proposed oracle; requires product approval and app/test harness. No execution performed.

**Steps**

1. Paste email with leading/trailing spaces and password with spaces.
2. Enter lengths N-1, N, N+1 for each approved maximum N.

**Expected results**

- Recommended: trim only email perimeter; preserve password bytes.
- Recommended: accept at most N characters; N+1 rejected with explicit field error and zero request. N and Unicode policy unresolved.

### UT-EL-005 — Proposed duplicate submit guard
**Behavior source:** proposed; **categories:** rapid-tap, errors
**Components:** emailLogin.login
**Preconditions:** Draft proposed oracle; requires product approval and app/test harness. No execution performed.

**Steps**

1. Stub deferred auth response.
2. Tap Log in ten times in 100 ms.
3. Resolve first request with failure then tap once.

**Expected results**

- Recommended: exactly one in-flight request and loading state; nine repeats suppressed.
- After failure loading false, one recoverable error, next tap creates exactly one new request.

### UT-EL-006 — Proposed visibility preserves secret
**Behavior source:** proposed; **categories:** initial-state
**Components:** emailLogin.password, emailLogin.visibility
**Preconditions:** Draft proposed oracle; requires product approval and app/test harness. No execution performed.

**Steps**

1. Set TestSecret1!, caret index 4; toggle visibility twice.

**Expected results**

- Recommended: secure→visible→secure, stored value unchanged and caret index stays 4; labels alternate Hide password/Show password.

### UT-EL-007 — Proposed cancel/error/lifecycle handling
**Behavior source:** proposed; **categories:** lifecycle, errors
**Components:** emailLogin.login, emailLogin.back, emailLogin.email, emailLogin.password
**Preconditions:** Draft proposed oracle; requires product approval and app/test harness. No execution performed.

**Steps**

1. Start deferred auth; navigate away and cancel.
2. Deliver late success.
3. Reopen and inject network timeout; retry.
4. Background while password visible then return.

**Expected results**

- Recommended: cancel exactly once; late callback creates zero navigation effects.
- Timeout leaves no session and exposes one retryable error; retry sends one new request.
- Recommended: password remasks on background; draft retention and success routing await approval.

### UI-EL-001 — Reference anatomy and all component copy
**Behavior source:** observed; **categories:** presence, visual
**Components:** emailLogin.screen, emailLogin.status, emailLogin.content, emailLogin.navigation, emailLogin.back, emailLogin.brand, emailLogin.balance, emailLogin.hero, emailLogin.intro, emailLogin.methods, emailLogin.emailTab, emailLogin.phoneTab, emailLogin.credentials, emailLogin.email, emailLogin.password, emailLogin.visibility, emailLogin.forgot, emailLogin.login, emailLogin.account, emailLogin.signup, emailLogin.trust, emailLogin.home
**Preconditions:** Supplied reference screenshot/tree only; actual app comparison not run.

**Steps**

1. Inspect supplied 390×900 screenshot and raw tree.
2. Compare every component to its source IDs, copy, geometry and referenced resources.

**Expected results**

- All 22 modeled regions are present; root #faf8f1, 24 horizontal margins; status 50 high and home region 30 high.
- Hero 342×142 radius24 at derived (24,113), intro at (24,279), tabs at (24,373), email input y466 and password y559.
- Log in at (24,668) size342×52 radius12; footer signup y744, trust y778; gesture126×4 at (132,888).
- Wordmark field & folk, Welcome back., Good things are growing. Let’s get you in., Email, Phone, Email address, emma.wilson@email.com, Password, ••••••••••, Forgot password?, Log in, New to the farm? Create an account, Your information stays safe with us. and 9:41 preserve exact copy.

### UI-EL-002 — Proposed individual control and navigation assertions
**Behavior source:** proposed; **categories:** navigation
**Components:** emailLogin.back, emailLogin.emailTab, emailLogin.phoneTab, emailLogin.forgot, emailLogin.signup, emailLogin.login
**Preconditions:** Draft proposed oracle; requires product approval and app/test harness. No execution performed.

**Steps**

1. Tap each control once from a clean screen with a route spy.
2. Return from each chosen destination; tap selected Email.

**Expected results**

- Recommended: each route control dispatches exactly one approved route, no unrelated route; route names unresolved.
- Recommended: back restores caller once, selected Email dispatches zero routes and retains field text; actual state policy unresolved.

### UI-EL-003 — Proposed negative hit regions and repeat taps
**Behavior source:** proposed; **categories:** rapid-tap, navigation
**Components:** emailLogin.signup, emailLogin.trust, emailLogin.hero, emailLogin.brand, emailLogin.visibility, emailLogin.back, emailLogin.login
**Preconditions:** Draft proposed oracle; requires product approval and app/test harness. No execution performed.

**Steps**

1. Tap New to the farm? prefix, trust shield, hero and logo.
2. Tap just outside approved Back/eye-off target regions.
3. Tap Log in ten times during pending request.

**Expected results**

- Recommended: zero routes/requests for decorative regions, prefix and outside targets; signup span scope requires decision.
- Exactly one auth request and at most one success route after response; requires duplicate-submit contract approval.

### UI-EL-004 — Proposed editing, keyboard, visibility and recovery
**Behavior source:** proposed; **categories:** validation, errors
**Components:** emailLogin.email, emailLogin.password, emailLogin.visibility, emailLogin.forgot, emailLogin.login
**Preconditions:** Draft proposed oracle; requires product approval and app/test harness. No execution performed.

**Steps**

1. Enter emma.wilson@email.com and TestSecret1!; focus password.
2. Toggle eye-off twice.
3. Submit empty then malformed email; inject invalid-credentials and offline responses.

**Expected results**

- Recommended: appropriate email keyboard and password secure input; focused field/Log in remain reachable.
- One toggle reveals exact typed value and next remasks without text loss.
- Invalid local input sends zero requests; server/offline failure stays on screen, stops loading and exposes one accessible error with no success route. Exact copy unresolved.

### UI-EL-005 — Proposed VoiceOver semantics and target sizing
**Behavior source:** proposed; **categories:** accessibility
**Components:** emailLogin.back, emailLogin.brand, emailLogin.intro, emailLogin.emailTab, emailLogin.phoneTab, emailLogin.email, emailLogin.password, emailLogin.visibility, emailLogin.forgot, emailLogin.login, emailLogin.signup, emailLogin.trust, emailLogin.hero, emailLogin.status, emailLogin.home
**Preconditions:** Draft proposed oracle; requires product approval and app/test harness. No execution performed.

**Steps**

1. Enable VoiceOver and traverse from top to bottom.
2. Activate each control; inspect frames and input announcements.

**Expected results**

- Recommended: Back, brand, intro, Email selected, Phone, Email address, Password, visibility, Forgot password?, Log in, Create an account and trust occur in logical order; decorative vectors have no duplicate stops.
- Password secret never spoken; eye control labeled Show/Hide password; field labels associated and Email selected trait exposed.
- Recommended minimum44×44 targets achieved without enlarging visual glyphs or overlapping adjacent controls; native system status/home ownership and hero description decision unresolved.

### UI-EL-006 — Proposed compact/tall viewport and enlarged text
**Behavior source:** proposed; **categories:** responsive, accessibility
**Components:** emailLogin.content, emailLogin.navigation, emailLogin.hero, emailLogin.intro, emailLogin.methods, emailLogin.email, emailLogin.password, emailLogin.login, emailLogin.signup, emailLogin.trust, emailLogin.home
**Preconditions:** Draft proposed oracle; requires product approval and app/test harness. No execution performed.

**Steps**

1. Render reference390×900 then proposed320×568 and430×932.
2. Enable largest supported Dynamic Type and open keyboard on each field.

**Expected results**

- Reference uses exact exported geometry.
- Recommended: no intersecting controls, horizontal clipping or safe-area occlusion; vertical scroll makes Log in/footer reachable on compact viewport and keyboard.
- Text remains readable and untruncated; approved reflow rules and supported devices/text sizes are pending.

## Evidence and limits

- Local raw tree and screenshot inspected; no authenticated Figma/prototype access used or claimed.
- Asset references preserved but asset files/font licensing not supplied in task evidence.
- No Jira writes or app source modifications; no simulator/app screenshots, visual metrics or unit/UI execution.
- No workflow run/current scoped manifest provided; parent-owned workflow state and approval not created or mutated.

Source SHA-256:
- evaluations/tasks/email-login/design.json: `a3602c71be6d421ea49255fe53716dc3e93844342e4db7404d30445dbcf3ca56`
- evaluations/tasks/email-login/design.png: `1e3c00b80c95a44b526b057c5c03e14661ac3aae6ddfbb5d0e744efe86f15751`
