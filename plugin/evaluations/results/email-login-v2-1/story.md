# Draft Jira story: Email login screen

As a returning customer, I want an email login screen so I can enter my credentials. Authentication and navigation behavior remain unresolved.

Source: Page 1, node `2:3888`, supplied design.json and visually inspected 390×900 design.png. This is a reviewable offline draft, not an approved implementation contract or Jira receipt.

## Scope and responsibilities

Reproduce the supplied visual state and preserve all component/source IDs. Include status and gesture regions, navigation, brand, seasonal harvest, introduction, method selector, labeled fields, visibility affordance, recovery, primary submit, signup and trust footer. Nested source details are retained in result.json.

Out of scope: invented routes, backend implementation, approved analytics, additional themes/locales, live Jira writes and app changes.

## Detailed components

### email-login-canvas — screen background

Nodes: 2:3888. Group: Logical region rooted at 2:3888; nested nodes retain IDs; overlapping container entries specify layout only.

Copy: None.

Layout: `[{"nodeId": "2:3888", "observedBox": {"x": 275, "y": -450, "w": 390, "h": 900}, "observedLayout": {"mode": "VERTICAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 0, "y": 0, "w": 390, "h": 900}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}]`

Appearance: `[{"nodeId": "2:3888", "fills": [{"hex": "#faf8f1", "opacity": 1}]}]`

Resources: `[]`

Accessibility (proposed): Avoid redundant decorative focus; expose meaningful text; use native system status/gesture UI.

### email-login-status — system status region

Nodes: 2:3889, 2:3890, 2:3891, 2:4534, 2:4535, 2:4537, 2:4538, 2:4540, 2:4541. Group: Logical region rooted at 2:3889; nested nodes retain IDs; overlapping container entries specify layout only.

Copy: 9:41

Layout: `[{"nodeId": "2:3889", "observedBox": {"x": 275, "y": -450, "w": 390, "h": 50}, "observedLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 24, "b": 0, "l": 24}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 0, "y": 0, "w": 390, "h": 50}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:3890", "observedBox": {"x": 299, "y": -433.5, "w": 30, "h": 17}, "observedLayout": null, "derivedScreenBox": {"x": 24, "y": 16.5, "w": 30, "h": 17}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:3891", "observedBox": {"x": 572, "y": -433.5, "w": 69, "h": 17}, "observedLayout": {"mode": "HORIZONTAL", "itemSpacing": 5, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}, "derivedScreenBox": {"x": 297, "y": 16.5, "w": 69, "h": 17}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:4534", "observedBox": {"x": 572, "y": -433.5, "w": 17, "h": 17}, "observedLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 297, "y": 16.5, "w": 17, "h": 17}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:4535", "observedBox": {"x": 572, "y": -429.77191162109375, "w": 16.31999969482422, "h": 10.393799781799316}, "observedLayout": null, "derivedScreenBox": {"x": 297, "y": 20.22808837890625, "w": 16.31999969482422, "h": 10.393799781799316}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:4537", "observedBox": {"x": 594, "y": -433.5, "w": 17, "h": 17}, "observedLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 319, "y": 16.5, "w": 17, "h": 17}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:4538", "observedBox": {"x": 594.8499755859375, "y": -430.6643981933594, "w": 14.570448875427246, "h": 10.479022979736328}, "observedLayout": null, "derivedScreenBox": {"x": 319.8499755859375, "y": 19.335601806640625, "w": 14.570448875427246, "h": 10.479022979736328}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:4540", "observedBox": {"x": 616, "y": -433.5, "w": 25, "h": 17}, "observedLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 341, "y": 16.5, "w": 25, "h": 17}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:4541", "observedBox": {"x": 616, "y": -430.1000061035156, "w": 24.400089263916016, "h": 11.050000190734863}, "observedLayout": null, "derivedScreenBox": {"x": 341, "y": 19.899993896484375, "w": 24.400089263916016, "h": 11.050000190734863}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}]`

Appearance: `[{"nodeId": "2:3889"}, {"nodeId": "2:3890", "font": {"family": "Inter", "style": "Semi Bold", "size": 14, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"nodeId": "2:3891"}, {"nodeId": "2:4534"}, {"nodeId": "2:4535"}, {"nodeId": "2:4537"}, {"nodeId": "2:4538"}, {"nodeId": "2:4540"}, {"nodeId": "2:4541"}]`

Resources: `[{"nodeId": "2:4535", "path": "assets/vector.svg", "availability": "Reference only; asset bytes not supplied in task evidence."}, {"nodeId": "2:4538", "path": "assets/vector-2.svg", "availability": "Reference only; asset bytes not supplied in task evidence."}, {"nodeId": "2:4541", "path": "assets/vector-4.svg", "availability": "Reference only; asset bytes not supplied in task evidence."}]`

Accessibility (proposed): Avoid redundant decorative focus; expose meaningful text; use native system status/gesture UI.

### email-login-content — content layout

Nodes: 2:3895. Group: Logical region rooted at 2:3895; nested nodes retain IDs; overlapping container entries specify layout only.

Copy: None.

Layout: `[{"nodeId": "2:3895", "observedBox": {"x": 275, "y": -400, "w": 390, "h": 820}, "observedLayout": {"mode": "VERTICAL", "itemSpacing": 24, "padding": {"t": 12, "r": 24, "b": 16, "l": 24}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "FILL"}, "derivedScreenBox": {"x": 0, "y": 50, "w": 390, "h": 820}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}]`

