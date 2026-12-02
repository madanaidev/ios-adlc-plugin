# Draft Jira story — Heirloom tomato details

**Status:** Offline draft; visual scope observed, runtime behavior unresolved. No Jira issue created.

As a customer, I want to inspect heirloom tomatoes, pack choices, nutrition and delivery information so I can make an informed purchase selection. Purchase outcomes require product/API decisions.

## Evidence and scope

Source node `2:4311` on Page 1. Export origin (745,650), frame 390 × 1181. Supplied screenshot visually inspected. Local coordinates below are derived by subtracting the export origin. Implement observed initial presentation; use injected state/services and resource-backed typography/copy. No backend, checkout route, analytics, extra themes/locales or persistence contract is inferred.

Root is a cream #faf8f1 vertical HUG frame. Status 50 high, navigation 58, content 941, purchase footer 102, bottom treatment 30. Content has 24 horizontal padding, 12 top/24 bottom, 22 section gaps. Footer is white with #e1e4d8 border, 18 top/24 horizontal/8 bottom padding. Sticky/scroll semantics and actual device safe areas remain unknown.

## Components and acceptance criteria

### AC-PD-001 / PD-screen — Heirloom tomato details

Given the reference fixture, when details render, then screen matches nodes 2:4311.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 745, "y": 650, "w": 390, "h": 1181}, "exportedLayout": {"mode": "VERTICAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FIXED", "sizingV": "HUG"}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 0, "y": 0, "w": 390, "h": 1181}, "nodes": [{"nodeId": "2:4311", "box": {"x": 745, "y": 650, "w": 390, "h": 1181}, "layout": {"mode": "VERTICAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FIXED", "sizingV": "HUG"}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4311", "fills": [{"hex": "#faf8f1", "opacity": 1}]}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[]`

**Resources:** `[]`

**Accessibility (proposed):** Expose meaningful text in reading order; hide duplicate decorative icon children and system chrome.

### AC-PD-002 / PD-status — Status bar

Given the reference fixture, when details render, then system status matches nodes 2:4312, 2:4313, 2:4314, 2:4777, 2:4778, 2:4780, 2:4781, 2:4783, 2:4784.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 745, "y": 650, "w": 390, "h": 50}, "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 24, "b": 0, "l": 24}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 0, "y": 0, "w": 390, "h": 50}, "nodes": [{"nodeId": "2:4312", "box": {"x": 745, "y": 650, "w": 390, "h": 50}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 24, "b": 0, "l": 24}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}}, {"nodeId": "2:4313", "box": {"x": 769, "y": 666.5, "w": 30, "h": 17}, "layout": {}}, {"nodeId": "2:4314", "box": {"x": 1042, "y": 666.5, "w": 69, "h": 17}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 5, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}}, {"nodeId": "2:4777", "box": {"x": 1042, "y": 666.5, "w": 17, "h": 17}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4778", "box": {"x": 1042, "y": 670.2280883789062, "w": 16.31999969482422, "h": 10.393799781799316}, "layout": {}}, {"nodeId": "2:4780", "box": {"x": 1064, "y": 666.5, "w": 17, "h": 17}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4781", "box": {"x": 1064.8499755859375, "y": 669.3355712890625, "w": 14.570448875427246, "h": 10.479022979736328}, "layout": {}}, {"nodeId": "2:4783", "box": {"x": 1086, "y": 666.5, "w": 25, "h": 17}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4784", "box": {"x": 1086, "y": 669.9000244140625, "w": 24.400089263916016, "h": 11.050000190734863}, "layout": {}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4312"}, {"nodeId": "2:4313", "font": {"family": "Inter", "style": "Semi Bold", "size": 14, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"nodeId": "2:4314"}, {"nodeId": "2:4777"}, {"nodeId": "2:4778"}, {"nodeId": "2:4780"}, {"nodeId": "2:4781"}, {"nodeId": "2:4783"}, {"nodeId": "2:4784"}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[{"nodeId": "2:4313", "text": "9:41"}]`

**Resources:** `[{"nodeId": "2:4778", "asset": "assets/vector.svg", "variants": {}, "availability": "reference only; individual asset files not supplied in task directory"}, {"nodeId": "2:4781", "asset": "assets/vector-2.svg", "variants": {}, "availability": "reference only; individual asset files not supplied in task directory"}, {"nodeId": "2:4784", "asset": "assets/vector-4.svg", "variants": {}, "availability": "reference only; individual asset files not supplied in task directory"}]`

**Accessibility (proposed):** Expose meaningful text in reading order; hide duplicate decorative icon children and system chrome.

### AC-PD-003 / PD-navigation — Navigation bar

Given the reference fixture, when details render, then navigation container matches nodes 2:4318.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 745, "y": 700, "w": 390, "h": 58}, "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 24, "b": 0, "l": 24}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 0, "y": 50, "w": 390, "h": 58}, "nodes": [{"nodeId": "2:4318", "box": {"x": 745, "y": 700, "w": 390, "h": 58}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 24, "b": 0, "l": 24}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4318"}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[]`

**Resources:** `[]`

**Accessibility (proposed):** Expose meaningful text in reading order; hide duplicate decorative icon children and system chrome.

### AC-PD-004 / PD-back — Back action

Given the reference fixture, when details render, then button affordance matches nodes 2:4319, 2:4786, 2:4787.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 769, "y": 710, "w": 38, "h": 38}, "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 60, "w": 38, "h": 38}, "nodes": [{"nodeId": "2:4319", "box": {"x": 769, "y": 710, "w": 38, "h": 38}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4786", "box": {"x": 778, "y": 719, "w": 20, "h": 20}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4787", "box": {"x": 782.166015625, "y": 723.166015625, "w": 11.668000221252441, "h": 11.668000221252441}, "layout": {}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4319", "fills": [{"hex": "#ffffff", "opacity": 1}], "strokes": [{"hex": "#e1e4d8", "opacity": 1}], "strokeWeight": 1, "cornerRadius": 100}, {"nodeId": "2:4786"}, {"nodeId": "2:4787"}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[]`

**Resources:** `[{"nodeId": "2:4787", "asset": "assets/vector-54.svg", "variants": {}, "availability": "reference only; individual asset files not supplied in task directory"}]`

**Accessibility (proposed):** Expose a button with meaningful label and at least 44 pt hit region without changing visible icon geometry.

### AC-PD-005 / PD-nav-title — Page title

