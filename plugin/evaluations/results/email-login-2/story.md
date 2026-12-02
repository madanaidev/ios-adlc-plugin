# Draft Jira story — Login with email

As a returning customer, I want the supplied email login presentation so I can identify the sign-in controls. Authentication outcomes require product/API decisions before implementation acceptance.

**Source:** Page 1, Figma node `2:3888`; 390×900 design. Screenshot inspected directly. No live Jira ticket created.

## Scope and responsibilities

Implement the source visual regions below after approval. Separate presentation/resources from unresolved authentication and navigation decisions. No observed overlay; harvest is a bounded rounded image. Container IDs describe layout ownership; leaf IDs describe copy/control/resource responsibilities.

Root background #faf8f1. Source frame origin (275,−450); all screen-relative coordinates below are derived by subtracting that origin. Status region 50 high, content 820 high, home region 30 high. Content stack has 24 spacing, 24 horizontal padding, 12 top and 16 bottom padding. Adaptive sizing, keyboard behavior and OS safe-area mappings remain unresolved.

### EL-screen — Screen canvas

Source nodes: `2:3888`. Role: screen.

Layout: `{"sourceKind": "observed", "absoluteBox": {"x": 275, "y": -450, "w": 390, "h": 900}, "exportedLayout": {"mode": "VERTICAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenRelativeBox": {"sourceKind": "derived", "method": "x minus 275, y plus 450; width/height unchanged", "x": 0, "y": 0, "w": 390, "h": 900}, "nodeGeometry": [{"nodeId": "2:3888", "box": {"x": 275, "y": -450, "w": 390, "h": 900}, "layout": {"mode": "VERTICAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FIXED", "sizingV": "FIXED"}}]}`

Appearance: `{"sourceKind": "observed", "nodes": [{"id": "2:3888", "fills": [{"hex": "#faf8f1", "opacity": 1}]}]}`

Copy: None exported. Resources: None exported.

Accessibility: unknown in source; proposed semantics and hit targets require approval. Interactive: False.

### EL-status — Status bar

Source nodes: `2:3889`, `2:3890`, `2:3891`, `2:4534`, `2:4535`, `2:4537`, `2:4538`, `2:4540`, `2:4541`. Role: system chrome.

Layout: `{"sourceKind": "observed", "absoluteBox": {"x": 275, "y": -450, "w": 390, "h": 50}, "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 24, "b": 0, "l": 24}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedScreenRelativeBox": {"sourceKind": "derived", "method": "x minus 275, y plus 450; width/height unchanged", "x": 0, "y": 0, "w": 390, "h": 50}, "nodeGeometry": [{"nodeId": "2:3889", "box": {"x": 275, "y": -450, "w": 390, "h": 50}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 24, "b": 0, "l": 24}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}}, {"nodeId": "2:3890", "box": {"x": 299, "y": -433.5, "w": 30, "h": 17}, "layout": null}, {"nodeId": "2:3891", "box": {"x": 572, "y": -433.5, "w": 69, "h": 17}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 5, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}}, {"nodeId": "2:4534", "box": {"x": 572, "y": -433.5, "w": 17, "h": 17}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4535", "box": {"x": 572, "y": -429.77191162109375, "w": 16.31999969482422, "h": 10.393799781799316}, "layout": null}, {"nodeId": "2:4537", "box": {"x": 594, "y": -433.5, "w": 17, "h": 17}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4538", "box": {"x": 594.8499755859375, "y": -430.6643981933594, "w": 14.570448875427246, "h": 10.479022979736328}, "layout": null}, {"nodeId": "2:4540", "box": {"x": 616, "y": -433.5, "w": 25, "h": 17}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4541", "box": {"x": 616, "y": -430.1000061035156, "w": 24.400089263916016, "h": 11.050000190734863}, "layout": null}]}`

Appearance: `{"sourceKind": "observed", "nodes": [{"id": "2:3889"}, {"id": "2:3890", "font": {"family": "Inter", "style": "Semi Bold", "size": 14, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"id": "2:3891"}, {"id": "2:4534"}, {"id": "2:4535"}, {"id": "2:4537"}, {"id": "2:4538"}, {"id": "2:4540"}, {"id": "2:4541"}]}`

Copy: `9:41`. Resources: `assets/vector.svg`, `assets/vector-2.svg`, `assets/vector-4.svg`.

Accessibility: unknown in source; proposed semantics and hit targets require approval. Interactive: False.

### EL-content — Content stack

Source nodes: `2:3895`. Role: layout region.

Layout: `{"sourceKind": "observed", "absoluteBox": {"x": 275, "y": -400, "w": 390, "h": 820}, "exportedLayout": {"mode": "VERTICAL", "itemSpacing": 24, "padding": {"t": 12, "r": 24, "b": 16, "l": 24}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "FILL"}, "derivedScreenRelativeBox": {"sourceKind": "derived", "method": "x minus 275, y plus 450; width/height unchanged", "x": 0, "y": 50, "w": 390, "h": 820}, "nodeGeometry": [{"nodeId": "2:3895", "box": {"x": 275, "y": -400, "w": 390, "h": 820}, "layout": {"mode": "VERTICAL", "itemSpacing": 24, "padding": {"t": 12, "r": 24, "b": 16, "l": 24}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "FILL"}}]}`

Appearance: `{"sourceKind": "observed", "nodes": [{"id": "2:3895"}]}`

Copy: None exported. Resources: None exported.

Accessibility: unknown in source; proposed semantics and hit targets require approval. Interactive: False.

### EL-nav — Navigation row

Source nodes: `2:3896`. Role: layout region.

Layout: `{"sourceKind": "observed", "absoluteBox": {"x": 299, "y": -388, "w": 342, "h": 27}, "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "HUG"}, "derivedScreenRelativeBox": {"sourceKind": "derived", "method": "x minus 275, y plus 450; width/height unchanged", "x": 24, "y": 62, "w": 342, "h": 27}, "nodeGeometry": [{"nodeId": "2:3896", "box": {"x": 299, "y": -388, "w": 342, "h": 27}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "HUG"}}]}`

Appearance: `{"sourceKind": "observed", "nodes": [{"id": "2:3896"}]}`

Copy: None exported. Resources: None exported.

Accessibility: unknown in source; proposed semantics and hit targets require approval. Interactive: False.

### EL-back — Back arrow

Source nodes: `2:4543`, `2:4544`. Role: button affordance.

Layout: `{"sourceKind": "observed", "absoluteBox": {"x": 299, "y": -385.5, "w": 22, "h": 22}, "exportedLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenRelativeBox": {"sourceKind": "derived", "method": "x minus 275, y plus 450; width/height unchanged", "x": 24, "y": 64.5, "w": 22, "h": 22}, "nodeGeometry": [{"nodeId": "2:4543", "box": {"x": 299, "y": -385.5, "w": 22, "h": 22}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4544", "box": {"x": 303.5826110839844, "y": -380.9173889160156, "w": 12.834800720214844, "h": 12.834800720214844}, "layout": null}]}`