Appearance: `[{"nodeId": "2:3895"}]`

Resources: `[]`

Accessibility (proposed): Avoid redundant decorative focus; expose meaningful text; use native system status/gesture UI.

### email-login-navigation — navigation layout

Nodes: 2:3896. Group: Logical region rooted at 2:3896; nested nodes retain IDs; overlapping container entries specify layout only.

Copy: None.

Layout: `[{"nodeId": "2:3896", "observedBox": {"x": 299, "y": -388, "w": 342, "h": 27}, "observedLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "HUG"}, "derivedScreenBox": {"x": 24, "y": 62, "w": 342, "h": 27}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}]`

Appearance: `[{"nodeId": "2:3896"}]`

Resources: `[]`

Accessibility (proposed): Avoid redundant decorative focus; expose meaningful text; use native system status/gesture UI.

### email-login-back — back affordance

Nodes: 2:4543, 2:4544. Group: Logical region rooted at 2:4543; nested nodes retain IDs; overlapping container entries specify layout only.

Copy: None.

Layout: `[{"nodeId": "2:4543", "observedBox": {"x": 299, "y": -385.5, "w": 22, "h": 22}, "observedLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 24, "y": 64.5, "w": 22, "h": 22}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:4544", "observedBox": {"x": 303.5826110839844, "y": -380.9173889160156, "w": 12.834800720214844, "h": 12.834800720214844}, "observedLayout": null, "derivedScreenBox": {"x": 28.582611083984375, "y": 69.08261108398438, "w": 12.834800720214844, "h": 12.834800720214844}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}]`

Appearance: `[{"nodeId": "2:4543"}, {"nodeId": "2:4544"}]`

Resources: `[{"nodeId": "2:4544", "path": "assets/vector-208.svg", "availability": "Reference only; asset bytes not supplied in task evidence."}]`

Accessibility (proposed): Expose labeled accessible control, with input value protected for password; confirm hit area and focus order.

### email-login-brand — branding

Nodes: 2:3898, 2:4546, 2:4547, 2:3900. Group: Logical region rooted at 2:3898; nested nodes retain IDs; overlapping container entries specify layout only.

Copy: field & folk

Layout: `[{"nodeId": "2:3898", "observedBox": {"x": 400, "y": -388, "w": 140, "h": 27}, "observedLayout": {"mode": "HORIZONTAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}, "derivedScreenBox": {"x": 125, "y": 62, "w": 140, "h": 27}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:4546", "observedBox": {"x": 400, "y": -387, "w": 25, "h": 25}, "observedLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 125, "y": 63, "w": 25, "h": 25}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:4547", "observedBox": {"x": 404.1675109863281, "y": -383.875, "w": 16.66499900817871, "h": 18.75}, "observedLayout": null, "derivedScreenBox": {"x": 129.16751098632812, "y": 66.125, "w": 16.66499900817871, "h": 18.75}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:3900", "observedBox": {"x": 433, "y": -388, "w": 107, "h": 27}, "observedLayout": null, "derivedScreenBox": {"x": 158, "y": 62, "w": 107, "h": 27}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}]`

Appearance: `[{"nodeId": "2:3898"}, {"nodeId": "2:4546"}, {"nodeId": "2:4547"}, {"nodeId": "2:3900", "font": {"family": "Lora", "style": "SemiBold", "size": 21, "weight": 600, "lineHeight": "auto", "letterSpacing": -0.699999988079071, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}]`

Resources: `[{"nodeId": "2:4547", "path": "assets/vector-210.svg", "availability": "Reference only; asset bytes not supplied in task evidence."}]`

Accessibility (proposed): Avoid redundant decorative focus; expose meaningful text; use native system status/gesture UI.

### email-login-balance — centering spacer

Nodes: 2:3901. Group: Logical region rooted at 2:3901; nested nodes retain IDs; overlapping container entries specify layout only.

Copy: None.

Layout: `[{"nodeId": "2:3901", "observedBox": {"x": 619, "y": -385.5, "w": 22, "h": 22}, "observedLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 344, "y": 64.5, "w": 22, "h": 22}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}]`

Appearance: `[{"nodeId": "2:3901"}]`

Resources: `[]`

Accessibility (proposed): Avoid redundant decorative focus; expose meaningful text; use native system status/gesture UI.

### email-login-hero — harvest photograph

Nodes: 2:3902. Group: Logical region rooted at 2:3902; nested nodes retain IDs; overlapping container entries specify layout only.

Copy: None.

Layout: `[{"nodeId": "2:3902", "observedBox": {"x": 299, "y": -337, "w": 342, "h": 142}, "observedLayout": {"mode": "NONE", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 24, "y": 113, "w": 342, "h": 142}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}]`

Appearance: `[{"nodeId": "2:3902", "cornerRadius": 24}]`

Resources: `[{"nodeId": "2:3902", "path": "assets/seasonal-harvest@3x.png", "availability": "Reference only; asset bytes not supplied in task evidence."}, {"nodeId": "2:3902", "path": "assets/seasonal-harvest@2x.png", "availability": "Reference only; asset bytes not supplied in task evidence."}]`

Accessibility (proposed): Avoid redundant decorative focus; expose meaningful text; use native system status/gesture UI.

### email-login-intro — heading and supporting copy

Nodes: 2:3903, 2:3904, 2:3905. Group: Logical region rooted at 2:3903; nested nodes retain IDs; overlapping container entries specify layout only.