Given the reference fixture, when details render, then heading matches nodes 2:4321.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 876.5, "y": 720, "w": 143, "h": 18}, "exportedLayout": {}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 131.5, "y": 70, "w": 143, "h": 18}, "nodes": [{"nodeId": "2:4321", "box": {"x": 876.5, "y": 720, "w": 143, "h": 18}, "layout": {}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4321", "font": {"family": "Inter", "style": "Semi Bold", "size": 15, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[{"nodeId": "2:4321", "text": "Fresh from the farm"}]`

**Resources:** `[]`

**Accessibility (proposed):** Expose meaningful text in reading order; hide duplicate decorative icon children and system chrome.

### AC-PD-006 / PD-favorite — heart

Given the reference fixture, when details render, then heart action affordance matches nodes 2:4789, 2:4790.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 1089, "y": 718, "w": 22, "h": 22}, "exportedLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 344, "y": 68, "w": 22, "h": 22}, "nodes": [{"nodeId": "2:4789", "box": {"x": 1089, "y": 718, "w": 22, "h": 22}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4790", "box": {"x": 1090.8326416015625, "y": 721.6519775390625, "w": 18.334800720214844, "h": 15.598000526428223}, "layout": {}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4789"}, {"nodeId": "2:4790"}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[]`

**Resources:** `[{"nodeId": "2:4790", "asset": "assets/vector-56.svg", "variants": {}, "availability": "reference only; individual asset files not supplied in task directory"}]`

**Accessibility (proposed):** Expose a button with meaningful label and at least 44 pt hit region without changing visible icon geometry.

### AC-PD-007 / PD-content — Product content

Given the reference fixture, when details render, then content layout matches nodes 2:4323.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 745, "y": 758, "w": 390, "h": 941}, "exportedLayout": {"mode": "VERTICAL", "itemSpacing": 22, "padding": {"t": 12, "r": 24, "b": 24, "l": 24}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 0, "y": 108, "w": 390, "h": 941}, "nodes": [{"nodeId": "2:4323", "box": {"x": 745, "y": 758, "w": 390, "h": 941}, "layout": {"mode": "VERTICAL", "itemSpacing": 22, "padding": {"t": 12, "r": 24, "b": 24, "l": 24}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4323"}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[]`

**Resources:** `[]`

**Accessibility (proposed):** Expose meaningful text in reading order; hide duplicate decorative icon children and system chrome.

### AC-PD-008 / PD-gallery — Product gallery

Given the reference fixture, when details render, then gallery layout matches nodes 2:4324.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 769, "y": 770, "w": 342, "h": 292}, "exportedLayout": {"mode": "VERTICAL", "itemSpacing": 12, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 120, "w": 342, "h": 292}, "nodes": [{"nodeId": "2:4324", "box": {"x": 769, "y": 770, "w": 342, "h": 292}, "layout": {"mode": "VERTICAL", "itemSpacing": 12, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4324"}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[]`

**Resources:** `[]`

**Accessibility (proposed):** Expose meaningful text in reading order; hide duplicate decorative icon children and system chrome.

### AC-PD-009 / PD-photo — Product photograph

Given the reference fixture, when details render, then product photograph matches nodes 2:4326.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 769, "y": 770, "w": 342, "h": 275}, "exportedLayout": {"mode": "NONE", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 120, "w": 342, "h": 275}, "nodes": [{"nodeId": "2:4326", "box": {"x": 769, "y": 770, "w": 342, "h": 275}, "layout": {"mode": "NONE", "sizingH": "FILL", "sizingV": "FIXED"}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4326", "cornerRadius": 12}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[]`

**Resources:** `[{"nodeId": "2:4326", "asset": "assets/product-photograph-6@2x.png", "variants": {"2x": "assets/product-photograph-6@2x.png", "3x": "assets/product-photograph-6@3x.png"}, "availability": "reference only; individual asset files not supplied in task directory"}]`

**Accessibility (proposed):** Expose meaningful text in reading order; hide duplicate decorative icon children and system chrome.

### AC-PD-010 / PD-organic — Organic badge

Given the reference fixture, when details render, then overlay badge matches nodes 2:4327, 2:4792, 2:4793, 2:4329.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 783, "y": 784, "w": 120, "h": 27}, "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 5, "padding": {"t": 7, "r": 10, "b": 7, "l": 10}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 38, "y": 134, "w": 120, "h": 27}, "nodes": [{"nodeId": "2:4327", "box": {"x": 783, "y": 784, "w": 120, "h": 27}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 5, "padding": {"t": 7, "r": 10, "b": 7, "l": 10}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}}, {"nodeId": "2:4792", "box": {"x": 793, "y": 791, "w": 13, "h": 13}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4793", "box": {"x": 795.1671142578125, "y": 792.625, "w": 8.665800094604492, "h": 9.75}, "layout": {}}, {"nodeId": "2:4329", "box": {"x": 811, "y": 791.5, "w": 82, "h": 12}, "layout": {}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4327", "fills": [{"hex": "#faf8f1", "opacity": 1}], "cornerRadius": 100}, {"nodeId": "2:4792"}, {"nodeId": "2:4793"}, {"nodeId": "2:4329", "font": {"family": "Inter", "style": "Semi Bold", "size": 10, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[{"nodeId": "2:4329", "text": "Certified organic"}]`

**Resources:** `[{"nodeId": "2:4793", "asset": "assets/vector-58.svg", "variants": {}, "availability": "reference only; individual asset files not supplied in task directory"}]`

**Accessibility (proposed):** Expose meaningful text in reading order; hide duplicate decorative icon children and system chrome.

### AC-PD-011 / PD-pagination — Gallery pagination

Given the reference fixture, when details render, then page indicators; interaction unproven matches nodes 2:4330, 2:4331, 2:4332, 2:4333.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 769, "y": 1057, "w": 342, "h": 5}, "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 5, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 407, "w": 342, "h": 5}, "nodes": [{"nodeId": "2:4330", "box": {"x": 769, "y": 1057, "w": 342, "h": 5}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 5, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}, {"nodeId": "2:4331", "box": {"x": 920, "y": 1057, "w": 20, "h": 5}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4332", "box": {"x": 945, "y": 1057, "w": 5, "h": 5}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4333", "box": {"x": 955, "y": 1057, "w": 5, "h": 5}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4330"}, {"nodeId": "2:4331", "fills": [{"hex": "#315d3d", "opacity": 1}], "cornerRadius": 100}, {"nodeId": "2:4332", "fills": [{"hex": "#e1e4d8", "opacity": 1}]}, {"nodeId": "2:4333", "fills": [{"hex": "#e1e4d8", "opacity": 1}]}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[]`

**Resources:** `[]`

**Accessibility (proposed):** Expose meaningful text in reading order; hide duplicate decorative icon children and system chrome.

### AC-PD-012 / PD-introduction — Product introduction

Given the reference fixture, when details render, then product identity matches nodes 2:4334.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 769, "y": 1084, "w": 342, "h": 85}, "exportedLayout": {"mode": "VERTICAL", "itemSpacing": 10, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 434, "w": 342, "h": 85}, "nodes": [{"nodeId": "2:4334", "box": {"x": 769, "y": 1084, "w": 342, "h": 85}, "layout": {"mode": "VERTICAL", "itemSpacing": 10, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4334"}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[]`

**Resources:** `[]`

**Accessibility (proposed):** Expose meaningful text in reading order; hide duplicate decorative icon children and system chrome.

### AC-PD-013 / PD-category — Category

Given the reference fixture, when details render, then eyebrow matches nodes 2:4335.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 769, "y": 1084, "w": 178, "h": 12}, "exportedLayout": {}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 434, "w": 178, "h": 12}, "nodes": [{"nodeId": "2:4335", "box": {"x": 769, "y": 1084, "w": 178, "h": 12}, "layout": {}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4335", "font": {"family": "Inter", "style": "Semi Bold", "size": 10, "weight": 600, "lineHeight": "auto", "letterSpacing": 1.600000023841858, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[{"nodeId": "2:4335", "text": "VEGETABLES · SEASONAL FAVORITE"}]`

**Resources:** `[]`

**Accessibility (proposed):** Expose meaningful text in reading order; hide duplicate decorative icon children and system chrome.

### AC-PD-014 / PD-product-name — Product name

Given the reference fixture, when details render, then heading matches nodes 2:4336.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 769, "y": 1106, "w": 342, "h": 38}, "exportedLayout": {}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 456, "w": 342, "h": 38}, "nodes": [{"nodeId": "2:4336", "box": {"x": 769, "y": 1106, "w": 342, "h": 38}, "layout": {}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4336", "font": {"family": "Lora", "style": "Regular", "size": 30, "weight": 400, "lineHeight": "auto", "letterSpacing": -1, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[{"nodeId": "2:4336", "text": "Heirloom tomatoes"}]`

**Resources:** `[]`

**Accessibility (proposed):** Expose meaningful text in reading order; hide duplicate decorative icon children and system chrome.

### AC-PD-015 / PD-farm — Farm name

Given the reference fixture, when details render, then origin label; link unproven matches nodes 2:4338.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 769, "y": 1154, "w": 170, "h": 15}, "exportedLayout": {}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 504, "w": 170, "h": 15}, "nodes": [{"nodeId": "2:4338", "box": {"x": 769, "y": 1154, "w": 170, "h": 15}, "layout": {}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4338", "font": {"family": "Inter", "style": "Regular", "size": 12, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[{"nodeId": "2:4338", "text": "Willow Creek Farm · California"}]`

**Resources:** `[]`

**Accessibility (proposed):** Expose meaningful text in reading order; hide duplicate decorative icon children and system chrome.

### AC-PD-016 / PD-rating — Rating

Given the reference fixture, when details render, then rating display; link unproven matches nodes 2:4339, 2:4795, 2:4796, 2:4341.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 1052, "y": 1155, "w": 59, "h": 13}, "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 4, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 307, "y": 505, "w": 59, "h": 13}, "nodes": [{"nodeId": "2:4339", "box": {"x": 1052, "y": 1155, "w": 59, "h": 13}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 4, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}}, {"nodeId": "2:4795", "box": {"x": 1052, "y": 1155, "w": 13, "h": 13}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4796", "box": {"x": 1053.0828857421875, "y": 1156.0828857421875, "w": 10.834310531616211, "h": 10.330702781677246}, "layout": {}}, {"nodeId": "2:4341", "box": {"x": 1069, "y": 1155, "w": 42, "h": 13}, "layout": {}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4339"}, {"nodeId": "2:4795"}, {"nodeId": "2:4796"}, {"nodeId": "2:4341", "font": {"family": "", "style": "", "size": 11, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[{"nodeId": "2:4341", "text": "4.9 (48)"}]`

**Resources:** `[{"nodeId": "2:4796", "asset": "assets/vector-60.svg", "variants": {}, "availability": "reference only; individual asset files not supplied in task directory"}]`

**Accessibility (proposed):** Expose meaningful text in reading order; hide duplicate decorative icon children and system chrome.

### AC-PD-017 / PD-price-quantity — Price and quantity

Given the reference fixture, when details render, then price and stepper row matches nodes 2:4342.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 769, "y": 1191, "w": 342, "h": 34}, "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "HUG"}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 541, "w": 342, "h": 34}, "nodes": [{"nodeId": "2:4342", "box": {"x": 769, "y": 1191, "w": 342, "h": 34}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "HUG"}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4342"}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[]`

**Resources:** `[]`

**Accessibility (proposed):** Expose meaningful text in reading order; hide duplicate decorative icon children and system chrome.

### AC-PD-018 / PD-price — Price

Given the reference fixture, when details render, then price display matches nodes 2:4343, 2:4344, 2:4345.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 769, "y": 1191, "w": 128, "h": 34}, "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 6, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "BASELINE", "sizingH": "HUG", "sizingV": "HUG"}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 541, "w": 128, "h": 34}, "nodes": [{"nodeId": "2:4343", "box": {"x": 769, "y": 1191, "w": 128, "h": 34}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 6, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "BASELINE", "sizingH": "HUG", "sizingV": "HUG"}}, {"nodeId": "2:4344", "box": {"x": 769, "y": 1191, "w": 81, "h": 34}, "layout": {}}, {"nodeId": "2:4345", "box": {"x": 856, "y": 1206, "w": 41, "h": 15}, "layout": {}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4343"}, {"nodeId": "2:4344", "font": {"family": "Inter", "style": "Semi Bold", "size": 28, "weight": 600, "lineHeight": "auto", "letterSpacing": -1, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}, {"nodeId": "2:4345", "font": {"family": "Inter", "style": "Regular", "size": 12, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[{"nodeId": "2:4344", "text": "$4.50"}, {"nodeId": "2:4345", "text": "/ 500 g"}]`