Appearance: `{"sourceKind": "observed", "nodes": [{"id": "2:4543"}, {"id": "2:4544"}]}`

Copy: None exported. Resources: `assets/vector-208.svg`.

Accessibility: unknown in source; proposed semantics and hit targets require approval. Interactive: True.

### EL-brand — Brand

Source nodes: `2:3898`, `2:4546`, `2:4547`, `2:3900`. Role: branding.

Layout: `{"sourceKind": "observed", "absoluteBox": {"x": 400, "y": -388, "w": 140, "h": 27}, "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}, "derivedScreenRelativeBox": {"sourceKind": "derived", "method": "x minus 275, y plus 450; width/height unchanged", "x": 125, "y": 62, "w": 140, "h": 27}, "nodeGeometry": [{"nodeId": "2:3898", "box": {"x": 400, "y": -388, "w": 140, "h": 27}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}}, {"nodeId": "2:4546", "box": {"x": 400, "y": -387, "w": 25, "h": 25}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4547", "box": {"x": 404.1675109863281, "y": -383.875, "w": 16.66499900817871, "h": 18.75}, "layout": null}, {"nodeId": "2:3900", "box": {"x": 433, "y": -388, "w": 107, "h": 27}, "layout": null}]}`

Appearance: `{"sourceKind": "observed", "nodes": [{"id": "2:3898"}, {"id": "2:4546"}, {"id": "2:4547"}, {"id": "2:3900", "font": {"family": "Lora", "style": "SemiBold", "size": 21, "weight": 600, "lineHeight": "auto", "letterSpacing": -0.699999988079071, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}]}`

Copy: `field & folk`. Resources: `assets/vector-210.svg`.

Accessibility: unknown in source; proposed semantics and hit targets require approval. Interactive: False.

### EL-balance — Navigation balance spacer

Source nodes: `2:3901`. Role: spacer.

Layout: `{"sourceKind": "observed", "absoluteBox": {"x": 619, "y": -385.5, "w": 22, "h": 22}, "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenRelativeBox": {"sourceKind": "derived", "method": "x minus 275, y plus 450; width/height unchanged", "x": 344, "y": 64.5, "w": 22, "h": 22}, "nodeGeometry": [{"nodeId": "2:3901", "box": {"x": 619, "y": -385.5, "w": 22, "h": 22}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FIXED", "sizingV": "FIXED"}}]}`

Appearance: `{"sourceKind": "observed", "nodes": [{"id": "2:3901"}]}`

Copy: None exported. Resources: None exported.

Accessibility: unknown in source; proposed semantics and hit targets require approval. Interactive: False.

### EL-hero — Seasonal harvest

Source nodes: `2:3902`. Role: image.

Layout: `{"sourceKind": "observed", "absoluteBox": {"x": 299, "y": -337, "w": 342, "h": 142}, "exportedLayout": {"mode": "NONE", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedScreenRelativeBox": {"sourceKind": "derived", "method": "x minus 275, y plus 450; width/height unchanged", "x": 24, "y": 113, "w": 342, "h": 142}, "nodeGeometry": [{"nodeId": "2:3902", "box": {"x": 299, "y": -337, "w": 342, "h": 142}, "layout": {"mode": "NONE", "sizingH": "FILL", "sizingV": "FIXED"}}]}`

Appearance: `{"sourceKind": "observed", "nodes": [{"id": "2:3902", "cornerRadius": 24}]}`

Copy: None exported. Resources: `assets/seasonal-harvest@2x.png`, `assets/seasonal-harvest@3x.png`.

Accessibility: unknown in source; proposed semantics and hit targets require approval. Interactive: False.

### EL-intro — Introduction

Source nodes: `2:3903`, `2:3904`, `2:3905`. Role: copy region.

Layout: `{"sourceKind": "observed", "absoluteBox": {"x": 299, "y": -171, "w": 342, "h": 70}, "exportedLayout": {"mode": "VERTICAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}, "derivedScreenRelativeBox": {"sourceKind": "derived", "method": "x minus 275, y plus 450; width/height unchanged", "x": 24, "y": 279, "w": 342, "h": 70}, "nodeGeometry": [{"nodeId": "2:3903", "box": {"x": 299, "y": -171, "w": 342, "h": 70}, "layout": {"mode": "VERTICAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}, {"nodeId": "2:3904", "box": {"x": 299, "y": -171, "w": 342, "h": 41}, "layout": null}, {"nodeId": "2:3905", "box": {"x": 299, "y": -122, "w": 342, "h": 21}, "layout": null}]}`

Appearance: `{"sourceKind": "observed", "nodes": [{"id": "2:3903"}, {"id": "2:3904", "font": {"family": "Lora", "style": "Regular", "size": 32, "weight": 400, "lineHeight": "auto", "letterSpacing": -1, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"id": "2:3905", "font": {"family": "Inter", "style": "Regular", "size": 14, "weight": 400, "lineHeight": 21, "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}]}`

Copy: `Welcome back.` / `Good things are growing. Let’s get you in.`. Resources: None exported.

Accessibility: unknown in source; proposed semantics and hit targets require approval. Interactive: False.

### EL-methods — Login method selector

Source nodes: `2:3906`. Role: segmented container.

Layout: `{"sourceKind": "observed", "absoluteBox": {"x": 299, "y": -77, "w": 342, "h": 46}, "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 4, "padding": {"t": 4, "r": 4, "b": 4, "l": 4}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedScreenRelativeBox": {"sourceKind": "derived", "method": "x minus 275, y plus 450; width/height unchanged", "x": 24, "y": 373, "w": 342, "h": 46}, "nodeGeometry": [{"nodeId": "2:3906", "box": {"x": 299, "y": -77, "w": 342, "h": 46}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 4, "padding": {"t": 4, "r": 4, "b": 4, "l": 4}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "FIXED"}}]}`

Appearance: `{"sourceKind": "observed", "nodes": [{"id": "2:3906", "fills": [{"hex": "#f1f0e6", "opacity": 1}], "cornerRadius": 12}]}`

Copy: None exported. Resources: None exported.

Accessibility: unknown in source; proposed semantics and hit targets require approval. Interactive: False.

### EL-email-tab — Email tab

Source nodes: `2:3907`, `2:3908`. Role: selected tab.

Layout: `{"sourceKind": "observed", "absoluteBox": {"x": 303, "y": -73, "w": 165, "h": 38}, "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FILL"}, "derivedScreenRelativeBox": {"sourceKind": "derived", "method": "x minus 275, y plus 450; width/height unchanged", "x": 28, "y": 377, "w": 165, "h": 38}, "nodeGeometry": [{"nodeId": "2:3907", "box": {"x": 303, "y": -73, "w": 165, "h": 38}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FILL"}}, {"nodeId": "2:3908", "box": {"x": 368.5, "y": -62, "w": 34, "h": 16}, "layout": null}]}`