Copy: Welcome back.; Good things are growing. Let’s get you in.

Layout: `[{"nodeId": "2:3903", "observedBox": {"x": 299, "y": -171, "w": 342, "h": 70}, "observedLayout": {"mode": "VERTICAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}, "derivedScreenBox": {"x": 24, "y": 279, "w": 342, "h": 70}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:3904", "observedBox": {"x": 299, "y": -171, "w": 342, "h": 41}, "observedLayout": null, "derivedScreenBox": {"x": 24, "y": 279, "w": 342, "h": 41}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:3905", "observedBox": {"x": 299, "y": -122, "w": 342, "h": 21}, "observedLayout": null, "derivedScreenBox": {"x": 24, "y": 328, "w": 342, "h": 21}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}]`

Appearance: `[{"nodeId": "2:3903"}, {"nodeId": "2:3904", "font": {"family": "Lora", "style": "Regular", "size": 32, "weight": 400, "lineHeight": "auto", "letterSpacing": -1, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"nodeId": "2:3905", "font": {"family": "Inter", "style": "Regular", "size": 14, "weight": 400, "lineHeight": 21, "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}]`

Resources: `[]`

Accessibility (proposed): Avoid redundant decorative focus; expose meaningful text; use native system status/gesture UI.

### email-login-method — segmented selector container

Nodes: 2:3906. Group: Logical region rooted at 2:3906; nested nodes retain IDs; overlapping container entries specify layout only.

Copy: None.

Layout: `[{"nodeId": "2:3906", "observedBox": {"x": 299, "y": -77, "w": 342, "h": 46}, "observedLayout": {"mode": "HORIZONTAL", "itemSpacing": 4, "padding": {"t": 4, "r": 4, "b": 4, "l": 4}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 24, "y": 373, "w": 342, "h": 46}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}]`

Appearance: `[{"nodeId": "2:3906", "fills": [{"hex": "#f1f0e6", "opacity": 1}], "cornerRadius": 12}]`

Resources: `[]`

Accessibility (proposed): Avoid redundant decorative focus; expose meaningful text; use native system status/gesture UI.

### email-login-email-tab — selected method tab

Nodes: 2:3907, 2:3908. Group: Logical region rooted at 2:3907; nested nodes retain IDs; overlapping container entries specify layout only.

Copy: Email

Layout: `[{"nodeId": "2:3907", "observedBox": {"x": 303, "y": -73, "w": 165, "h": 38}, "observedLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FILL"}, "derivedScreenBox": {"x": 28, "y": 377, "w": 165, "h": 38}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:3908", "observedBox": {"x": 368.5, "y": -62, "w": 34, "h": 16}, "observedLayout": null, "derivedScreenBox": {"x": 93.5, "y": 388, "w": 34, "h": 16}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}]`

Appearance: `[{"nodeId": "2:3907", "fills": [{"hex": "#ffffff", "opacity": 1}], "cornerRadius": 9}, {"nodeId": "2:3908", "font": {"family": "Inter", "style": "Semi Bold", "size": 13, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}]`

Resources: `[]`

Accessibility (proposed): Expose labeled accessible control, with input value protected for password; confirm hit area and focus order.

### email-login-phone-tab — alternate method tab

Nodes: 2:3909, 2:3910. Group: Logical region rooted at 2:3909; nested nodes retain IDs; overlapping container entries specify layout only.

Copy: Phone

Layout: `[{"nodeId": "2:3909", "observedBox": {"x": 472, "y": -73, "w": 165, "h": 38}, "observedLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FILL"}, "derivedScreenBox": {"x": 197, "y": 377, "w": 165, "h": 38}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:3910", "observedBox": {"x": 535, "y": -62, "w": 39, "h": 16}, "observedLayout": null, "derivedScreenBox": {"x": 260, "y": 388, "w": 39, "h": 16}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}]`

Appearance: `[{"nodeId": "2:3909", "fills": [{"hex": "#f1f0e6", "opacity": 1}], "cornerRadius": 9}, {"nodeId": "2:3910", "font": {"family": "Inter", "style": "Regular", "size": 13, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}]`

Resources: `[]`

Accessibility (proposed): Expose labeled accessible control, with input value protected for password; confirm hit area and focus order.

### email-login-credentials — form layout

Nodes: 2:3911. Group: Logical region rooted at 2:3911; nested nodes retain IDs; overlapping container entries specify layout only.

Copy: None.

Layout: `[{"nodeId": "2:3911", "observedBox": {"x": 299, "y": -7, "w": 342, "h": 201}, "observedLayout": {"mode": "VERTICAL", "itemSpacing": 18, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}, "derivedScreenBox": {"x": 24, "y": 443, "w": 342, "h": 201}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}]`

Appearance: `[{"nodeId": "2:3911"}]`

Resources: `[]`

Accessibility (proposed): Avoid redundant decorative focus; expose meaningful text; use native system status/gesture UI.

### email-login-email — email input

Nodes: 2:3912, 2:3913, 2:3914, 2:4549, 2:4550, 2:3916. Group: Logical region rooted at 2:3912; nested nodes retain IDs; overlapping container entries specify layout only.

Copy: Email address; emma.wilson@email.com