**Resources:** `[]`

**Accessibility (proposed):** Expose meaningful text in reading order; hide duplicate decorative icon children and system chrome.

### AC-PD-019 / PD-stepper — Quantity stepper

Given the reference fixture, when details render, then quantity control container matches nodes 2:4346.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 1030, "y": 1191, "w": 81, "h": 34}, "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 14, "padding": {"t": 0, "r": 9, "b": 0, "l": 9}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "FIXED"}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 285, "y": 541, "w": 81, "h": 34}, "nodes": [{"nodeId": "2:4346", "box": {"x": 1030, "y": 1191, "w": 81, "h": 34}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 14, "padding": {"t": 0, "r": 9, "b": 0, "l": 9}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "FIXED"}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4346", "strokes": [{"hex": "#e1e4d8", "opacity": 1}], "strokeWeight": 1, "cornerRadius": 8}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[]`

**Resources:** `[]`

**Accessibility (proposed):** Expose meaningful text in reading order; hide duplicate decorative icon children and system chrome.

### AC-PD-020 / PD-decrease — minus

Given the reference fixture, when details render, then decrement affordance matches nodes 2:4798, 2:4799.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 1039, "y": 1201, "w": 14, "h": 14}, "exportedLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 294, "y": 551, "w": 14, "h": 14}, "nodes": [{"nodeId": "2:4798", "box": {"x": 1039, "y": 1201, "w": 14, "h": 14}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4799", "box": {"x": 1041.916259765625, "y": 1208, "w": 8.167600631713867, "h": 0}, "layout": {}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4798"}, {"nodeId": "2:4799"}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[]`

**Resources:** `[{"nodeId": "2:4799", "asset": "assets/vector-14.svg", "variants": {}, "availability": "reference only; individual asset files not supplied in task directory"}]`

**Accessibility (proposed):** Expose a button with meaningful label and at least 44 pt hit region without changing visible icon geometry.

### AC-PD-021 / PD-quantity — Quantity