Appearance: `{"sourceKind": "observed", "nodes": [{"id": "2:3907", "fills": [{"hex": "#ffffff", "opacity": 1}], "cornerRadius": 9}, {"id": "2:3908", "font": {"family": "Inter", "style": "Semi Bold", "size": 13, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}]}`

Copy: `Email`. Resources: None exported.

Accessibility: unknown in source; proposed semantics and hit targets require approval. Interactive: True.

### EL-phone-tab — Phone tab

Source nodes: `2:3909`, `2:3910`. Role: unselected tab.

Layout: `{"sourceKind": "observed", "absoluteBox": {"x": 472, "y": -73, "w": 165, "h": 38}, "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FILL"}, "derivedScreenRelativeBox": {"sourceKind": "derived", "method": "x minus 275, y plus 450; width/height unchanged", "x": 197, "y": 377, "w": 165, "h": 38}, "nodeGeometry": [{"nodeId": "2:3909", "box": {"x": 472, "y": -73, "w": 165, "h": 38}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FILL"}}, {"nodeId": "2:3910", "box": {"x": 535, "y": -62, "w": 39, "h": 16}, "layout": null}]}`

Appearance: `{"sourceKind": "observed", "nodes": [{"id": "2:3909", "fills": [{"hex": "#f1f0e6", "opacity": 1}], "cornerRadius": 9}, {"id": "2:3910", "font": {"family": "Inter", "style": "Regular", "size": 13, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}]}`

Copy: `Phone`. Resources: None exported.

Accessibility: unknown in source; proposed semantics and hit targets require approval. Interactive: True.

### EL-credentials — Credentials stack

Source nodes: `2:3911`. Role: form region.

Layout: `{"sourceKind": "observed", "absoluteBox": {"x": 299, "y": -7, "w": 342, "h": 201}, "exportedLayout": {"mode": "VERTICAL", "itemSpacing": 18, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}, "derivedScreenRelativeBox": {"sourceKind": "derived", "method": "x minus 275, y plus 450; width/height unchanged", "x": 24, "y": 443, "w": 342, "h": 201}, "nodeGeometry": [{"nodeId": "2:3911", "box": {"x": 299, "y": -7, "w": 342, "h": 201}, "layout": {"mode": "VERTICAL", "itemSpacing": 18, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}]}`

Appearance: `{"sourceKind": "observed", "nodes": [{"id": "2:3911"}]}`

Copy: None exported. Resources: None exported.

Accessibility: unknown in source; proposed semantics and hit targets require approval. Interactive: False.

### EL-email — Email field

Source nodes: `2:3912`, `2:3913`, `2:3914`, `2:4549`, `2:4550`, `2:3916`. Role: text input affordance.

Layout: `{"sourceKind": "observed", "absoluteBox": {"x": 299, "y": -7, "w": 342, "h": 75}, "exportedLayout": {"mode": "VERTICAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}, "derivedScreenRelativeBox": {"sourceKind": "derived", "method": "x minus 275, y plus 450; width/height unchanged", "x": 24, "y": 443, "w": 342, "h": 75}, "nodeGeometry": [{"nodeId": "2:3912", "box": {"x": 299, "y": -7, "w": 342, "h": 75}, "layout": {"mode": "VERTICAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}, {"nodeId": "2:3913", "box": {"x": 299, "y": -7, "w": 81, "h": 15}, "layout": null}, {"nodeId": "2:3914", "box": {"x": 299, "y": 16, "w": 342, "h": 52}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 10, "padding": {"t": 0, "r": 16, "b": 0, "l": 16}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}}, {"nodeId": "2:4549", "box": {"x": 315, "y": 33, "w": 18, "h": 18}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4550", "box": {"x": 316.4993896484375, "y": 36.0005989074707, "w": 15.001199722290039, "h": 11.998800277709961}, "layout": null}, {"nodeId": "2:3916", "box": {"x": 343, "y": 33.5, "w": 282, "h": 17}, "layout": null}]}`

Appearance: `{"sourceKind": "observed", "nodes": [{"id": "2:3912"}, {"id": "2:3913", "font": {"family": "Inter", "style": "Semi Bold", "size": 12, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"id": "2:3914", "fills": [{"hex": "#ffffff", "opacity": 1}], "strokes": [{"hex": "#e1e4d8", "opacity": 1}], "strokeWeight": 1, "cornerRadius": 12}, {"id": "2:4549"}, {"id": "2:4550"}, {"id": "2:3916", "font": {"family": "Inter", "style": "Regular", "size": 14, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}]}`

Copy: `Email address` / `emma.wilson@email.com`. Resources: `assets/vector-228.svg`.

Accessibility: unknown in source; proposed semantics and hit targets require approval. Interactive: True.

### EL-password — Password field

Source nodes: `2:3917`, `2:3918`, `2:3919`, `2:4552`, `2:4553`, `2:3921`. Role: secure input affordance.

Layout: `{"sourceKind": "observed", "absoluteBox": {"x": 299, "y": 86, "w": 342, "h": 75}, "exportedLayout": {"mode": "VERTICAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}, "derivedScreenRelativeBox": {"sourceKind": "derived", "method": "x minus 275, y plus 450; width/height unchanged", "x": 24, "y": 536, "w": 342, "h": 75}, "nodeGeometry": [{"nodeId": "2:3917", "box": {"x": 299, "y": 86, "w": 342, "h": 75}, "layout": {"mode": "VERTICAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}, {"nodeId": "2:3918", "box": {"x": 299, "y": 86, "w": 57, "h": 15}, "layout": null}, {"nodeId": "2:3919", "box": {"x": 299, "y": 109, "w": 342, "h": 52}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 10, "padding": {"t": 0, "r": 16, "b": 0, "l": 16}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}}, {"nodeId": "2:4552", "box": {"x": 315, "y": 126, "w": 18, "h": 18}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4553", "box": {"x": 317.25, "y": 127.49939727783203, "w": 13.5, "h": 15.001199722290039}, "layout": null}, {"nodeId": "2:3921", "box": {"x": 343, "y": 126.5, "w": 254, "h": 17}, "layout": null}]}`

Appearance: `{"sourceKind": "observed", "nodes": [{"id": "2:3917"}, {"id": "2:3918", "font": {"family": "Inter", "style": "Semi Bold", "size": 12, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"id": "2:3919", "fills": [{"hex": "#ffffff", "opacity": 1}], "strokes": [{"hex": "#e1e4d8", "opacity": 1}], "strokeWeight": 1, "cornerRadius": 12}, {"id": "2:4552"}, {"id": "2:4553"}, {"id": "2:3921", "font": {"family": "Inter", "style": "Regular", "size": 14, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}]}`

Copy: `Password` / `••••••••••`. Resources: `assets/vector-190.svg`.

Accessibility: unknown in source; proposed semantics and hit targets require approval. Interactive: True.

### EL-visibility — Password visibility icon

Source nodes: `2:4555`, `2:4556`. Role: button affordance.