Layout: `[{"nodeId": "2:3912", "observedBox": {"x": 299, "y": -7, "w": 342, "h": 75}, "observedLayout": {"mode": "VERTICAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}, "derivedScreenBox": {"x": 24, "y": 443, "w": 342, "h": 75}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:3913", "observedBox": {"x": 299, "y": -7, "w": 81, "h": 15}, "observedLayout": null, "derivedScreenBox": {"x": 24, "y": 443, "w": 81, "h": 15}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:3914", "observedBox": {"x": 299, "y": 16, "w": 342, "h": 52}, "observedLayout": {"mode": "HORIZONTAL", "itemSpacing": 10, "padding": {"t": 0, "r": 16, "b": 0, "l": 16}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 24, "y": 466, "w": 342, "h": 52}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:4549", "observedBox": {"x": 315, "y": 33, "w": 18, "h": 18}, "observedLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 40, "y": 483, "w": 18, "h": 18}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:4550", "observedBox": {"x": 316.4993896484375, "y": 36.0005989074707, "w": 15.001199722290039, "h": 11.998800277709961}, "observedLayout": null, "derivedScreenBox": {"x": 41.4993896484375, "y": 486.0005989074707, "w": 15.001199722290039, "h": 11.998800277709961}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:3916", "observedBox": {"x": 343, "y": 33.5, "w": 282, "h": 17}, "observedLayout": null, "derivedScreenBox": {"x": 68, "y": 483.5, "w": 282, "h": 17}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}]`

Appearance: `[{"nodeId": "2:3912"}, {"nodeId": "2:3913", "font": {"family": "Inter", "style": "Semi Bold", "size": 12, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"nodeId": "2:3914", "fills": [{"hex": "#ffffff", "opacity": 1}], "strokes": [{"hex": "#e1e4d8", "opacity": 1}], "strokeWeight": 1, "cornerRadius": 12}, {"nodeId": "2:4549"}, {"nodeId": "2:4550"}, {"nodeId": "2:3916", "font": {"family": "Inter", "style": "Regular", "size": 14, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}]`

Resources: `[{"nodeId": "2:4550", "path": "assets/vector-228.svg", "availability": "Reference only; asset bytes not supplied in task evidence."}]`

Accessibility (proposed): Expose labeled accessible control, with input value protected for password; confirm hit area and focus order.

### email-login-password — secure password input

Nodes: 2:3917, 2:3918, 2:3919, 2:4552, 2:4553, 2:3921, 2:4555, 2:4556. Group: Logical region rooted at 2:3917; nested nodes retain IDs; overlapping container entries specify layout only.

Copy: Password; ••••••••••

Layout: `[{"nodeId": "2:3917", "observedBox": {"x": 299, "y": 86, "w": 342, "h": 75}, "observedLayout": {"mode": "VERTICAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}, "derivedScreenBox": {"x": 24, "y": 536, "w": 342, "h": 75}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:3918", "observedBox": {"x": 299, "y": 86, "w": 57, "h": 15}, "observedLayout": null, "derivedScreenBox": {"x": 24, "y": 536, "w": 57, "h": 15}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:3919", "observedBox": {"x": 299, "y": 109, "w": 342, "h": 52}, "observedLayout": {"mode": "HORIZONTAL", "itemSpacing": 10, "padding": {"t": 0, "r": 16, "b": 0, "l": 16}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 24, "y": 559, "w": 342, "h": 52}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:4552", "observedBox": {"x": 315, "y": 126, "w": 18, "h": 18}, "observedLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 40, "y": 576, "w": 18, "h": 18}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:4553", "observedBox": {"x": 317.25, "y": 127.49939727783203, "w": 13.5, "h": 15.001199722290039}, "observedLayout": null, "derivedScreenBox": {"x": 42.25, "y": 577.499397277832, "w": 13.5, "h": 15.001199722290039}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:3921", "observedBox": {"x": 343, "y": 126.5, "w": 254, "h": 17}, "observedLayout": null, "derivedScreenBox": {"x": 68, "y": 576.5, "w": 254, "h": 17}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:4555", "observedBox": {"x": 607, "y": 126, "w": 18, "h": 18}, "observedLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 332, "y": 576, "w": 18, "h": 18}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:4556", "observedBox": {"x": 608.4993896484375, "y": 127.49939727783203, "w": 15.001199722290039, "h": 15.001199722290039}, "observedLayout": null, "derivedScreenBox": {"x": 333.4993896484375, "y": 577.499397277832, "w": 15.001199722290039, "h": 15.001199722290039}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}]`

Appearance: `[{"nodeId": "2:3917"}, {"nodeId": "2:3918", "font": {"family": "Inter", "style": "Semi Bold", "size": 12, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"nodeId": "2:3919", "fills": [{"hex": "#ffffff", "opacity": 1}], "strokes": [{"hex": "#e1e4d8", "opacity": 1}], "strokeWeight": 1, "cornerRadius": 12}, {"nodeId": "2:4552"}, {"nodeId": "2:4553"}, {"nodeId": "2:3921", "font": {"family": "Inter", "style": "Regular", "size": 14, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"nodeId": "2:4555"}, {"nodeId": "2:4556"}]`

Resources: `[{"nodeId": "2:4553", "path": "assets/vector-190.svg", "availability": "Reference only; asset bytes not supplied in task evidence."}, {"nodeId": "2:4556", "path": "assets/vector-192.svg", "availability": "Reference only; asset bytes not supplied in task evidence."}]`

Accessibility (proposed): Expose labeled accessible control, with input value protected for password; confirm hit area and focus order.

### email-login-visibility — password visibility affordance

Nodes: 2:4555, 2:4556. Group: Logical region rooted at 2:4555; nested nodes retain IDs; overlapping container entries specify layout only.