Given the reference fixture, when details render, then quantity value matches nodes 2:4348.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 1067, "y": 1200, "w": 7, "h": 16}, "exportedLayout": {}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 322, "y": 550, "w": 7, "h": 16}, "nodes": [{"nodeId": "2:4348", "box": {"x": 1067, "y": 1200, "w": 7, "h": 16}, "layout": {}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4348", "font": {"family": "Inter", "style": "Semi Bold", "size": 13, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[{"nodeId": "2:4348", "text": "1"}]`

**Resources:** `[]`

**Accessibility (proposed):** Expose meaningful text in reading order; hide duplicate decorative icon children and system chrome.

### AC-PD-022 / PD-increase — plus

Given the reference fixture, when details render, then increment affordance matches nodes 2:4801, 2:4802.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 1088, "y": 1201, "w": 14, "h": 14}, "exportedLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 343, "y": 551, "w": 14, "h": 14}, "nodes": [{"nodeId": "2:4801", "box": {"x": 1088, "y": 1201, "w": 14, "h": 14}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4802", "box": {"x": 1090.916259765625, "y": 1203.916259765625, "w": 8.167600631713867, "h": 8.167600631713867}, "layout": {}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4801"}, {"nodeId": "2:4802"}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[]`

**Resources:** `[{"nodeId": "2:4802", "asset": "assets/vector-16.svg", "variants": {}, "availability": "reference only; individual asset files not supplied in task directory"}]`

**Accessibility (proposed):** Expose a button with meaningful label and at least 44 pt hit region without changing visible icon geometry.

### AC-PD-023 / PD-sizes — Pack size

Given the reference fixture, when details render, then size selector layout matches nodes 2:4350.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 769, "y": 1247, "w": 342, "h": 69}, "exportedLayout": {"mode": "VERTICAL", "itemSpacing": 10, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 597, "w": 342, "h": 69}, "nodes": [{"nodeId": "2:4350", "box": {"x": 769, "y": 1247, "w": 342, "h": 69}, "layout": {"mode": "VERTICAL", "itemSpacing": 10, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4350"}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[]`

**Resources:** `[]`

**Accessibility (proposed):** Expose meaningful text in reading order; hide duplicate decorative icon children and system chrome.

### AC-PD-024 / PD-size-label — Label

Given the reference fixture, when details render, then selector label matches nodes 2:4351.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 769, "y": 1247, "w": 100, "h": 15}, "exportedLayout": {}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 597, "w": 100, "h": 15}, "nodes": [{"nodeId": "2:4351", "box": {"x": 769, "y": 1247, "w": 100, "h": 15}, "layout": {}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4351", "font": {"family": "Inter", "style": "Semi Bold", "size": 12, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[{"nodeId": "2:4351", "text": "Choose your size"}]`

**Resources:** `[]`

**Accessibility (proposed):** Expose meaningful text in reading order; hide duplicate decorative icon children and system chrome.

### AC-PD-025 / PD-size-500 — Selected size

Given the reference fixture, when details render, then selected size affordance matches nodes 2:4353, 2:4354, 2:4804, 2:4805.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 769, "y": 1272, "w": 166, "h": 44}, "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 622, "w": 166, "h": 44}, "nodes": [{"nodeId": "2:4353", "box": {"x": 769, "y": 1272, "w": 166, "h": 44}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}}, {"nodeId": "2:4354", "box": {"x": 798.5, "y": 1286, "w": 85, "h": 16}, "layout": {}}, {"nodeId": "2:4804", "box": {"x": 891.5, "y": 1287, "w": 14, "h": 14}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4805", "box": {"x": 893.8338012695312, "y": 1290.5, "w": 9.332399368286133, "h": 6.416199684143066}, "layout": {}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4353", "fills": [{"hex": "#e9eedf", "opacity": 1}], "strokes": [{"hex": "#315d3d", "opacity": 1}], "strokeWeight": 1, "cornerRadius": 12}, {"nodeId": "2:4354", "font": {"family": "Inter", "style": "Semi Bold", "size": 13, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}, {"nodeId": "2:4804"}, {"nodeId": "2:4805"}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[{"nodeId": "2:4354", "text": "500 g · $4.50"}]`

**Resources:** `[{"nodeId": "2:4805", "asset": "assets/vector-66.svg", "variants": {}, "availability": "reference only; individual asset files not supplied in task directory"}]`

**Accessibility (proposed):** Expose a button with meaningful label and at least 44 pt hit region without changing visible icon geometry.

### AC-PD-026 / PD-size-1000 — Size option

Given the reference fixture, when details render, then unselected size affordance matches nodes 2:4356, 2:4357.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 945, "y": 1272, "w": 166, "h": 44}, "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 200, "y": 622, "w": 166, "h": 44}, "nodes": [{"nodeId": "2:4356", "box": {"x": 945, "y": 1272, "w": 166, "h": 44}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}}, {"nodeId": "2:4357", "box": {"x": 992.5, "y": 1286, "w": 71, "h": 16}, "layout": {}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4356", "strokes": [{"hex": "#e1e4d8", "opacity": 1}], "strokeWeight": 1, "cornerRadius": 12}, {"nodeId": "2:4357", "font": {"family": "Inter", "style": "Regular", "size": 13, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[{"nodeId": "2:4357", "text": "1 kg · $9.00"}]`

**Resources:** `[]`

**Accessibility (proposed):** Expose a button with meaningful label and at least 44 pt hit region without changing visible icon geometry.

### AC-PD-027 / PD-nutrition — Nutrition information

Given the reference fixture, when details render, then nutrition card matches nodes 2:4358, 2:4359, 2:4360, 2:4361, 2:4362, 2:4363, 2:4364, 2:4365, 2:4366, 2:4367, 2:4368, 2:4369, 2:4370, 2:4371, 2:4372, 2:4373, 2:4374.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 769, "y": 1338, "w": 342, "h": 105}, "exportedLayout": {"mode": "VERTICAL", "itemSpacing": 16, "padding": {"t": 16, "r": 16, "b": 16, "l": 16}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 688, "w": 342, "h": 105}, "nodes": [{"nodeId": "2:4358", "box": {"x": 769, "y": 1338, "w": 342, "h": 105}, "layout": {"mode": "VERTICAL", "itemSpacing": 16, "padding": {"t": 16, "r": 16, "b": 16, "l": 16}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}, {"nodeId": "2:4359", "box": {"x": 785, "y": 1354, "w": 310, "h": 16}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}, {"nodeId": "2:4360", "box": {"x": 785, "y": 1354, "w": 187, "h": 16}, "layout": {}}, {"nodeId": "2:4361", "box": {"x": 1050, "y": 1354, "w": 45, "h": 12}, "layout": {}}, {"nodeId": "2:4362", "box": {"x": 785, "y": 1386, "w": 310, "h": 41}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}, {"nodeId": "2:4363", "box": {"x": 785, "y": 1386, "w": 23, "h": 41}, "layout": {"mode": "VERTICAL", "itemSpacing": 5, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}}, {"nodeId": "2:4364", "box": {"x": 785, "y": 1386, "w": 23, "h": 24}, "layout": {}}, {"nodeId": "2:4365", "box": {"x": 787, "y": 1415, "w": 19, "h": 12}, "layout": {}}, {"nodeId": "2:4366", "box": {"x": 854.6666870117188, "y": 1386, "w": 49, "h": 41}, "layout": {"mode": "VERTICAL", "itemSpacing": 5, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}}, {"nodeId": "2:4367", "box": {"x": 854.6666870117188, "y": 1386, "w": 49, "h": 24}, "layout": {}}, {"nodeId": "2:4368", "box": {"x": 862.1666870117188, "y": 1415, "w": 34, "h": 12}, "layout": {}}, {"nodeId": "2:4369", "box": {"x": 950.3333740234375, "y": 1386, "w": 49, "h": 41}, "layout": {"mode": "VERTICAL", "itemSpacing": 5, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}}, {"nodeId": "2:4370", "box": {"x": 950.3333740234375, "y": 1386, "w": 49, "h": 24}, "layout": {}}, {"nodeId": "2:4371", "box": {"x": 960.3333740234375, "y": 1415, "w": 29, "h": 12}, "layout": {}}, {"nodeId": "2:4372", "box": {"x": 1046, "y": 1386, "w": 49, "h": 41}, "layout": {"mode": "VERTICAL", "itemSpacing": 5, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}}, {"nodeId": "2:4373", "box": {"x": 1046, "y": 1386, "w": 49, "h": 24}, "layout": {}}, {"nodeId": "2:4374", "box": {"x": 1062.5, "y": 1415, "w": 16, "h": 12}, "layout": {}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4358", "fills": [{"hex": "#e9eedf", "opacity": 1}], "cornerRadius": 18}, {"nodeId": "2:4359"}, {"nodeId": "2:4360", "font": {"family": "Inter", "style": "Semi Bold", "size": 13, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"nodeId": "2:4361", "font": {"family": "Inter", "style": "Regular", "size": 10, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}, {"nodeId": "2:4362"}, {"nodeId": "2:4363"}, {"nodeId": "2:4364", "font": {"family": "Inter", "style": "Semi Bold", "size": 20, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}, {"nodeId": "2:4365", "font": {"family": "Inter", "style": "Regular", "size": 10, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}, {"nodeId": "2:4366"}, {"nodeId": "2:4367", "font": {"family": "Inter", "style": "Semi Bold", "size": 20, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}, {"nodeId": "2:4368", "font": {"family": "Inter", "style": "Regular", "size": 10, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}, {"nodeId": "2:4369"}, {"nodeId": "2:4370", "font": {"family": "Inter", "style": "Semi Bold", "size": 20, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}, {"nodeId": "2:4371", "font": {"family": "Inter", "style": "Regular", "size": 10, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}, {"nodeId": "2:4372"}, {"nodeId": "2:4373", "font": {"family": "Inter", "style": "Semi Bold", "size": 20, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}, {"nodeId": "2:4374", "font": {"family": "Inter", "style": "Regular", "size": 10, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[{"nodeId": "2:4360", "text": "A little goodness in every bite"}, {"nodeId": "2:4361", "text": "per 100 g"}, {"nodeId": "2:4364", "text": "18"}, {"nodeId": "2:4365", "text": "kcal"}, {"nodeId": "2:4367", "text": "0.9 g"}, {"nodeId": "2:4368", "text": "Protein"}, {"nodeId": "2:4370", "text": "3.9 g"}, {"nodeId": "2:4371", "text": "Carbs"}, {"nodeId": "2:4373", "text": "0.2 g"}, {"nodeId": "2:4374", "text": "Fat"}]`

**Resources:** `[]`

**Accessibility (proposed):** Expose meaningful text in reading order; hide duplicate decorative icon children and system chrome.

### AC-PD-028 / PD-harvest — About the harvest

Given the reference fixture, when details render, then harvest information matches nodes 2:4375, 2:4376, 2:4377, 2:4378, 2:4807, 2:4808, 2:4380.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 769, "y": 1465, "w": 342, "h": 127}, "exportedLayout": {"mode": "VERTICAL", "itemSpacing": 10, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 815, "w": 342, "h": 127}, "nodes": [{"nodeId": "2:4375", "box": {"x": 769, "y": 1465, "w": 342, "h": 127}, "layout": {"mode": "VERTICAL", "itemSpacing": 10, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}, {"nodeId": "2:4376", "box": {"x": 769, "y": 1465, "w": 312, "h": 28}, "layout": {}}, {"nodeId": "2:4377", "box": {"x": 769, "y": 1503, "w": 342, "h": 63}, "layout": {}}, {"nodeId": "2:4378", "box": {"x": 769, "y": 1576, "w": 342, "h": 16}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "HUG"}}, {"nodeId": "2:4807", "box": {"x": 769, "y": 1576, "w": 16, "h": 16}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4808", "box": {"x": 770.3328247070312, "y": 1577.332763671875, "w": 12.66719913482666, "h": 12.66719913482666}, "layout": {}}, {"nodeId": "2:4380", "box": {"x": 793, "y": 1577.5, "w": 318, "h": 13}, "layout": {}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4375"}, {"nodeId": "2:4376", "font": {"family": "Lora", "style": "Regular", "size": 22, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"nodeId": "2:4377", "font": {"family": "Inter", "style": "Regular", "size": 13, "weight": 400, "lineHeight": 21.449999690055847, "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}, {"nodeId": "2:4378"}, {"nodeId": "2:4807"}, {"nodeId": "2:4808"}, {"nodeId": "2:4380", "font": {"family": "Inter", "style": "Regular", "size": 11, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[{"nodeId": "2:4376", "text": "Sun-ripened. Full of character."}, {"nodeId": "2:4377", "text": "Sweet, juicy heirlooms grown in living soil at Willow Creek Farm. Hand-picked at peak ripeness. Lovely in salads, on toast, or just with a pinch of sea salt."}, {"nodeId": "2:4380", "text": "Store at room temperature. Enjoy within 5 days."}]`

**Resources:** `[{"nodeId": "2:4808", "asset": "assets/vector-68.svg", "variants": {}, "availability": "reference only; individual asset files not supplied in task directory"}]`

**Accessibility (proposed):** Expose meaningful text in reading order; hide duplicate decorative icon children and system chrome.

### AC-PD-029 / PD-delivery — Delivery promise

Given the reference fixture, when details render, then delivery promise card matches nodes 2:4381, 2:4810, 2:4811, 2:4383, 2:4384, 2:4385.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 769, "y": 1614, "w": 342, "h": 61}, "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 12, "padding": {"t": 14, "r": 14, "b": 14, "l": 14}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "HUG"}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 964, "w": 342, "h": 61}, "nodes": [{"nodeId": "2:4381", "box": {"x": 769, "y": 1614, "w": 342, "h": 61}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 12, "padding": {"t": 14, "r": 14, "b": 14, "l": 14}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "HUG"}}, {"nodeId": "2:4810", "box": {"x": 783, "y": 1632.5, "w": 24, "h": 24}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4811", "box": {"x": 784.9992065429688, "y": 1636.5008544921875, "w": 20.00160026550293, "h": 15.99839973449707}, "layout": {}}, {"nodeId": "2:4383", "box": {"x": 819, "y": 1628, "w": 206, "h": 33}, "layout": {"mode": "VERTICAL", "itemSpacing": 5, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "HUG", "sizingV": "HUG"}}, {"nodeId": "2:4384", "box": {"x": 819, "y": 1628, "w": 206, "h": 15}, "layout": {}}, {"nodeId": "2:4385", "box": {"x": 819, "y": 1648, "w": 191, "h": 13}, "layout": {}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4381", "strokes": [{"hex": "#e1e4d8", "opacity": 1}], "strokeWeight": 1, "cornerRadius": 12}, {"nodeId": "2:4810"}, {"nodeId": "2:4811"}, {"nodeId": "2:4383"}, {"nodeId": "2:4384", "font": {"family": "Inter", "style": "Semi Bold", "size": 12, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"nodeId": "2:4385", "font": {"family": "Inter", "style": "Regular", "size": 11, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[{"nodeId": "2:4384", "text": "At your door tomorrow, 9 am–12 pm"}, {"nodeId": "2:4385", "text": "$3.50 delivery · Free on orders $35+"}]`

**Resources:** `[{"nodeId": "2:4811", "asset": "assets/vector-70.svg", "variants": {}, "availability": "reference only; individual asset files not supplied in task directory"}]`

**Accessibility (proposed):** Expose meaningful text in reading order; hide duplicate decorative icon children and system chrome.

### AC-PD-030 / PD-purchase — Purchase actions

Given the reference fixture, when details render, then purchase footer layout matches nodes 2:4386.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 745, "y": 1699, "w": 390, "h": 102}, "exportedLayout": {"mode": "VERTICAL", "itemSpacing": 12, "padding": {"t": 18, "r": 24, "b": 8, "l": 24}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 0, "y": 1049, "w": 390, "h": 102}, "nodes": [{"nodeId": "2:4386", "box": {"x": 745, "y": 1699, "w": 390, "h": 102}, "layout": {"mode": "VERTICAL", "itemSpacing": 12, "padding": {"t": 18, "r": 24, "b": 8, "l": 24}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4386", "fills": [{"hex": "#ffffff", "opacity": 1}], "strokes": [{"hex": "#e1e4d8", "opacity": 1}]}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[]`

**Resources:** `[]`

**Accessibility (proposed):** Expose meaningful text in reading order; hide duplicate decorative icon children and system chrome.

### AC-PD-031 / PD-add-cart — Button

Given the reference fixture, when details render, then outlined action button matches nodes 2:4388, 2:4813, 2:4814, 2:4390.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 769, "y": 1717, "w": 166, "h": 52}, "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 9, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 1067, "w": 166, "h": 52}, "nodes": [{"nodeId": "2:4388", "box": {"x": 769, "y": 1717, "w": 166, "h": 52}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 9, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}}, {"nodeId": "2:4813", "box": {"x": 800.5, "y": 1734, "w": 18, "h": 18}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4814", "box": {"x": 801.9993896484375, "y": 1737.0006103515625, "w": 15.001199722290039, "h": 12.000598907470703}, "layout": {}}, {"nodeId": "2:4390", "box": {"x": 827.5, "y": 1734.5, "w": 76, "h": 17}, "layout": {}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4388", "fills": [{"hex": "#faf8f1", "opacity": 1}], "strokes": [{"hex": "#315d3d", "opacity": 1}], "strokeWeight": 1, "cornerRadius": 12}, {"nodeId": "2:4813"}, {"nodeId": "2:4814"}, {"nodeId": "2:4390", "font": {"family": "Inter", "style": "Semi Bold", "size": 14, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[{"nodeId": "2:4390", "text": "Add to cart"}]`

**Resources:** `[{"nodeId": "2:4814", "asset": "assets/vector-72.svg", "variants": {}, "availability": "reference only; individual asset files not supplied in task directory"}]`

**Accessibility (proposed):** Expose a button with meaningful label and at least 44 pt hit region without changing visible icon geometry.

### AC-PD-032 / PD-buy-now — Button

Given the reference fixture, when details render, then filled action button matches nodes 2:4391, 2:4392, 2:4816, 2:4817.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 947, "y": 1717, "w": 164, "h": 52}, "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 9, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 202, "y": 1067, "w": 164, "h": 52}, "nodes": [{"nodeId": "2:4391", "box": {"x": 947, "y": 1717, "w": 164, "h": 52}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 9, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}}, {"nodeId": "2:4392", "box": {"x": 986.5, "y": 1734.5, "w": 58, "h": 17}, "layout": {}}, {"nodeId": "2:4816", "box": {"x": 1053.5, "y": 1734, "w": 18, "h": 18}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4817", "box": {"x": 1057.2493896484375, "y": 1737.7493896484375, "w": 10.501199722290039, "h": 10.501199722290039}, "layout": {}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4391", "fills": [{"hex": "#315d3d", "opacity": 1}], "strokes": [{"hex": "#315d3d", "opacity": 1}], "strokeWeight": 0, "cornerRadius": 12}, {"nodeId": "2:4392", "font": {"family": "Inter", "style": "Semi Bold", "size": 14, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#faf8f1", "opacity": 1}}, {"nodeId": "2:4816"}, {"nodeId": "2:4817"}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[{"nodeId": "2:4392", "text": "Buy now"}]`

**Resources:** `[{"nodeId": "2:4817", "asset": "assets/vector-36.svg", "variants": {}, "availability": "reference only; individual asset files not supplied in task directory"}]`

**Accessibility (proposed):** Expose a button with meaningful label and at least 44 pt hit region without changing visible icon geometry.

### AC-PD-033 / PD-total — Total

Given the reference fixture, when details render, then purchase summary matches nodes 2:4394.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 769, "y": 1781, "w": 342, "h": 12}, "exportedLayout": {}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 1131, "w": 342, "h": 12}, "nodes": [{"nodeId": "2:4394", "box": {"x": 769, "y": 1781, "w": 342, "h": 12}, "layout": {}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4394", "font": {"family": "Inter", "style": "Regular", "size": 10, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "CENTER"}, "color": {"hex": "#7a8173", "opacity": 1}}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[{"nodeId": "2:4394", "text": "1 pack · 500 g · $4.50"}]`

**Resources:** `[]`

**Accessibility (proposed):** Expose meaningful text in reading order; hide duplicate decorative icon children and system chrome.

### AC-PD-034 / PD-home — Home indicator

Given the reference fixture, when details render, then system bottom treatment matches nodes 2:4395, 2:4396.

**Layout:** `{"sourceKind": "observed", "exportedBox": {"x": 745, "y": 1801, "w": 390, "h": 30}, "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 8, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "MAX", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedLocalBox": {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 0, "y": 1151, "w": 390, "h": 30}, "nodes": [{"nodeId": "2:4395", "box": {"x": 745, "y": 1801, "w": 390, "h": 30}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 8, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "MAX", "sizingH": "FILL", "sizingV": "FIXED"}}, {"nodeId": "2:4396", "box": {"x": 877, "y": 1819, "w": 126, "h": 4}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}]}`

**Appearance:** `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4395"}, {"nodeId": "2:4396", "fills": [{"hex": "#263c2d", "opacity": 1}], "cornerRadius": 100}], "unspecified": "Missing fills, mixed text runs, image fit mode and font licensing are unknown; do not substitute inferred tokens as observed."}`

**Exact copy:** `[]`

**Resources:** `[]`

**Accessibility (proposed):** Expose meaningful text in reading order; hide duplicate decorative icon children and system chrome.

## Unresolved flows

- Tap PD-back → **unknown**; sourceKind unknown. Visible affordance supplies no destination, guard, back behavior or API.
- Tap PD-favorite → **unknown**; sourceKind unknown. Visible affordance supplies no destination, guard, back behavior or API.
- Tap PD-decrease → **unknown**; sourceKind unknown. Visible affordance supplies no destination, guard, back behavior or API.
- Tap PD-increase → **unknown**; sourceKind unknown. Visible affordance supplies no destination, guard, back behavior or API.
- Tap PD-size-500 → **unknown**; sourceKind unknown. Visible affordance supplies no destination, guard, back behavior or API.
- Tap PD-size-1000 → **unknown**; sourceKind unknown. Visible affordance supplies no destination, guard, back behavior or API.
- Tap PD-add-cart → **unknown**; sourceKind unknown. Visible affordance supplies no destination, guard, back behavior or API.
- Tap PD-buy-now → **unknown**; sourceKind unknown. Visible affordance supplies no destination, guard, back behavior or API.

Gallery indicators, farm and rating are displays in current evidence; their interactivity is an open question. The photo is tomatoes on pale cloth with a top-left organic badge. No branded header/gradient overlay appears in this design. Rating export lacks font family/style/color and mixed runs; screenshot shows gold star, dark 4.9, muted (48). These visual observations do not recover exact missing tokens.

## Open decisions

- Where does Back lead, and what state is restored on return?
- Does the heart toggle a saved product, require authentication, persist locally/remotely, and how are failures represented?
- Are photo swipes, pagination dots, farm origin, and rating interactive? What are their destinations and alternate assets?
- What are quantity minimum/maximum, stock limits, decrement-at-one behavior, and rapid-tap policy?
- Does changing size retain quantity, update price/unit/total, and what availability states exist?
- What are Add to cart and Buy now destinations, guards, API payloads, pending/success/error/cancel states, authentication rules and idempotency policy?
- Is the footer fixed, sticky, or part of scrolling content? Which viewport/device sizes, safe-area rules, and text sizes are supported?
- Which data, locale/currency, timezone, delivery thresholds and time-window rules are authoritative?
- Provide missing referenced image/vector assets, fonts, rating text run styles, and intended crop/fit behavior.
- Are extra locales/themes required? No additional references or approvals are supplied.

## Responsibilities, dependencies and impacts

Parent story covers visual containers and all component IDs above. Visual leaf components render supplied state; proposed view model owns pack/count and injected actions only after contracts are chosen. Unit and UI cases below are child-subtask specifications, with component links. Dependencies: obtain assets/fonts; resolve runtime/API contracts and device/a11y scope; approve detailed package before implementation/live Jira effects. Branch/Jira parent keys are unassigned because no provider/project or repository integration scope is approved.

API/data impact: unknown for saving/cart/buy; no endpoint, stock model, order/payment state or schema inferred. Security impact: visual-only draft introduces none; authentication and purchase security await contracts. Environment impact: iOS runner, device matrix, font registration and asset delivery must be established; no build performed. No analytics is included.

## Definition of Done

- Every observed component and exact copy is implemented with sourced resources and measured layout.
- Product decisions resolve each interaction, state, limits and approved destination before behavior implementation.
- Approved unit/UI cases execute with linked IDs and actual reports; proposed cases remain unapproved until decisions are recorded.
- Matching-state real app screenshots are compared without rescaling or copying reference; tolerances must be agreed, missing assets/tokens resolved.
- Accessibility and responsive behavior are validated on approved devices and text sizes.
- Any authorized Jira parent/subtasks are created only by parent connector, duplicate checked and full-content/parent read back.

## Detailed test subtasks

Observed means evidence-based expected presentation, not a test execution receipt. Proposed cases give concrete candidate oracles subject to the stated decision dependencies. Unknown cases assert documentation limitations only.

### UT-PD-001 — Unit: Initial presentation model matches exported fixture

Source: **observed**. Categories: initial-state. Components: PD-size-500, PD-size-1000, PD-quantity, PD-price, PD-total, PD-rating, PD-nutrition.

Preconditions: Use supplied product snapshot; no service behavior assumed

Steps:
1. Initialize presentation model with exported values.
2. Read size, quantity, price, rating, nutrition and total.

Expected results:
- Selected option is 500 g · $4.50; quantity is 1.
- Price is $4.50 with / 500 g; total is 1 pack · 500 g · $4.50.
- Rating is 4.9 (48); per 100 g nutrition is 18 kcal, 0.9 g Protein, 3.9 g Carbs, 0.2 g Fat.

### UT-PD-002 — Unit: Unresolved flows remain unresolved in specification

Source: **unknown**. Categories: navigation. Components: PD-back, PD-favorite, PD-decrease, PD-increase, PD-size-500, PD-size-1000, PD-add-cart, PD-buy-now.

Preconditions: Only node tree and screenshot available

Steps:
1. Enumerate all interactive components.
2. Resolve design-evidence routes without added configuration.

Expected results:
- Exactly eight affordances have flow entries: back, favorite, decrease, increase, both sizes, Add to cart, Buy now.
- All destinations/sourceKind remain unknown; no checkout, cart, catalog, or saved-product destination is asserted as observed.

### UT-PD-003 — Unit: Increment quantity

Source: **proposed**. Categories: validation. Components: PD-increase, PD-quantity, PD-total.

Preconditions: Quantity 1, 500 g; approval of arithmetic rule pending; this is a proposed oracle, not approved behavior.

Steps:
1. Invoke increment once.

Expected results:
- Recommended: quantity 2 and total 2 packs · 1 kg · $9.00; per-pack price stays $4.50.

### UT-PD-004 — Unit: Lower quantity boundary

Source: **proposed**. Categories: validation. Components: PD-decrease, PD-quantity, PD-total.

Preconditions: Quantity 1; proposed minimum 1 pending approval; this is a proposed oracle, not approved behavior.

Steps:
1. Invoke decrement once.

Expected results:
- Recommended: quantity remains 1; no zero/negative order, request count 0.

### UT-PD-005 — Unit: Upper quantity boundary

Source: **proposed**. Categories: validation. Components: PD-increase, PD-quantity, PD-total.

Preconditions: Proposed max 10 and stock 10 pending approval; this is a proposed oracle, not approved behavior.

Steps:
1. Increment from 9.
2. Increment again from 10.

Expected results:
- Recommended: first action yields 10, second remains 10; total $45.00; reject over-limit change.

### UT-PD-006 — Unit: Change pack and retain count

Source: **proposed**. Categories: validation, rapid-tap. Components: PD-size-500, PD-size-1000, PD-price, PD-total.

Preconditions: Quantity 2 at 500 g; retention/arithmetic proposal pending; this is a proposed oracle, not approved behavior.

Steps:
1. Select 1 kg once.
2. Select 1 kg again.

Expected results:
- Recommended: one selection, quantity stays 2, price $9.00 / 1 kg and total $18.00; repeated selection produces no duplicate operation.

### UT-PD-007 — Unit: Rapid cart action

Source: **proposed**. Categories: rapid-tap. Components: PD-add-cart, PD-total.

Preconditions: Mock cart service; proposed single in-flight request pending approval; this is a proposed oracle, not approved behavior.

Steps:
1. Tap Add to cart five times before completion.
2. Resolve success.

Expected results:
- Recommended: exactly one request for product/500 g/quantity 1; cart increases by 1, one confirmation; destination remains undecided.

### UT-PD-008 — Unit: Cart failure and retry

Source: **proposed**. Categories: errors. Components: PD-add-cart.

Preconditions: Mock network fails first request; retry policy pending; this is a proposed oracle, not approved behavior.

Steps:
1. Tap Add to cart.
2. Return network failure.
3. Retry once and return success.

Expected results:
- Recommended: failure leaves cart count unchanged and clears pending state, displays retryable failure; retry creates exactly one new request and one successful cart addition.

### UT-PD-009 — Unit: Buy now double activation

Source: **proposed**. Categories: navigation, rapid-tap. Components: PD-buy-now.

Preconditions: Mock purchase handoff; route D must first be explicitly chosen; this is a proposed oracle, not approved behavior.

Steps:
1. Tap Buy now five times while handoff pending.

Expected results:
- Recommended: one handoff to approved D with chosen pack/quantity; zero duplicate pushes/orders. D is not defined by this design.

### UT-PD-010 — Unit: Cancel purchase handoff

Source: **proposed**. Categories: navigation, lifecycle. Components: PD-buy-now, PD-quantity, PD-size-500.

Preconditions: Approved destination D and cancellation policy needed; this is a proposed oracle, not approved behavior.

Steps:
1. Activate Buy now.
2. Cancel at D.
3. Return.

Expected results:
- Recommended: no paid order; one return to product details with selection and quantity preserved.

### UT-PD-011 — Unit: Back uses injected approved target

Source: **proposed**. Categories: navigation, rapid-tap. Components: PD-back.

Preconditions: Target B and restoration policy absent; this is a proposed oracle, not approved behavior.

Steps:
1. Configure approved B.
2. Activate Back twice during transition.

Expected results:
- Recommended: one navigation to B; no second pop, and restore product state on return. B remains unknown until chosen.

### UT-PD-012 — Unit: Favorite failure rollback

Source: **proposed**. Categories: errors. Components: PD-favorite.

Preconditions: Proposed favorite persistence service; initially unsaved; this is a proposed oracle, not approved behavior.

Steps:
1. Tap heart.
2. Return persistence failure.

Expected results:
- Recommended: one write request; heart returns to unsaved outline and accessible failure is exposed; no false saved confirmation.

### UT-PD-013 — Unit: Invalid product values

Source: **proposed**. Categories: validation, errors. Components: PD-quantity, PD-price, PD-add-cart, PD-buy-now.

Preconditions: Validation/error contract pending; quantity 0, -1, 1.5; price missing; product unavailable; this is a proposed oracle, not approved behavior.

Steps:
1. Load each invalid fixture.
2. Attempt both purchase actions.

Expected results:
- Recommended: invalid/unavailable fixture rejects purchase with 0 service requests; readable error identifies invalid quantity or missing/unavailable product; no fabricated price.

### UT-PD-014 — Unit: Recreation during pending purchase

Source: **proposed**. Categories: lifecycle. Components: PD-add-cart, PD-size-500, PD-quantity.

Preconditions: Lifecycle/idempotency contract pending; this is a proposed oracle, not approved behavior.

Steps:
1. Start cart request.
2. Recreate presentation.
3. Complete original request.

Expected results:
- Recommended: recreation starts 0 extra requests; exactly one completion is applied and chosen size/count survive.

### UI-PD-001 — UI: Render Heirloom tomato details

Source: **observed**. Categories: presence, visual. Components: PD-screen.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-screen against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4311.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 0, "y": 0, "w": 390, "h": 1181}; preserve exported arrangement, typography, colors and corner radii.

### UI-PD-002 — UI: Render Status bar

Source: **observed**. Categories: presence, visual. Components: PD-status.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-status against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4312, 2:4313, 2:4314, 2:4777, 2:4778, 2:4780, 2:4781, 2:4783, 2:4784.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 0, "y": 0, "w": 390, "h": 50}; preserve exported arrangement, typography, colors and corner radii.
- Exact copy: [{"nodeId": "2:4313", "text": "9:41"}]
- Render referenced resources/variants: [{"nodeId": "2:4778", "asset": "assets/vector.svg", "variants": {}, "availability": "reference only; individual asset files not supplied in task directory"}, {"nodeId": "2:4781", "asset": "assets/vector-2.svg", "variants": {}, "availability": "reference only; individual asset files not supplied in task directory"}, {"nodeId": "2:4784", "asset": "assets/vector-4.svg", "variants": {}, "availability": "reference only; individual asset files not supplied in task directory"}]; assets must be obtained before implementation visual acceptance.

### UI-PD-003 — UI: Render Navigation bar

Source: **observed**. Categories: presence, visual. Components: PD-navigation.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-navigation against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4318.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 0, "y": 50, "w": 390, "h": 58}; preserve exported arrangement, typography, colors and corner radii.

### UI-PD-004 — UI: Render Back action

Source: **observed**. Categories: presence, visual. Components: PD-back.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-back against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4319, 2:4786, 2:4787.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 60, "w": 38, "h": 38}; preserve exported arrangement, typography, colors and corner radii.
- Render referenced resources/variants: [{"nodeId": "2:4787", "asset": "assets/vector-54.svg", "variants": {}, "availability": "reference only; individual asset files not supplied in task directory"}]; assets must be obtained before implementation visual acceptance.