Layout: `{"sourceKind": "observed", "absoluteBox": {"x": 607, "y": 126, "w": 18, "h": 18}, "exportedLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenRelativeBox": {"sourceKind": "derived", "method": "x minus 275, y plus 450; width/height unchanged", "x": 332, "y": 576, "w": 18, "h": 18}, "nodeGeometry": [{"nodeId": "2:4555", "box": {"x": 607, "y": 126, "w": 18, "h": 18}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4556", "box": {"x": 608.4993896484375, "y": 127.49939727783203, "w": 15.001199722290039, "h": 15.001199722290039}, "layout": null}]}`

Appearance: `{"sourceKind": "observed", "nodes": [{"id": "2:4555"}, {"id": "2:4556"}]}`

Copy: None exported. Resources: `assets/vector-192.svg`.

Accessibility: unknown in source; proposed semantics and hit targets require approval. Interactive: True.

### EL-forgot — Forgot password

Source nodes: `2:3923`. Role: text link affordance.

Layout: `{"sourceKind": "observed", "absoluteBox": {"x": 299, "y": 179, "w": 342, "h": 15}, "exportedLayout": {}, "derivedScreenRelativeBox": {"sourceKind": "derived", "method": "x minus 275, y plus 450; width/height unchanged", "x": 24, "y": 629, "w": 342, "h": 15}, "nodeGeometry": [{"nodeId": "2:3923", "box": {"x": 299, "y": 179, "w": 342, "h": 15}, "layout": null}]}`

Appearance: `{"sourceKind": "observed", "nodes": [{"id": "2:3923", "font": {"family": "Inter", "style": "Semi Bold", "size": 12, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "RIGHT"}, "color": {"hex": "#315d3d", "opacity": 1}}]}`

Copy: `Forgot password?`. Resources: None exported.

Accessibility: unknown in source; proposed semantics and hit targets require approval. Interactive: True.

### EL-login — Log in

Source nodes: `2:3924`, `2:3925`, `2:4558`, `2:4559`. Role: primary button.

Layout: `{"sourceKind": "observed", "absoluteBox": {"x": 299, "y": 218, "w": 342, "h": 52}, "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 9, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedScreenRelativeBox": {"sourceKind": "derived", "method": "x minus 275, y plus 450; width/height unchanged", "x": 24, "y": 668, "w": 342, "h": 52}, "nodeGeometry": [{"nodeId": "2:3924", "box": {"x": 299, "y": 218, "w": 342, "h": 52}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 9, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}}, {"nodeId": "2:3925", "box": {"x": 436, "y": 235.5, "w": 41, "h": 17}, "layout": null}, {"nodeId": "2:4558", "box": {"x": 486, "y": 235, "w": 18, "h": 18}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4559", "box": {"x": 489.7493896484375, "y": 238.74940490722656, "w": 10.501199722290039, "h": 10.501199722290039}, "layout": null}]}`

Appearance: `{"sourceKind": "observed", "nodes": [{"id": "2:3924", "fills": [{"hex": "#315d3d", "opacity": 1}], "strokes": [{"hex": "#315d3d", "opacity": 1}], "strokeWeight": 0, "cornerRadius": 12}, {"id": "2:3925", "font": {"family": "Inter", "style": "Semi Bold", "size": 14, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#faf8f1", "opacity": 1}}, {"id": "2:4558"}, {"id": "2:4559"}]}`

Copy: `Log in`. Resources: `assets/vector-36.svg`.

Accessibility: unknown in source; proposed semantics and hit targets require approval. Interactive: True.

### EL-account — Account prompt and create account

Source nodes: `2:3927`, `2:3928`. Role: text link affordance.

Layout: `{"sourceKind": "observed", "absoluteBox": {"x": 357.5, "y": 294, "w": 225, "h": 16}, "exportedLayout": {}, "derivedScreenRelativeBox": {"sourceKind": "derived", "method": "x minus 275, y plus 450; width/height unchanged", "x": 82.5, "y": 744, "w": 225, "h": 16}, "nodeGeometry": [{"nodeId": "2:3927", "box": {"x": 299, "y": 294, "w": 342, "h": 49}, "layout": {"mode": "VERTICAL", "itemSpacing": 18, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "HUG"}}, {"nodeId": "2:3928", "box": {"x": 357.5, "y": 294, "w": 225, "h": 16}, "layout": null}]}`

Appearance: `{"sourceKind": "observed", "nodes": [{"id": "2:3927"}, {"id": "2:3928", "font": {"family": "", "style": "", "size": 13, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}}]}`

Copy: `New to the farm? Create an account`. Resources: None exported.

Accessibility: unknown in source; proposed semantics and hit targets require approval. Interactive: True.

### EL-trust — Trust message

Source nodes: `2:3929`, `2:4561`, `2:4562`, `2:3931`. Role: informational footer.

Layout: `{"sourceKind": "observed", "absoluteBox": {"x": 367, "y": 328, "w": 206, "h": 15}, "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 6, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}, "derivedScreenRelativeBox": {"sourceKind": "derived", "method": "x minus 275, y plus 450; width/height unchanged", "x": 92, "y": 778, "w": 206, "h": 15}, "nodeGeometry": [{"nodeId": "2:3929", "box": {"x": 367, "y": 328, "w": 206, "h": 15}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 6, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}}, {"nodeId": "2:4561", "box": {"x": 367, "y": 328, "w": 15, "h": 15}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4562", "box": {"x": 369.50048828125, "y": 329.24951171875, "w": 9.99899959564209, "h": 12.5024995803833}, "layout": null}, {"nodeId": "2:3931", "box": {"x": 388, "y": 329, "w": 185, "h": 13}, "layout": null}]}`

Appearance: `{"sourceKind": "observed", "nodes": [{"id": "2:3929"}, {"id": "2:4561"}, {"id": "2:4562"}, {"id": "2:3931", "font": {"family": "Inter", "style": "Regular", "size": 11, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}]}`

Copy: `Your information stays safe with us.`. Resources: `assets/vector-236.svg`.

Accessibility: unknown in source; proposed semantics and hit targets require approval. Interactive: False.

### EL-home — Home indicator

Source nodes: `2:3932`, `2:3933`. Role: system chrome.

Layout: `{"sourceKind": "observed", "absoluteBox": {"x": 275, "y": 420, "w": 390, "h": 30}, "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 8, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "MAX", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedScreenRelativeBox": {"sourceKind": "derived", "method": "x minus 275, y plus 450; width/height unchanged", "x": 0, "y": 870, "w": 390, "h": 30}, "nodeGeometry": [{"nodeId": "2:3932", "box": {"x": 275, "y": 420, "w": 390, "h": 30}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 8, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "MAX", "sizingH": "FILL", "sizingV": "FIXED"}}, {"nodeId": "2:3933", "box": {"x": 407, "y": 438, "w": 126, "h": 4}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}]}`

Appearance: `{"sourceKind": "observed", "nodes": [{"id": "2:3932"}, {"id": "2:3933", "fills": [{"hex": "#263c2d", "opacity": 1}], "cornerRadius": 100}]}`

Copy: None exported. Resources: None exported.

Accessibility: unknown in source; proposed semantics and hit targets require approval. Interactive: False.