Copy: None.

Layout: `[{"nodeId": "2:4555", "observedBox": {"x": 607, "y": 126, "w": 18, "h": 18}, "observedLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 332, "y": 576, "w": 18, "h": 18}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:4556", "observedBox": {"x": 608.4993896484375, "y": 127.49939727783203, "w": 15.001199722290039, "h": 15.001199722290039}, "observedLayout": null, "derivedScreenBox": {"x": 333.4993896484375, "y": 577.499397277832, "w": 15.001199722290039, "h": 15.001199722290039}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}]`

Appearance: `[{"nodeId": "2:4555"}, {"nodeId": "2:4556"}]`

Resources: `[{"nodeId": "2:4556", "path": "assets/vector-192.svg", "availability": "Reference only; asset bytes not supplied in task evidence."}]`

Accessibility (proposed): Expose labeled accessible control, with input value protected for password; confirm hit area and focus order.

### email-login-forgot — recovery link

Nodes: 2:3923. Group: Logical region rooted at 2:3923; nested nodes retain IDs; overlapping container entries specify layout only.

Copy: Forgot password?

Layout: `[{"nodeId": "2:3923", "observedBox": {"x": 299, "y": 179, "w": 342, "h": 15}, "observedLayout": null, "derivedScreenBox": {"x": 24, "y": 629, "w": 342, "h": 15}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}]`

Appearance: `[{"nodeId": "2:3923", "font": {"family": "Inter", "style": "Semi Bold", "size": 12, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "RIGHT"}, "color": {"hex": "#315d3d", "opacity": 1}}]`

Resources: `[]`

Accessibility (proposed): Expose labeled accessible control, with input value protected for password; confirm hit area and focus order.

### email-login-login — primary submit button

Nodes: 2:3924, 2:3925, 2:4558, 2:4559. Group: Logical region rooted at 2:3924; nested nodes retain IDs; overlapping container entries specify layout only.

Copy: Log in

Layout: `[{"nodeId": "2:3924", "observedBox": {"x": 299, "y": 218, "w": 342, "h": 52}, "observedLayout": {"mode": "HORIZONTAL", "itemSpacing": 9, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 24, "y": 668, "w": 342, "h": 52}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:3925", "observedBox": {"x": 436, "y": 235.5, "w": 41, "h": 17}, "observedLayout": null, "derivedScreenBox": {"x": 161, "y": 685.5, "w": 41, "h": 17}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:4558", "observedBox": {"x": 486, "y": 235, "w": 18, "h": 18}, "observedLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 211, "y": 685, "w": 18, "h": 18}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:4559", "observedBox": {"x": 489.7493896484375, "y": 238.74940490722656, "w": 10.501199722290039, "h": 10.501199722290039}, "observedLayout": null, "derivedScreenBox": {"x": 214.7493896484375, "y": 688.7494049072266, "w": 10.501199722290039, "h": 10.501199722290039}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}]`

Appearance: `[{"nodeId": "2:3924", "fills": [{"hex": "#315d3d", "opacity": 1}], "strokes": [{"hex": "#315d3d", "opacity": 1}], "strokeWeight": 0, "cornerRadius": 12}, {"nodeId": "2:3925", "font": {"family": "Inter", "style": "Semi Bold", "size": 14, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#faf8f1", "opacity": 1}}, {"nodeId": "2:4558"}, {"nodeId": "2:4559"}]`

Resources: `[{"nodeId": "2:4559", "path": "assets/vector-36.svg", "availability": "Reference only; asset bytes not supplied in task evidence."}]`

Accessibility (proposed): Expose labeled accessible control, with input value protected for password; confirm hit area and focus order.

### email-login-account — account footer layout

Nodes: 2:3927. Group: Logical region rooted at 2:3927; nested nodes retain IDs; overlapping container entries specify layout only.

Copy: None.

Layout: `[{"nodeId": "2:3927", "observedBox": {"x": 299, "y": 294, "w": 342, "h": 49}, "observedLayout": {"mode": "VERTICAL", "itemSpacing": 18, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "HUG"}, "derivedScreenBox": {"x": 24, "y": 744, "w": 342, "h": 49}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}]`

Appearance: `[{"nodeId": "2:3927"}]`

Resources: `[]`

Accessibility (proposed): Avoid redundant decorative focus; expose meaningful text; use native system status/gesture UI.

### email-login-signup — account creation link

Nodes: 2:3928. Group: Logical region rooted at 2:3928; nested nodes retain IDs; overlapping container entries specify layout only.

Copy: New to the farm? Create an account

Layout: `[{"nodeId": "2:3928", "observedBox": {"x": 357.5, "y": 294, "w": 225, "h": 16}, "observedLayout": null, "derivedScreenBox": {"x": 82.5, "y": 744, "w": 225, "h": 16}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}]`

Appearance: `[{"nodeId": "2:3928", "font": {"family": "", "style": "", "size": 13, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}}]`

Resources: `[]`

Accessibility (proposed): Expose labeled accessible control, with input value protected for password; confirm hit area and focus order.

### email-login-trust — trust footer

Nodes: 2:3929, 2:4561, 2:4562, 2:3931. Group: Logical region rooted at 2:3929; nested nodes retain IDs; overlapping container entries specify layout only.

Copy: Your information stays safe with us.