### UI-PD-005 — UI: Render Page title

Source: **observed**. Categories: presence, visual. Components: PD-nav-title.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-nav-title against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4321.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 131.5, "y": 70, "w": 143, "h": 18}; preserve exported arrangement, typography, colors and corner radii.
- Exact copy: [{"nodeId": "2:4321", "text": "Fresh from the farm"}]

### UI-PD-006 — UI: Render heart

Source: **observed**. Categories: presence, visual. Components: PD-favorite.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-favorite against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4789, 2:4790.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 344, "y": 68, "w": 22, "h": 22}; preserve exported arrangement, typography, colors and corner radii.
- Render referenced resources/variants: [{"nodeId": "2:4790", "asset": "assets/vector-56.svg", "variants": {}, "availability": "reference only; individual asset files not supplied in task directory"}]; assets must be obtained before implementation visual acceptance.

### UI-PD-007 — UI: Render Product content

Source: **observed**. Categories: presence, visual. Components: PD-content.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-content against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4323.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 0, "y": 108, "w": 390, "h": 941}; preserve exported arrangement, typography, colors and corner radii.

### UI-PD-008 — UI: Render Product gallery

Source: **observed**. Categories: presence, visual. Components: PD-gallery.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-gallery against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4324.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 120, "w": 342, "h": 292}; preserve exported arrangement, typography, colors and corner radii.