## Flows — unresolved

- EL-back: Tap back arrow → **unknown**. sourceKind `unknown`; evidence evaluations/tasks/email-login/design.json#2:4543, evaluations/tasks/email-login/design.png.
- EL-email-tab: Tap Email tab → **unknown**. sourceKind `unknown`; evidence evaluations/tasks/email-login/design.json#2:3907, evaluations/tasks/email-login/design.png.
- EL-phone-tab: Tap Phone tab → **unknown**. sourceKind `unknown`; evidence evaluations/tasks/email-login/design.json#2:3909, evaluations/tasks/email-login/design.png.
- EL-email: Focus/edit Email address → **unknown**. sourceKind `unknown`; evidence evaluations/tasks/email-login/design.json#2:3912, evaluations/tasks/email-login/design.png.
- EL-password: Focus/edit Password → **unknown**. sourceKind `unknown`; evidence evaluations/tasks/email-login/design.json#2:3917, evaluations/tasks/email-login/design.png.
- EL-visibility: Tap eye-off icon → **unknown**. sourceKind `unknown`; evidence evaluations/tasks/email-login/design.json#2:4555, evaluations/tasks/email-login/design.png.
- EL-forgot: Tap Forgot password? → **unknown**. sourceKind `unknown`; evidence evaluations/tasks/email-login/design.json#2:3923, evaluations/tasks/email-login/design.png.
- EL-login: Tap Log in → **unknown**. sourceKind `unknown`; evidence evaluations/tasks/email-login/design.json#2:3924, evaluations/tasks/email-login/design.png.
- EL-account: Tap Create an account; tappable substring extent unknown → **unknown**. sourceKind `unknown`; evidence evaluations/tasks/email-login/design.json#2:3928, evaluations/tasks/email-login/design.png.

## Acceptance criteria

Draft criteria describe source fidelity; they are not approval of behavior.

- AC-EL-001: Given the supplied design state, when Screen canvas is rendered, then preserve its exact exported copy, geometry, appearance and resource references above. Component `EL-screen`; source nodes 2:3888.

- AC-EL-002: Given the supplied design state, when Status bar is rendered, then preserve its exact exported copy, geometry, appearance and resource references above. Component `EL-status`; source nodes 2:3889, 2:3890, 2:3891, 2:4534, 2:4535, 2:4537, 2:4538, 2:4540, 2:4541.

- AC-EL-003: Given the supplied design state, when Content stack is rendered, then preserve its exact exported copy, geometry, appearance and resource references above. Component `EL-content`; source nodes 2:3895.

- AC-EL-004: Given the supplied design state, when Navigation row is rendered, then preserve its exact exported copy, geometry, appearance and resource references above. Component `EL-nav`; source nodes 2:3896.

- AC-EL-005: Given the supplied design state, when Back arrow is rendered, then preserve its exact exported copy, geometry, appearance and resource references above. Component `EL-back`; source nodes 2:4543, 2:4544.

- AC-EL-006: Given the supplied design state, when Brand is rendered, then preserve its exact exported copy, geometry, appearance and resource references above. Component `EL-brand`; source nodes 2:3898, 2:4546, 2:4547, 2:3900.

- AC-EL-007: Given the supplied design state, when Navigation balance spacer is rendered, then preserve its exact exported copy, geometry, appearance and resource references above. Component `EL-balance`; source nodes 2:3901.

- AC-EL-008: Given the supplied design state, when Seasonal harvest is rendered, then preserve its exact exported copy, geometry, appearance and resource references above. Component `EL-hero`; source nodes 2:3902.

- AC-EL-009: Given the supplied design state, when Introduction is rendered, then preserve its exact exported copy, geometry, appearance and resource references above. Component `EL-intro`; source nodes 2:3903, 2:3904, 2:3905.

- AC-EL-010: Given the supplied design state, when Login method selector is rendered, then preserve its exact exported copy, geometry, appearance and resource references above. Component `EL-methods`; source nodes 2:3906.

- AC-EL-011: Given the supplied design state, when Email tab is rendered, then preserve its exact exported copy, geometry, appearance and resource references above. Component `EL-email-tab`; source nodes 2:3907, 2:3908.

- AC-EL-012: Given the supplied design state, when Phone tab is rendered, then preserve its exact exported copy, geometry, appearance and resource references above. Component `EL-phone-tab`; source nodes 2:3909, 2:3910.

- AC-EL-013: Given the supplied design state, when Credentials stack is rendered, then preserve its exact exported copy, geometry, appearance and resource references above. Component `EL-credentials`; source nodes 2:3911.

- AC-EL-014: Given the supplied design state, when Email field is rendered, then preserve its exact exported copy, geometry, appearance and resource references above. Component `EL-email`; source nodes 2:3912, 2:3913, 2:3914, 2:4549, 2:4550, 2:3916.

- AC-EL-015: Given the supplied design state, when Password field is rendered, then preserve its exact exported copy, geometry, appearance and resource references above. Component `EL-password`; source nodes 2:3917, 2:3918, 2:3919, 2:4552, 2:4553, 2:3921.

- AC-EL-016: Given the supplied design state, when Password visibility icon is rendered, then preserve its exact exported copy, geometry, appearance and resource references above. Component `EL-visibility`; source nodes 2:4555, 2:4556.

- AC-EL-017: Given the supplied design state, when Forgot password is rendered, then preserve its exact exported copy, geometry, appearance and resource references above. Component `EL-forgot`; source nodes 2:3923.

- AC-EL-018: Given the supplied design state, when Log in is rendered, then preserve its exact exported copy, geometry, appearance and resource references above. Component `EL-login`; source nodes 2:3924, 2:3925, 2:4558, 2:4559.

- AC-EL-019: Given the supplied design state, when Account prompt and create account is rendered, then preserve its exact exported copy, geometry, appearance and resource references above. Component `EL-account`; source nodes 2:3927, 2:3928.

- AC-EL-020: Given the supplied design state, when Trust message is rendered, then preserve its exact exported copy, geometry, appearance and resource references above. Component `EL-trust`; source nodes 2:3929, 2:4561, 2:4562, 2:3931.

- AC-EL-021: Given the supplied design state, when Home indicator is rendered, then preserve its exact exported copy, geometry, appearance and resource references above. Component `EL-home`; source nodes 2:3932, 2:3933.

- AC-EL-022 (blocked): Given approved routes/API/state decisions, when any interactive element is used, then satisfy that explicit decision and its error/back rules. Until decisions exist no behavioral acceptance can pass.

## Dependencies, impacts and exclusions

Dependencies: supplied source assets/fonts; approved routing, API/security, accessible semantics, supported devices and states. API impact unknown: authentication service contract absent. Data impact unknown: no storage/session ownership supplied. Security impact unresolved: password display, credential handling, session retention and logging need contracts. Environment impact unknown: endpoints, staging/test credentials and platform runner absent. No analytics requested or approved. Exclude invented Home routing, registration/reset screens, backend implementation and production release claims.