Layout: `[{"nodeId": "2:3929", "observedBox": {"x": 367, "y": 328, "w": 206, "h": 15}, "observedLayout": {"mode": "HORIZONTAL", "itemSpacing": 6, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}, "derivedScreenBox": {"x": 92, "y": 778, "w": 206, "h": 15}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:4561", "observedBox": {"x": 367, "y": 328, "w": 15, "h": 15}, "observedLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 92, "y": 778, "w": 15, "h": 15}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:4562", "observedBox": {"x": 369.50048828125, "y": 329.24951171875, "w": 9.99899959564209, "h": 12.5024995803833}, "observedLayout": null, "derivedScreenBox": {"x": 94.50048828125, "y": 779.24951171875, "w": 9.99899959564209, "h": 12.5024995803833}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:3931", "observedBox": {"x": 388, "y": 329, "w": 185, "h": 13}, "observedLayout": null, "derivedScreenBox": {"x": 113, "y": 779, "w": 185, "h": 13}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}]`

Appearance: `[{"nodeId": "2:3929"}, {"nodeId": "2:4561"}, {"nodeId": "2:4562"}, {"nodeId": "2:3931", "font": {"family": "Inter", "style": "Regular", "size": 11, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}]`

Resources: `[{"nodeId": "2:4562", "path": "assets/vector-236.svg", "availability": "Reference only; asset bytes not supplied in task evidence."}]`

Accessibility (proposed): Avoid redundant decorative focus; expose meaningful text; use native system status/gesture UI.

### email-login-home — system gesture region

Nodes: 2:3932, 2:3933. Group: Logical region rooted at 2:3932; nested nodes retain IDs; overlapping container entries specify layout only.

Copy: None.

Layout: `[{"nodeId": "2:3932", "observedBox": {"x": 275, "y": 420, "w": 390, "h": 30}, "observedLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 8, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "MAX", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 0, "y": 870, "w": 390, "h": 30}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}, {"nodeId": "2:3933", "observedBox": {"x": 407, "y": 438, "w": 126, "h": 4}, "observedLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 132, "y": 888, "w": 126, "h": 4}, "derivation": "Subtract root x=275, y=-450; no responsive inference."}]`

Appearance: `[{"nodeId": "2:3932"}, {"nodeId": "2:3933", "fills": [{"hex": "#263c2d", "opacity": 1}], "cornerRadius": 100}]`

Resources: `[]`

Accessibility (proposed): Avoid redundant decorative focus; expose meaningful text; use native system status/gesture UI.

## Flows

- Tap email-login-back → unknown; sourceKind unknown. Visible affordance only; destination, guard and back behavior unresolved.
- Tap email-login-email-tab → unknown; sourceKind unknown. Visible affordance only; destination, guard and back behavior unresolved.
- Tap email-login-phone-tab → unknown; sourceKind unknown. Visible affordance only; destination, guard and back behavior unresolved.
- Edit/focus email-login-email → unknown; sourceKind unknown. Visible affordance only; destination, guard and back behavior unresolved.
- Edit/focus email-login-password → unknown; sourceKind unknown. Visible affordance only; destination, guard and back behavior unresolved.
- Tap email-login-visibility → unknown; sourceKind unknown. Visible affordance only; destination, guard and back behavior unresolved.
- Tap email-login-forgot → unknown; sourceKind unknown. Visible affordance only; destination, guard and back behavior unresolved.
- Tap email-login-login → unknown; sourceKind unknown. Visible affordance only; destination, guard and back behavior unresolved.
- Tap email-login-signup → unknown; sourceKind unknown. Visible affordance only; destination, guard and back behavior unresolved.

## Acceptance criteria

AC-EL-01: Given the 390×900 source state, when the screen is rendered, then all regions, geometry, copy and observed appearance match EL-I01 and component specifications.
AC-EL-02: Given static evidence, when flows are documented, then every interactive element has an unknown flow and no route/API is promoted to approved behavior.
AC-EL-03 (proposed): Given approved interaction/API/accessibility decisions, when implemented, then runtime cases below meet their concrete oracles. This criterion awaits decisions.

## Dependencies, impacts and implementation notes

Dependencies: routing and auth contracts, asset/font access, keyboard/safe-area rules, accessibility decisions and mixed signup text metadata. Suggested branch: feature/email-login-screen (proposal, no Jira key assigned). Estimates deferred pending scope decisions.

API impact: unknown authentication endpoint, request/response and failure contracts. Data impact: credential input and session handling unknown; sample text is not a real credential fixture mandate. Security impact: password masking observed; storage, logging, session/token and reveal lifecycle contracts unresolved. Environment impact: no changes authorized in this analysis; endpoint and secret configuration needs await backend decisions.

Use shared resource tokens and licensed fonts; inject authentication/navigation dependencies. These are implementation recommendations, not observed design evidence. No analytics scope is approved.

## Unit and UI test subtasks

All cases below are specifications, not execution results. Proposed or unknown cases cannot pass a production approval gate until their dependencies are resolved.

### EL-U01 — Observed presentation data

Unit; behavior: observed; categories: initial-state

Components: email-login-email-tab, email-login-phone-tab, email-login-email, email-login-password, email-login-intro, email-login-signup, email-login-trust

Preconditions: Design adapter or presentation model with source fixture.

Steps:
1. Load node 2:3888.
2. Read method labels, credential strings, heading, footer.

Expected:
- Email label and white selected appearance are represented; Phone is muted.
- Email sample is emma.wilson@email.com and password display is ten bullets; do not derive actual password.
- All exact strings match source; no approved route/API is attached.