### UI-PD-009 — UI: Render Product photograph

Source: **observed**. Categories: presence, visual. Components: PD-photo.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-photo against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4326.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 120, "w": 342, "h": 275}; preserve exported arrangement, typography, colors and corner radii.
- Render referenced resources/variants: [{"nodeId": "2:4326", "asset": "assets/product-photograph-6@2x.png", "variants": {"2x": "assets/product-photograph-6@2x.png", "3x": "assets/product-photograph-6@3x.png"}, "availability": "reference only; individual asset files not supplied in task directory"}]; assets must be obtained before implementation visual acceptance.

### UI-PD-010 — UI: Render Organic badge

Source: **observed**. Categories: presence, visual. Components: PD-organic.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-organic against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4327, 2:4792, 2:4793, 2:4329.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 38, "y": 134, "w": 120, "h": 27}; preserve exported arrangement, typography, colors and corner radii.
- Exact copy: [{"nodeId": "2:4329", "text": "Certified organic"}]
- Render referenced resources/variants: [{"nodeId": "2:4793", "asset": "assets/vector-58.svg", "variants": {}, "availability": "reference only; individual asset files not supplied in task directory"}]; assets must be obtained before implementation visual acceptance.

### UI-PD-011 — UI: Render Gallery pagination

Source: **observed**. Categories: presence, visual. Components: PD-pagination.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-pagination against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4330, 2:4331, 2:4332, 2:4333.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 407, "w": 342, "h": 5}; preserve exported arrangement, typography, colors and corner radii.