Definition of done: resolve blockers and approve source-based specification; implement scoped components with traceability; execute approved unit/UI cases with receipts; capture actual app at matching dimensions/state; compare geometry/assets/typography and approved thresholds. This draft has not met that definition.

## Questions

- What are the back, Phone, reset-password, account-creation and login-success destinations and back-stack rules?
- Does tapping the already selected Email tab retain state, reset it, or do something else?
- Is emma.wilson@email.com illustrative content, a placeholder, or an approved prefilled value? Initial blank/populated contract is unknown.
- What are the email normalization/validation and password rules, validation timing, messages and disabled-button rules?
- Is the eye-off icon interactive, and what reveal, remask and lifecycle rules apply?
- What authentication API, request/response, error codes, session storage and security rules are approved?
- What loading, failure, offline, retry and repeated-tap behavior is required?
- What keyboard, focus, autofill, scroll and keyboard-obscured layout should apply?
- Which device sizes, Dynamic Type sizes, accessibility semantics, languages and themes are supported?
- Can the referenced source assets/fonts be supplied, including image crop/fit and mixed styling ranges for the account prompt?
- How should system-owned status bar and home-indicator safe areas map from this 390×900 reference?

## Unit and UI test specifications

All cases below are planned, not executed. Observed denotes reference presentation assertions, not observed runtime behavior. Proposed outcomes are conditional on approval.

### UT-EL-001 — Reference presentation model

Behavior source: observed. Categories: initial-state. Components: EL-email-tab, EL-phone-tab, EL-email, EL-password.

Preconditions: Test specification only; implementation/approved behavior not supplied.

Steps:
1. Construct model for the supplied design state.
2. Read selected method and displayed field presentation.

Expected results:
- Email selected and Phone unselected in reference state.
- Displayed email is emma.wilson@email.com and password presentation is ••••••••••; this does not approve these as runtime defaults.

### UT-EL-002 — Validation contract pending

Behavior source: proposed. Categories: validation. Components: EL-email, EL-password, EL-login.

Preconditions: Test specification only; implementation/approved behavior not supplied.

Steps:
1. After rules are approved, supply empty fields, malformed email and invalid password boundaries.
2. Attempt submission and inspect state/effects.

Expected results:
- Assert only approved validation rules/messages and submission policy.
- Until rules exist, this test is blocked; do not assume a regex, password length or button-disabled policy.

### UT-EL-003 — Action mapping pending

Behavior source: proposed. Categories: navigation. Components: EL-back, EL-email-tab, EL-phone-tab, EL-email, EL-password, EL-visibility, EL-forgot, EL-login, EL-account.

Preconditions: Test specification only; implementation/approved behavior not supplied.

Steps:
1. After route/action decisions, inject router and input callbacks.
2. Invoke each action once.
3. Exercise approved return/cancellation actions.

Expected results:
- Assert approved destinations and guard/back behavior for each action.
- No destination asserted now; visible labels are not routing proof.

### UT-EL-004 — Repeat-tap policy pending

Behavior source: proposed. Categories: rapid-tap. Components: EL-login, EL-back, EL-phone-tab, EL-forgot, EL-account.

Preconditions: Test specification only; implementation/approved behavior not supplied.

Steps:
1. Approve duplicate-action policy and configure mocked slow operation.
2. Invoke each affected action rapidly three times.

Expected results:
- Assert approved request/event counts and state transitions.
- Do not claim single request or duplicate-navigation prevention as approved.

### UT-EL-005 — Authentication loading/error/offline contract pending

Behavior source: proposed. Categories: errors. Components: EL-email, EL-password, EL-login.

Preconditions: Test specification only; implementation/approved behavior not supplied.

Steps:
1. Approve API and state/error mapping.
2. Inject delayed success, invalid-credentials response, network failure and offline condition.
3. Exercise approved retry.

Expected results:
- Assert approved loading state and success destination.
- Assert approved errors, retry behavior and field retention; no messages or API invented.

### UT-EL-006 — Password lifecycle pending

Behavior source: proposed. Categories: lifecycle. Components: EL-password, EL-visibility.

Preconditions: Test specification only; implementation/approved behavior not supplied.

Steps:
1. Approve reveal and privacy lifecycle requirements.
2. Toggle visibility, background/foreground, recreate screen and switch methods.

Expected results:
- Assert approved masking and retention policy at each transition.
- Never use design bullets as a known real password or credential.

### UI-EL-001 — Reference presence and fidelity: Screen canvas

Behavior source: observed. Categories: presence, visual. Components: EL-screen.

Preconditions: Matching app capture required; supplied image is design reference, not app output.

Steps:
1. Open the matching 390×900 reference state in an implemented app.
2. Inspect this component against its source node(s) and screenshot.
3. Compare geometry, copy, typography/colors and referenced resources.

Expected results:
- Component present with exported geometry and appearance; derived coordinates are explicitly calculated.
- Exact observed copy: none.
- Resource references: none exported. Asset files/crop not validated from screenshot alone.

### UI-EL-002 — Reference presence and fidelity: Status bar

Behavior source: observed. Categories: presence, visual. Components: EL-status.

Preconditions: Matching app capture required; supplied image is design reference, not app output.

Steps:
1. Open the matching 390×900 reference state in an implemented app.
2. Inspect this component against its source node(s) and screenshot.
3. Compare geometry, copy, typography/colors and referenced resources.

Expected results:
- Component present with exported geometry and appearance; derived coordinates are explicitly calculated.
- Exact observed copy: 9:41.
- Resource references: assets/vector.svg, assets/vector-2.svg, assets/vector-4.svg. Asset files/crop not validated from screenshot alone.

### UI-EL-003 — Reference presence and fidelity: Content stack

Behavior source: observed. Categories: presence, visual. Components: EL-content.

Preconditions: Matching app capture required; supplied image is design reference, not app output.

Steps:
1. Open the matching 390×900 reference state in an implemented app.
2. Inspect this component against its source node(s) and screenshot.
3. Compare geometry, copy, typography/colors and referenced resources.

Expected results:
- Component present with exported geometry and appearance; derived coordinates are explicitly calculated.
- Exact observed copy: none.
- Resource references: none exported. Asset files/crop not validated from screenshot alone.

### UI-EL-004 — Reference presence and fidelity: Navigation row

Behavior source: observed. Categories: presence, visual. Components: EL-nav.

Preconditions: Matching app capture required; supplied image is design reference, not app output.

Steps:
1. Open the matching 390×900 reference state in an implemented app.
2. Inspect this component against its source node(s) and screenshot.
3. Compare geometry, copy, typography/colors and referenced resources.

Expected results:
- Component present with exported geometry and appearance; derived coordinates are explicitly calculated.
- Exact observed copy: none.
- Resource references: none exported. Asset files/crop not validated from screenshot alone.

### UI-EL-005 — Reference presence and fidelity: Back arrow

Behavior source: observed. Categories: presence, visual. Components: EL-back.

Preconditions: Matching app capture required; supplied image is design reference, not app output.