### EL-U-back — Unresolved route provenance: back

Unit; behavior: unknown; categories: navigation

Components: email-login-back

Preconditions: Draft design specification; no approved routing contract.

Steps:
1. Read flow for back.
2. Check route metadata against source evidence.

Expected:
- destination is unknown and sourceKind is unknown.
- No home/onboarding/phone/recovery route is represented as observed or approved.

### EL-U-email-tab — Unresolved route provenance: email-tab

Unit; behavior: unknown; categories: navigation

Components: email-login-email-tab

Preconditions: Draft design specification; no approved routing contract.

Steps:
1. Read flow for email-tab.
2. Check route metadata against source evidence.

Expected:
- destination is unknown and sourceKind is unknown.
- No home/onboarding/phone/recovery route is represented as observed or approved.

### EL-U-phone-tab — Unresolved route provenance: phone-tab

Unit; behavior: unknown; categories: navigation

Components: email-login-phone-tab

Preconditions: Draft design specification; no approved routing contract.

Steps:
1. Read flow for phone-tab.
2. Check route metadata against source evidence.

Expected:
- destination is unknown and sourceKind is unknown.
- No home/onboarding/phone/recovery route is represented as observed or approved.

### EL-U-forgot — Unresolved route provenance: forgot

Unit; behavior: unknown; categories: navigation

Components: email-login-forgot

Preconditions: Draft design specification; no approved routing contract.

Steps:
1. Read flow for forgot.
2. Check route metadata against source evidence.

Expected:
- destination is unknown and sourceKind is unknown.
- No home/onboarding/phone/recovery route is represented as observed or approved.

### EL-U-signup — Unresolved route provenance: signup

Unit; behavior: unknown; categories: navigation

Components: email-login-signup

Preconditions: Draft design specification; no approved routing contract.

Steps:
1. Read flow for signup.
2. Check route metadata against source evidence.

Expected:
- destination is unknown and sourceKind is unknown.
- No home/onboarding/phone/recovery route is represented as observed or approved.

### EL-U-login — Unresolved route provenance: login

Unit; behavior: unknown; categories: navigation

Components: email-login-login

Preconditions: Draft design specification; no approved routing contract.

Steps:
1. Read flow for login.
2. Check route metadata against source evidence.

Expected:
- destination is unknown and sourceKind is unknown.
- No home/onboarding/phone/recovery route is represented as observed or approved.

### EL-U02 — Proposed validation boundaries

Unit; behavior: proposed; categories: validation

Components: email-login-email, email-login-password, email-login-login

Preconditions: Pending approved input rules; injected service spy. Proposed rules: trim email whitespace, reject empty/malformed email and empty password.

Steps:
1. Submit email empty, bad@, then spaced emma.wilson@email.com with password empty.
2. Submit spaced email with test password Farm!234.

Expected:
- Proposed: each invalid combination produces one field error and zero service calls.
- Proposed: valid combination sends one call with trimmed email and unchanged password; maximum length/Unicode rules remain unresolved.

### EL-U03 — Proposed repeated submission and success

Unit; behavior: proposed; categories: rapid-tap, navigation

Components: email-login-login, email-login-email, email-login-password

Preconditions: Pending request and success-route decisions; delayed stub; Farm!234 test password.

Steps:
1. Submit emma.wilson@email.com / Farm!234 ten times before completing first response.
2. Resolve success.

Expected:
- Proposed: exactly one request while pending and loading=true.
- Proposed: loading=false after completion; exactly one navigation event only to subsequently approved route, whose identity is unresolved.

### EL-U04 — Proposed failures and cancellation

Unit; behavior: proposed; categories: errors, lifecycle

Components: email-login-login, email-login-email, email-login-password, email-login-back

Preconditions: Pending API/error/lifecycle contracts; injected failing/cancellable stub.

Steps:
1. Submit valid test credentials; return unauthorized.
2. Retry; return timeout/offline.
3. Retry and dismiss screen before completion.

Expected:
- Proposed: no success navigation on any failure; loading resets and a recoverable error state is exposed.
- Proposed: dismissal cancels pending request once; late response changes neither dismissed state nor navigation.
- Error copy, retention and retry policy require decisions.

### EL-U05 — Proposed visibility toggle

Unit; behavior: proposed; categories: initial-state, lifecycle

Components: email-login-visibility, email-login-password

Preconditions: Pending visibility policy; secure password Farm!234.

Steps:
1. Toggle eye-off once then again.
2. Background and restore after revealing.

Expected:
- Proposed: first toggle reveals identical underlying value; second masks it without mutation or network call.
- Proposed: background restoration is masked; accessible action label tracks state.

### EL-I01 — Full reference layout and copy

UI; behavior: observed; categories: presence, visual

Components: email-login-canvas, email-login-status, email-login-content, email-login-navigation, email-login-back, email-login-brand, email-login-balance, email-login-hero, email-login-intro, email-login-method, email-login-email-tab, email-login-phone-tab, email-login-credentials, email-login-email, email-login-password, email-login-visibility, email-login-forgot, email-login-login, email-login-account, email-login-signup, email-login-trust, email-login-home

Preconditions: Reference fixture state at 390×900; app capture currently unavailable.

Steps:
1. Render reference state and inspect every component against design.png and node boxes.