### UI-PD-012 — UI: Render Product introduction

Source: **observed**. Categories: presence, visual. Components: PD-introduction.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-introduction against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4334.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 434, "w": 342, "h": 85}; preserve exported arrangement, typography, colors and corner radii.

### UI-PD-013 — UI: Render Category

Source: **observed**. Categories: presence, visual. Components: PD-category.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-category against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4335.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 434, "w": 178, "h": 12}; preserve exported arrangement, typography, colors and corner radii.
- Exact copy: [{"nodeId": "2:4335", "text": "VEGETABLES · SEASONAL FAVORITE"}]

### UI-PD-014 — UI: Render Product name

Source: **observed**. Categories: presence, visual. Components: PD-product-name.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-product-name against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4336.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 456, "w": 342, "h": 38}; preserve exported arrangement, typography, colors and corner radii.
- Exact copy: [{"nodeId": "2:4336", "text": "Heirloom tomatoes"}]

### UI-PD-015 — UI: Render Farm name

Source: **observed**. Categories: presence, visual. Components: PD-farm.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-farm against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4338.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 504, "w": 170, "h": 15}; preserve exported arrangement, typography, colors and corner radii.
- Exact copy: [{"nodeId": "2:4338", "text": "Willow Creek Farm · California"}]

### UI-PD-016 — UI: Render Rating

Source: **observed**. Categories: presence, visual. Components: PD-rating.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-rating against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4339, 2:4795, 2:4796, 2:4341.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 307, "y": 505, "w": 59, "h": 13}; preserve exported arrangement, typography, colors and corner radii.
- Exact copy: [{"nodeId": "2:4341", "text": "4.9 (48)"}]
- Render referenced resources/variants: [{"nodeId": "2:4796", "asset": "assets/vector-60.svg", "variants": {}, "availability": "reference only; individual asset files not supplied in task directory"}]; assets must be obtained before implementation visual acceptance.

### UI-PD-017 — UI: Render Price and quantity

Source: **observed**. Categories: presence, visual. Components: PD-price-quantity.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-price-quantity against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4342.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 541, "w": 342, "h": 34}; preserve exported arrangement, typography, colors and corner radii.

### UI-PD-018 — UI: Render Price

Source: **observed**. Categories: presence, visual. Components: PD-price.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-price against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4343, 2:4344, 2:4345.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 541, "w": 128, "h": 34}; preserve exported arrangement, typography, colors and corner radii.
- Exact copy: [{"nodeId": "2:4344", "text": "$4.50"}, {"nodeId": "2:4345", "text": "/ 500 g"}]

### UI-PD-019 — UI: Render Quantity stepper

Source: **observed**. Categories: presence, visual. Components: PD-stepper.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-stepper against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4346.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 285, "y": 541, "w": 81, "h": 34}; preserve exported arrangement, typography, colors and corner radii.

### UI-PD-020 — UI: Render minus

Source: **observed**. Categories: presence, visual. Components: PD-decrease.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-decrease against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4798, 2:4799.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 294, "y": 551, "w": 14, "h": 14}; preserve exported arrangement, typography, colors and corner radii.
- Render referenced resources/variants: [{"nodeId": "2:4799", "asset": "assets/vector-14.svg", "variants": {}, "availability": "reference only; individual asset files not supplied in task directory"}]; assets must be obtained before implementation visual acceptance.

### UI-PD-021 — UI: Render Quantity

Source: **observed**. Categories: presence, visual. Components: PD-quantity.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-quantity against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4348.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 322, "y": 550, "w": 7, "h": 16}; preserve exported arrangement, typography, colors and corner radii.
- Exact copy: [{"nodeId": "2:4348", "text": "1"}]

### UI-PD-022 — UI: Render plus

Source: **observed**. Categories: presence, visual. Components: PD-increase.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-increase against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4801, 2:4802.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 343, "y": 551, "w": 14, "h": 14}; preserve exported arrangement, typography, colors and corner radii.
- Render referenced resources/variants: [{"nodeId": "2:4802", "asset": "assets/vector-16.svg", "variants": {}, "availability": "reference only; individual asset files not supplied in task directory"}]; assets must be obtained before implementation visual acceptance.

### UI-PD-023 — UI: Render Pack size

Source: **observed**. Categories: presence, visual. Components: PD-sizes.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-sizes against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4350.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 597, "w": 342, "h": 69}; preserve exported arrangement, typography, colors and corner radii.

### UI-PD-024 — UI: Render Label

Source: **observed**. Categories: presence, visual. Components: PD-size-label.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-size-label against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4351.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 597, "w": 100, "h": 15}; preserve exported arrangement, typography, colors and corner radii.
- Exact copy: [{"nodeId": "2:4351", "text": "Choose your size"}]

### UI-PD-025 — UI: Render Selected size

Source: **observed**. Categories: presence, visual. Components: PD-size-500.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-size-500 against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4353, 2:4354, 2:4804, 2:4805.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 622, "w": 166, "h": 44}; preserve exported arrangement, typography, colors and corner radii.
- Exact copy: [{"nodeId": "2:4354", "text": "500 g · $4.50"}]
- Render referenced resources/variants: [{"nodeId": "2:4805", "asset": "assets/vector-66.svg", "variants": {}, "availability": "reference only; individual asset files not supplied in task directory"}]; assets must be obtained before implementation visual acceptance.

### UI-PD-026 — UI: Render Size option

Source: **observed**. Categories: presence, visual. Components: PD-size-1000.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-size-1000 against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4356, 2:4357.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 200, "y": 622, "w": 166, "h": 44}; preserve exported arrangement, typography, colors and corner radii.
- Exact copy: [{"nodeId": "2:4357", "text": "1 kg · $9.00"}]

### UI-PD-027 — UI: Render Nutrition information

Source: **observed**. Categories: presence, visual. Components: PD-nutrition.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-nutrition against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4358, 2:4359, 2:4360, 2:4361, 2:4362, 2:4363, 2:4364, 2:4365, 2:4366, 2:4367, 2:4368, 2:4369, 2:4370, 2:4371, 2:4372, 2:4373, 2:4374.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 688, "w": 342, "h": 105}; preserve exported arrangement, typography, colors and corner radii.
- Exact copy: [{"nodeId": "2:4360", "text": "A little goodness in every bite"}, {"nodeId": "2:4361", "text": "per 100 g"}, {"nodeId": "2:4364", "text": "18"}, {"nodeId": "2:4365", "text": "kcal"}, {"nodeId": "2:4367", "text": "0.9 g"}, {"nodeId": "2:4368", "text": "Protein"}, {"nodeId": "2:4370", "text": "3.9 g"}, {"nodeId": "2:4371", "text": "Carbs"}, {"nodeId": "2:4373", "text": "0.2 g"}, {"nodeId": "2:4374", "text": "Fat"}]