Steps:
1. Open the matching 390×900 reference state in an implemented app.
2. Inspect this component against its source node(s) and screenshot.
3. Compare geometry, copy, typography/colors and referenced resources.

Expected results:
- Component present with exported geometry and appearance; derived coordinates are explicitly calculated.
- Exact observed copy: none.
- Resource references: assets/vector-208.svg. Asset files/crop not validated from screenshot alone.

### UI-EL-006 — Reference presence and fidelity: Brand

Behavior source: observed. Categories: presence, visual. Components: EL-brand.

Preconditions: Matching app capture required; supplied image is design reference, not app output.

Steps:
1. Open the matching 390×900 reference state in an implemented app.
2. Inspect this component against its source node(s) and screenshot.
3. Compare geometry, copy, typography/colors and referenced resources.

Expected results:
- Component present with exported geometry and appearance; derived coordinates are explicitly calculated.
- Exact observed copy: field & folk.
- Resource references: assets/vector-210.svg. Asset files/crop not validated from screenshot alone.

### UI-EL-007 — Reference presence and fidelity: Navigation balance spacer

Behavior source: observed. Categories: presence, visual. Components: EL-balance.

Preconditions: Matching app capture required; supplied image is design reference, not app output.

Steps:
1. Open the matching 390×900 reference state in an implemented app.
2. Inspect this component against its source node(s) and screenshot.
3. Compare geometry, copy, typography/colors and referenced resources.

Expected results:
- Component present with exported geometry and appearance; derived coordinates are explicitly calculated.
- Exact observed copy: none.
- Resource references: none exported. Asset files/crop not validated from screenshot alone.

### UI-EL-008 — Reference presence and fidelity: Seasonal harvest

Behavior source: observed. Categories: presence, visual. Components: EL-hero.

Preconditions: Matching app capture required; supplied image is design reference, not app output.

Steps:
1. Open the matching 390×900 reference state in an implemented app.
2. Inspect this component against its source node(s) and screenshot.
3. Compare geometry, copy, typography/colors and referenced resources.

Expected results:
- Component present with exported geometry and appearance; derived coordinates are explicitly calculated.
- Exact observed copy: none.
- Resource references: assets/seasonal-harvest@2x.png, assets/seasonal-harvest@3x.png. Asset files/crop not validated from screenshot alone.

### UI-EL-009 — Reference presence and fidelity: Introduction

Behavior source: observed. Categories: presence, visual. Components: EL-intro.

Preconditions: Matching app capture required; supplied image is design reference, not app output.

Steps:
1. Open the matching 390×900 reference state in an implemented app.
2. Inspect this component against its source node(s) and screenshot.
3. Compare geometry, copy, typography/colors and referenced resources.

Expected results:
- Component present with exported geometry and appearance; derived coordinates are explicitly calculated.
- Exact observed copy: Welcome back. / Good things are growing. Let’s get you in..
- Resource references: none exported. Asset files/crop not validated from screenshot alone.

### UI-EL-010 — Reference presence and fidelity: Login method selector

Behavior source: observed. Categories: presence, visual. Components: EL-methods.

Preconditions: Matching app capture required; supplied image is design reference, not app output.

Steps:
1. Open the matching 390×900 reference state in an implemented app.
2. Inspect this component against its source node(s) and screenshot.
3. Compare geometry, copy, typography/colors and referenced resources.

Expected results:
- Component present with exported geometry and appearance; derived coordinates are explicitly calculated.
- Exact observed copy: none.
- Resource references: none exported. Asset files/crop not validated from screenshot alone.

### UI-EL-011 — Reference presence and fidelity: Email tab

Behavior source: observed. Categories: presence, visual. Components: EL-email-tab.

Preconditions: Matching app capture required; supplied image is design reference, not app output.

Steps:
1. Open the matching 390×900 reference state in an implemented app.
2. Inspect this component against its source node(s) and screenshot.
3. Compare geometry, copy, typography/colors and referenced resources.

Expected results:
- Component present with exported geometry and appearance; derived coordinates are explicitly calculated.
- Exact observed copy: Email.
- Resource references: none exported. Asset files/crop not validated from screenshot alone.

### UI-EL-012 — Reference presence and fidelity: Phone tab

Behavior source: observed. Categories: presence, visual. Components: EL-phone-tab.

Preconditions: Matching app capture required; supplied image is design reference, not app output.

Steps:
1. Open the matching 390×900 reference state in an implemented app.
2. Inspect this component against its source node(s) and screenshot.
3. Compare geometry, copy, typography/colors and referenced resources.

Expected results:
- Component present with exported geometry and appearance; derived coordinates are explicitly calculated.
- Exact observed copy: Phone.
- Resource references: none exported. Asset files/crop not validated from screenshot alone.

### UI-EL-013 — Reference presence and fidelity: Credentials stack

Behavior source: observed. Categories: presence, visual. Components: EL-credentials.

Preconditions: Matching app capture required; supplied image is design reference, not app output.

Steps:
1. Open the matching 390×900 reference state in an implemented app.
2. Inspect this component against its source node(s) and screenshot.
3. Compare geometry, copy, typography/colors and referenced resources.

Expected results:
- Component present with exported geometry and appearance; derived coordinates are explicitly calculated.
- Exact observed copy: none.
- Resource references: none exported. Asset files/crop not validated from screenshot alone.

### UI-EL-014 — Reference presence and fidelity: Email field

Behavior source: observed. Categories: presence, visual. Components: EL-email.

Preconditions: Matching app capture required; supplied image is design reference, not app output.

Steps:
1. Open the matching 390×900 reference state in an implemented app.
2. Inspect this component against its source node(s) and screenshot.
3. Compare geometry, copy, typography/colors and referenced resources.

Expected results:
- Component present with exported geometry and appearance; derived coordinates are explicitly calculated.
- Exact observed copy: Email address / emma.wilson@email.com.
- Resource references: assets/vector-228.svg. Asset files/crop not validated from screenshot alone.

### UI-EL-015 — Reference presence and fidelity: Password field

Behavior source: observed. Categories: presence, visual. Components: EL-password.

Preconditions: Matching app capture required; supplied image is design reference, not app output.

Steps:
1. Open the matching 390×900 reference state in an implemented app.
2. Inspect this component against its source node(s) and screenshot.
3. Compare geometry, copy, typography/colors and referenced resources.

Expected results:
- Component present with exported geometry and appearance; derived coordinates are explicitly calculated.
- Exact observed copy: Password / ••••••••••.
- Resource references: assets/vector-190.svg. Asset files/crop not validated from screenshot alone.

### UI-EL-016 — Reference presence and fidelity: Password visibility icon

Behavior source: observed. Categories: presence, visual. Components: EL-visibility.

Preconditions: Matching app capture required; supplied image is design reference, not app output.

Steps:
1. Open the matching 390×900 reference state in an implemented app.
2. Inspect this component against its source node(s) and screenshot.
3. Compare geometry, copy, typography/colors and referenced resources.