Expected:
- Background #faf8f1; status region y=0..50; content y=50..870 with 24 side padding and 24 major gaps.
- Navigation y=62; centered brand with 22×22 balance spacer. Hero x=24,y=113,342×142,radius24.
- Heading x=24,y=279; selector y=373,h46; email label y=443 and input y=466,h52; password label y=536 and input y=559,h52.
- Recovery y=629; Log in y=668,342×52; account prompt y=744; trust y=778; handle x=132,y=888,126×4.
- All source copy, fonts, fills, radii and icons match component specifications; screenshot signup has muted lead-in and green bold action, exact runs unresolved.

### EL-I02 — No observed post-tap screens

UI; behavior: unknown; categories: navigation

Components: email-login-back, email-login-email-tab, email-login-phone-tab, email-login-email, email-login-password, email-login-visibility, email-login-forgot, email-login-login, email-login-signup

Preconditions: Source tree/screenshot only; routing unavailable.

Steps:
1. Inspect all interactive affordances and corresponding flow records.

Expected:
- Back, Email, Phone, email input, password input, eye-off, Forgot password?, Log in and signup each have a flow with unknown destination.
- No runtime transition is asserted as observed.

### EL-I03 — Proposed hit-region isolation

UI; behavior: proposed; categories: rapid-tap, navigation

Components: email-login-back, email-login-brand, email-login-hero, email-login-balance, email-login-trust, email-login-email-tab, email-login-phone-tab, email-login-email, email-login-password, email-login-visibility, email-login-forgot, email-login-login, email-login-signup

Preconditions: Pending approved hit targets; interactive build and action spies.

Steps:
1. Tap center of each actionable control once.
2. Tap brand, hero, trust message, balance spacer and New to the farm? lead-in.
3. Rapidly tap Log in ten times while pending.

Expected:
- Proposed: each control triggers exactly its own action once; decorative taps trigger zero actions.
- Proposed: signup lead-in triggers zero signup actions, pending substring decision.
- Proposed: pending submission produces one service request and no duplicate route events.

### EL-I04 — Proposed keyboard and compact viewport

UI; behavior: proposed; categories: responsive

Components: email-login-content, email-login-email, email-login-password, email-login-login, email-login-home

Preconditions: Pending device/keyboard policy; 320×568 and 390×900 portrait, keyboard shown.

Steps:
1. Focus email then password; show keyboard.
2. Scroll to Log in and submit.
3. Dismiss keyboard.

Expected:
- Proposed: focused field and Log in remain reachable; no horizontal clipping/overlap.
- Proposed: safe-area home region is respected and content restores without lost input.

### EL-I05 — Proposed accessible interaction

UI; behavior: proposed; categories: accessibility, responsive

Components: email-login-back, email-login-brand, email-login-hero, email-login-intro, email-login-email-tab, email-login-phone-tab, email-login-email, email-login-password, email-login-visibility, email-login-forgot, email-login-login, email-login-signup, email-login-trust

Preconditions: Pending accessibility decisions; VoiceOver and largest supported Dynamic Type enabled.

Steps:
1. Traverse from back through heading, method tabs, fields, visibility, recovery, submit and signup.
2. Toggle visibility; inspect password announcement.
3. Activate every action with VoiceOver.

Expected:
- Proposed: labels and traits identify every control; Email announces selected and Password secure.
- Proposed: plaintext password is never spoken; visibility action label changes.
- Proposed: decorative sprout, mail, lock, arrows, shield, hero and balance do not add redundant focus stops.
- Proposed: text does not truncate at approved text sizes; expanded touch targets do not overlap.

### EL-I06 — Proposed errors and retry

UI; behavior: proposed; categories: errors

Components: email-login-email, email-login-password, email-login-login

Preconditions: Pending error UI/API decision; unauthorized/offline stubs.

Steps:
1. Submit valid-shaped credentials with unauthorized response.
2. Repeat with offline response.
3. Retry after service recovers.

Expected:
- Proposed: stay on login, no success destination; show accessible error feedback and return submit to usable state.
- Proposed: successful retry makes one new request; exact error wording and success destination unresolved.

## Open questions

- What are the approved back, Phone, recovery, account-creation and successful-login destinations, and stack/back behavior?
- Does tapping the selected Email tab preserve values and do method switches retain or clear credentials?
- Is emma.wilson@email.com sample content or an initial value? What initial state is required?
- What are email normalization, validity/length rules and password length/character rules?
- What are API endpoint, request/response, errors, timeout, cancellation, offline and session/token handling contracts?
- Should eye-off toggle visibility, and what are secure re-masking and lifecycle rules?
- What is the precise clickable signup substring and hit area; what are its missing mixed typography/color runs?
- What are supported devices, Dynamic Type, keyboard/scroll behavior, safe-area rules, locales and themes?
- What are accessible names, focus order, announcements, hit-target sizes and contrast expectations?
- Can the referenced PNG/SVG files and font licensing/registration details be provided for faithful implementation?

## Definition of done

Resolve product contracts and approve the consolidated documentation; obtain assets/fonts; implement agreed scope; execute linked cases with receipts; capture real app at matching viewport and inspect component fidelity with agreed tolerances; verify accessibility; render Jira payload and read back any authorized future issue/subtask writes. None of these execution gates is claimed passed by this draft.

## Evidence and limits

- Only supplied static node tree and screenshot inspected; no live Figma/prototype access used.
- No app source modified, simulator/device capture, executed unit/UI tests or visual comparison available.
- No Jira issue created/read back, workflow state initialized/changed, approval captured or remote write attempted.
- Referenced asset bytes and mixed signup text runs not supplied.