### UI-PD-028 — UI: Render About the harvest

Source: **observed**. Categories: presence, visual. Components: PD-harvest.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-harvest against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4375, 2:4376, 2:4377, 2:4378, 2:4807, 2:4808, 2:4380.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 815, "w": 342, "h": 127}; preserve exported arrangement, typography, colors and corner radii.
- Exact copy: [{"nodeId": "2:4376", "text": "Sun-ripened. Full of character."}, {"nodeId": "2:4377", "text": "Sweet, juicy heirlooms grown in living soil at Willow Creek Farm. Hand-picked at peak ripeness. Lovely in salads, on toast, or just with a pinch of sea salt."}, {"nodeId": "2:4380", "text": "Store at room temperature. Enjoy within 5 days."}]
- Render referenced resources/variants: [{"nodeId": "2:4808", "asset": "assets/vector-68.svg", "variants": {}, "availability": "reference only; individual asset files not supplied in task directory"}]; assets must be obtained before implementation visual acceptance.

### UI-PD-029 — UI: Render Delivery promise

Source: **observed**. Categories: presence, visual. Components: PD-delivery.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-delivery against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4381, 2:4810, 2:4811, 2:4383, 2:4384, 2:4385.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 964, "w": 342, "h": 61}; preserve exported arrangement, typography, colors and corner radii.
- Exact copy: [{"nodeId": "2:4384", "text": "At your door tomorrow, 9 am–12 pm"}, {"nodeId": "2:4385", "text": "$3.50 delivery · Free on orders $35+"}]
- Render referenced resources/variants: [{"nodeId": "2:4811", "asset": "assets/vector-70.svg", "variants": {}, "availability": "reference only; individual asset files not supplied in task directory"}]; assets must be obtained before implementation visual acceptance.

### UI-PD-030 — UI: Render Purchase actions

Source: **observed**. Categories: presence, visual. Components: PD-purchase.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-purchase against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4386.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 0, "y": 1049, "w": 390, "h": 102}; preserve exported arrangement, typography, colors and corner radii.

### UI-PD-031 — UI: Render Button

Source: **observed**. Categories: presence, visual. Components: PD-add-cart.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-add-cart against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4388, 2:4813, 2:4814, 2:4390.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 1067, "w": 166, "h": 52}; preserve exported arrangement, typography, colors and corner radii.
- Exact copy: [{"nodeId": "2:4390", "text": "Add to cart"}]
- Render referenced resources/variants: [{"nodeId": "2:4814", "asset": "assets/vector-72.svg", "variants": {}, "availability": "reference only; individual asset files not supplied in task directory"}]; assets must be obtained before implementation visual acceptance.

### UI-PD-032 — UI: Render Button

Source: **observed**. Categories: presence, visual. Components: PD-buy-now.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-buy-now against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4391, 2:4392, 2:4816, 2:4817.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 202, "y": 1067, "w": 164, "h": 52}; preserve exported arrangement, typography, colors and corner radii.
- Exact copy: [{"nodeId": "2:4392", "text": "Buy now"}]
- Render referenced resources/variants: [{"nodeId": "2:4817", "asset": "assets/vector-36.svg", "variants": {}, "availability": "reference only; individual asset files not supplied in task directory"}]; assets must be obtained before implementation visual acceptance.

### UI-PD-033 — UI: Render Total

Source: **observed**. Categories: presence, visual. Components: PD-total.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-total against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4394.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 24, "y": 1131, "w": 342, "h": 12}; preserve exported arrangement, typography, colors and corner radii.
- Exact copy: [{"nodeId": "2:4394", "text": "1 pack · 500 g · $4.50"}]

### UI-PD-034 — UI: Render Home indicator

Source: **observed**. Categories: presence, visual. Components: PD-home.

Preconditions: Reference initial snapshot, English visible copy, light palette, 390 × 1181; app capture not yet available

Steps:
1. Present product-details fixture.
2. Inspect PD-home against source screenshot and node measurements.

Expected results:
- Component exists with source node IDs 2:4395, 2:4396.
- At matching 390 × 1181 reference, root-local bounds are {"sourceKind": "derived", "method": "subtract root origin (745,650), no scaling", "x": 0, "y": 1151, "w": 390, "h": 30}; preserve exported arrangement, typography, colors and corner radii.

### UI-PD-035 — UI: Accessible controls and reading order

Source: **proposed**. Categories: accessibility. Components: PD-back, PD-favorite, PD-decrease, PD-increase, PD-size-500, PD-size-1000, PD-add-cart, PD-buy-now, PD-nutrition, PD-harvest, PD-delivery, PD-total.

Preconditions: Proposed accessibility policy pending; VoiceOver on

Steps:
1. Traverse top to bottom.
2. Activate each of the eight controls once with a mocked action recorder.

Expected results:
- Recommended: meaningful Back, Save product, Decrease quantity, Increase quantity, both pack options, Add to cart and Buy now labels; selected 500 g and quantity 1 announced.
- Exactly one matching control action per activation; no duplicate icon focus. Read nutrition values with units and basis, then harvest/storage/delivery and summary.
- Proposed invisible 44 pt targets must be disjoint for plus/minus; exported icon frames remain 14 × 14, Back 38 × 38, heart 22 × 22.

### UI-PD-036 — UI: Negative hit regions do not purchase

Source: **proposed**. Categories: validation. Components: PD-product-name, PD-price, PD-nutrition, PD-delivery, PD-add-cart, PD-buy-now.

Preconditions: Proposed hit-testing behavior pending; mock purchase recorder

Steps:
1. Tap headline, price, nutrition, delivery copy and gap between purchase buttons.

Expected results:
- Recommended: 0 cart/purchase requests and 0 navigations; each purchase button activates only its own disjoint target.

### UI-PD-037 — UI: Small viewport and large text remain usable

Source: **proposed**. Categories: responsive, accessibility. Components: PD-screen, PD-content, PD-purchase, PD-home, PD-product-name, PD-harvest, PD-nutrition, PD-sizes.

Preconditions: Proposed supported 320 × 568 and 430 × 932 viewports plus largest approved text setting pending

Steps:
1. Render each size with initial fixture.
2. Scroll through all sections and focus purchase actions.

Expected results:
- Recommended: no horizontal clipping or overlapped controls; all exact copy remains reachable and both purchase actions usable above system bottom area.
- Keep observed section order; whether footer stays visible awaits fixed/sticky/scroll decision. No unsupported screenshot is claimed an observed reference.

### UI-PD-038 — UI: Visible quantity and size update

Source: **proposed**. Categories: validation. Components: PD-increase, PD-decrease, PD-quantity, PD-size-500, PD-size-1000, PD-price, PD-total.

Preconditions: Arithmetic and retention proposals pending; quantity 1 at 500 g

Steps:
1. Tap plus once.
2. Select 1 kg.
3. Tap minus once.

Expected results:
- Recommended: quantity sequence 1→2→2→1; exactly one selected pack throughout.
- After size change show $9.00 / 1 kg and $18.00 summary, then $9.00 after decrement. No runtime values are approved by screenshot.

### UI-PD-039 — UI: Pending purchase and error recovery

Source: **proposed**. Categories: rapid-tap, errors. Components: PD-add-cart, PD-total.

Preconditions: Mock cart network pending then failure; proposal approval needed

Steps:
1. Tap Add to cart repeatedly while pending.
2. Fail request.
3. Retry once successfully.

Expected results:
- Recommended: one in-flight request; pending feedback blocks duplicate action, failure is readable and button returns usable.
- No cart increment on failure; exactly one increment on successful retry. Error/loading design is unresolved.

### UI-PD-040 — UI: No unapproved gallery or review navigation

Source: **unknown**. Categories: navigation. Components: PD-photo, PD-pagination, PD-farm, PD-rating.

Preconditions: Only reference snapshot; gesture/link policy absent

Steps:
1. Inspect image and indicators, farm and rating.
2. Compare flow documentation against raw evidence.

Expected results:
- Exactly one photo is supplied, indicators are one active pill and two inactive dots; no alternate photos/routes claimed.
- Swipe, dot taps, farm links and review destinations remain unknown and require decisions before runtime assertions.

## Access and verification limits

- Offline node tree and supplied screenshot inspected; no authenticated Figma/Jira calls performed.
- Individual asset/font files, prototype links, resource index and app source/capture not supplied.
- No workflow run/context manifest supplied; shared workflow state untouched.
- Tests are specifications, not executed iOS tests; no simulator/device capture, pixel diff or fidelity pass claimed.
- No remote writes or application/plugin/shared file modifications.

Evidence hashes:
- evaluations/tasks/product-details/design.json: `abeeda6ac6e01c16d121b56797d6fe64fa53648a2ee931ca68d5aeb03efa79df`
- evaluations/tasks/product-details/design.png: `64fbcbb479ab3e541f5f2c02a025ae368d7610940635c8a2d370b445c1786981`