Expected results:
- Component present with exported geometry and appearance; derived coordinates are explicitly calculated.
- Exact observed copy: none.
- Resource references: assets/vector-192.svg. Asset files/crop not validated from screenshot alone.

### UI-EL-017 — Reference presence and fidelity: Forgot password

Behavior source: observed. Categories: presence, visual. Components: EL-forgot.

Preconditions: Matching app capture required; supplied image is design reference, not app output.

Steps:
1. Open the matching 390×900 reference state in an implemented app.
2. Inspect this component against its source node(s) and screenshot.
3. Compare geometry, copy, typography/colors and referenced resources.

Expected results:
- Component present with exported geometry and appearance; derived coordinates are explicitly calculated.
- Exact observed copy: Forgot password?.
- Resource references: none exported. Asset files/crop not validated from screenshot alone.

### UI-EL-018 — Reference presence and fidelity: Log in

Behavior source: observed. Categories: presence, visual. Components: EL-login.

Preconditions: Matching app capture required; supplied image is design reference, not app output.

Steps:
1. Open the matching 390×900 reference state in an implemented app.
2. Inspect this component against its source node(s) and screenshot.
3. Compare geometry, copy, typography/colors and referenced resources.

Expected results:
- Component present with exported geometry and appearance; derived coordinates are explicitly calculated.
- Exact observed copy: Log in.
- Resource references: assets/vector-36.svg. Asset files/crop not validated from screenshot alone.

### UI-EL-019 — Reference presence and fidelity: Account prompt and create account

Behavior source: observed. Categories: presence, visual. Components: EL-account.

Preconditions: Matching app capture required; supplied image is design reference, not app output.

Steps:
1. Open the matching 390×900 reference state in an implemented app.
2. Inspect this component against its source node(s) and screenshot.
3. Compare geometry, copy, typography/colors and referenced resources.

Expected results:
- Component present with exported geometry and appearance; derived coordinates are explicitly calculated.
- Exact observed copy: New to the farm? Create an account.
- Resource references: none exported. Asset files/crop not validated from screenshot alone.

### UI-EL-020 — Reference presence and fidelity: Trust message

Behavior source: observed. Categories: presence, visual. Components: EL-trust.

Preconditions: Matching app capture required; supplied image is design reference, not app output.

Steps:
1. Open the matching 390×900 reference state in an implemented app.
2. Inspect this component against its source node(s) and screenshot.
3. Compare geometry, copy, typography/colors and referenced resources.

Expected results:
- Component present with exported geometry and appearance; derived coordinates are explicitly calculated.
- Exact observed copy: Your information stays safe with us..
- Resource references: assets/vector-236.svg. Asset files/crop not validated from screenshot alone.

### UI-EL-021 — Reference presence and fidelity: Home indicator

Behavior source: observed. Categories: presence, visual. Components: EL-home.

Preconditions: Matching app capture required; supplied image is design reference, not app output.

Steps:
1. Open the matching 390×900 reference state in an implemented app.
2. Inspect this component against its source node(s) and screenshot.
3. Compare geometry, copy, typography/colors and referenced resources.

Expected results:
- Component present with exported geometry and appearance; derived coordinates are explicitly calculated.
- Exact observed copy: none.
- Resource references: none exported. Asset files/crop not validated from screenshot alone.

### UI-EL-022 — Interactive actions and return paths pending

Behavior source: proposed. Categories: navigation. Components: EL-back, EL-email-tab, EL-phone-tab, EL-email, EL-password, EL-visibility, EL-forgot, EL-login, EL-account.

Preconditions: Test specification only; implementation/approved behavior not supplied.

Steps:
1. Approve action contracts.
2. Tap each visible affordance separately from a reset state.
3. Exercise approved destination return paths.

Expected results:
- Each action follows only its approved contract.
- All current destinations unresolved; this case cannot pass from the screenshot.

### UI-EL-023 — Responsive/keyboard proposed coverage

Behavior source: proposed. Categories: responsive. Components: EL-content, EL-email, EL-password, EL-login, EL-home, EL-status.

Preconditions: Test specification only; implementation/approved behavior not supplied.

Steps:
1. Agree supported small and large devices and text sizes.
2. Render each approved configuration.
3. Focus each input with keyboard visible and scroll if approved.

Expected results:
- Assert no overlap/clipping and usable focused field/submit action under approved layout rules.
- Preserve safe-area intent; this single reference does not prove adaptive rules.

### UI-EL-024 — VoiceOver and hit targets proposed coverage

Behavior source: proposed. Categories: accessibility. Components: EL-back, EL-email-tab, EL-phone-tab, EL-email, EL-password, EL-visibility, EL-forgot, EL-login, EL-account, EL-brand, EL-intro, EL-hero, EL-trust.

Preconditions: Test specification only; implementation/approved behavior not supplied.

Steps:
1. Approve accessible labels/roles, decoration policy and minimum targets.
2. Traverse with VoiceOver and inspect focus order.
3. Inspect selected tab announcement, input labels and eye control state.
4. Measure effective hit bounds.

Expected results:
- Assert agreed roles/names, logical order and selected/secure-state announcements.
- Assert agreed target sizes; exported 18px eye and 22px back glyphs do not prove effective hit target.

### UI-EL-025 — Loading/failure/repeated submission pending

Behavior source: proposed. Categories: errors, rapid-tap. Components: EL-login, EL-email, EL-password.

Preconditions: Test specification only; implementation/approved behavior not supplied.

Steps:
1. Approve API response/state and repeat-tap contracts.
2. Submit with delayed mock response and tap repeatedly.
3. Return network, invalid-credential and offline failures, then retry.

Expected results:
- Assert approved feedback, action availability, request counts and field retention.
- No spinner, error text or retry behavior is approved by evidence.

### UI-EL-026 — Localization/theme pending

Behavior source: proposed. Categories: localization, theme. Components: EL-screen, EL-intro, EL-account, EL-trust, EL-methods.

Preconditions: Test specification only; implementation/approved behavior not supplied.

Steps:
1. Agree languages/themes and derived references.
2. Render longest approved translations and each approved theme.

Expected results:
- Assert agreed readable wrapping and theme appearance.
- Only supplied English cream/green reference is observed; extra modes are not approved.

## Evidence and limits

- Screenshot agrees with major regions and populated reference state.
- Account prompt visually separates muted New to the farm? from green emphasized Create an account; export has empty font family/style and no color/ranges, so exact mixed tokens unknown.
- Hero shows produce basket on a market table, not full-screen background; no overlay exported/observed.
- No keyboard, loading, error, alternate phone state or unmasked password shown.
- Offline exported tree and actual supplied screenshot inspected; no live Figma/prototype access exercised.
- No run directory or scoped workflow manifest supplied; no workflow state mutated or phase success claimed.
- Referenced assets not supplied in task folder; resource existence/crop/font licensing unverified.
- No app implementation, simulator/device capture, pixel comparison, accessibility runtime inspection or tests executed.
- No remote Jira writes or application/plugin edits. Draft remains unresolved and cannot satisfy strict approval/Jira gate.
