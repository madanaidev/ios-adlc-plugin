# ST-PD-001 — Heirloom tomato details

As a shopper, I can inspect heirloom tomatoes, size/quantity choices, nutrition, storage and delivery information before choosing a purchase action.

**Draft only.** No routing/API decisions or prototype connections were supplied. Visible affordances do not prove destinations. No Jira writes, app edits or tests executed.

## Scope and boundaries

- Reproduce supplied screen anatomy and fixture state
- Specify unresolved interactions and test proposals

Excluded: Unapproved checkout/payment/authentication/API behavior; Analytics; Additional themes/locales absent from evidence.

## Screen and source

390×1181 frame at (745,650), vertical hug-height stack, cream background. Status 50, navigation 58, product content 941, purchase 102, home 30. Product stack has 24 horizontal padding, 12 top, 24 bottom, 22 spacing.
Scroll/pinning/device scale and native safe-area implementation not exported.

Screenshot directly inspected. Cream backdrop; tomato photograph with organic overlay; green pagination marker, serif product/harvest headings, green nutrition card, outlined delivery card and white purchase footer. No app capture exists.

## Components

### PD-screen — Heirloom tomato details
Source nodes: 2:4311. Role: screen. Interactive: False.
Layout: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4311", "absoluteBox": {"x": 745, "y": 650, "w": 390, "h": 1181}, "autoLayout": {"mode": "VERTICAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FIXED", "sizingV": "HUG"}}], "derivedScreenRelativeBox": {"x": 0, "y": 0, "w": 390, "h": 1181}, "derivedNote": "Screen-relative coordinates subtract exported screen origin (745,650); no responsiveness inferred."}`
Appearance: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4311", "fills": [{"hex": "#faf8f1", "opacity": 1}]}]}`
Copy: (none)
Resources: `[]`
Accessibility: No accessibility metadata exported. Proposed: Logical reading order; combine related label/value text; decorative vectors excluded from focus where appropriate. Not observed implementation.

### PD-status — Status bar
Source nodes: 2:4312, 2:4313, 2:4314, 2:4777, 2:4778, 2:4780, 2:4781, 2:4783, 2:4784. Role: system chrome. Interactive: False.
Layout: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4312", "absoluteBox": {"x": 745, "y": 650, "w": 390, "h": 50}, "autoLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 24, "b": 0, "l": 24}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}}, {"nodeId": "2:4313", "absoluteBox": {"x": 769, "y": 666.5, "w": 30, "h": 17}, "autoLayout": {}}, {"nodeId": "2:4314", "absoluteBox": {"x": 1042, "y": 666.5, "w": 69, "h": 17}, "autoLayout": {"mode": "HORIZONTAL", "itemSpacing": 5, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}}, {"nodeId": "2:4777", "absoluteBox": {"x": 1042, "y": 666.5, "w": 17, "h": 17}, "autoLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4778", "absoluteBox": {"x": 1042, "y": 670.2280883789062, "w": 16.31999969482422, "h": 10.393799781799316}, "autoLayout": {}}, {"nodeId": "2:4780", "absoluteBox": {"x": 1064, "y": 666.5, "w": 17, "h": 17}, "autoLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4781", "absoluteBox": {"x": 1064.8499755859375, "y": 669.3355712890625, "w": 14.570448875427246, "h": 10.479022979736328}, "autoLayout": {}}, {"nodeId": "2:4783", "absoluteBox": {"x": 1086, "y": 666.5, "w": 25, "h": 17}, "autoLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4784", "absoluteBox": {"x": 1086, "y": 669.9000244140625, "w": 24.400089263916016, "h": 11.050000190734863}, "autoLayout": {}}], "derivedScreenRelativeBox": {"x": 0, "y": 0, "w": 390, "h": 50}, "derivedNote": "Screen-relative coordinates subtract exported screen origin (745,650); no responsiveness inferred."}`
Appearance: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4312"}, {"nodeId": "2:4313", "font": {"family": "Inter", "style": "Semi Bold", "size": 14, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"nodeId": "2:4314"}, {"nodeId": "2:4777"}, {"nodeId": "2:4778"}, {"nodeId": "2:4780"}, {"nodeId": "2:4781"}, {"nodeId": "2:4783"}, {"nodeId": "2:4784"}]}`
Copy: 9:41
Resources: `[{"nodeId": "2:4778", "asset": "assets/vector.svg", "variants": {}}, {"nodeId": "2:4781", "asset": "assets/vector-2.svg", "variants": {}}, {"nodeId": "2:4784", "asset": "assets/vector-4.svg", "variants": {}}]`
Accessibility: No accessibility metadata exported. Proposed: Logical reading order; combine related label/value text; decorative vectors excluded from focus where appropriate. Not observed implementation.

### PD-navigation — Navigation bar
Source nodes: 2:4318, 2:4321. Role: header. Interactive: False.
Layout: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4318", "absoluteBox": {"x": 745, "y": 700, "w": 390, "h": 58}, "autoLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 24, "b": 0, "l": 24}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}}, {"nodeId": "2:4321", "absoluteBox": {"x": 876.5, "y": 720, "w": 143, "h": 18}, "autoLayout": {}}], "derivedScreenRelativeBox": {"x": 0, "y": 50, "w": 390, "h": 58}, "derivedNote": "Screen-relative coordinates subtract exported screen origin (745,650); no responsiveness inferred.", "componentBoundary": "Groups source region and its internal layout wrappers; child controls remain independently specified and linked. Gallery wraps photograph/organic overlay/pagination; price row wraps price and independently specified quantity."}`
Appearance: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4318"}, {"nodeId": "2:4321", "font": {"family": "Inter", "style": "Semi Bold", "size": 15, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}]}`
Copy: Fresh from the farm
Resources: `[]`
Accessibility: No accessibility metadata exported. Proposed: Logical reading order; combine related label/value text; decorative vectors excluded from focus where appropriate. Not observed implementation.

### PD-back — Back action
Source nodes: 2:4319, 2:4786, 2:4787. Role: button. Interactive: True.
Layout: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4319", "absoluteBox": {"x": 769, "y": 710, "w": 38, "h": 38}, "autoLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4786", "absoluteBox": {"x": 778, "y": 719, "w": 20, "h": 20}, "autoLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4787", "absoluteBox": {"x": 782.166015625, "y": 723.166015625, "w": 11.668000221252441, "h": 11.668000221252441}, "autoLayout": {}}], "derivedScreenRelativeBox": {"x": 24, "y": 60, "w": 38, "h": 38}, "derivedNote": "Screen-relative coordinates subtract exported screen origin (745,650); no responsiveness inferred."}`
Appearance: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4319", "fills": [{"hex": "#ffffff", "opacity": 1}], "strokes": [{"hex": "#e1e4d8", "opacity": 1}], "strokeWeight": 1, "cornerRadius": 100}, {"nodeId": "2:4786"}, {"nodeId": "2:4787"}]}`
Copy: (none)
Resources: `[{"nodeId": "2:4787", "asset": "assets/vector-54.svg", "variants": {}}]`
Accessibility: No accessibility metadata exported. Proposed: Meaningful button label, button trait and minimum 44pt hit target; selected state for size options. Actual hit regions and labels need approval/verification.

### PD-favorite — heart
Source nodes: 2:4789, 2:4790. Role: button. Interactive: True.
Layout: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4789", "absoluteBox": {"x": 1089, "y": 718, "w": 22, "h": 22}, "autoLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4790", "absoluteBox": {"x": 1090.8326416015625, "y": 721.6519775390625, "w": 18.334800720214844, "h": 15.598000526428223}, "autoLayout": {}}], "derivedScreenRelativeBox": {"x": 344, "y": 68, "w": 22, "h": 22}, "derivedNote": "Screen-relative coordinates subtract exported screen origin (745,650); no responsiveness inferred."}`
Appearance: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4789"}, {"nodeId": "2:4790"}]}`
Copy: (none)
Resources: `[{"nodeId": "2:4790", "asset": "assets/vector-56.svg", "variants": {}}]`
Accessibility: No accessibility metadata exported. Proposed: Meaningful button label, button trait and minimum 44pt hit target; selected state for size options. Actual hit regions and labels need approval/verification.

### PD-content — Product content
Source nodes: 2:4323. Role: content stack. Interactive: False.
Layout: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4323", "absoluteBox": {"x": 745, "y": 758, "w": 390, "h": 941}, "autoLayout": {"mode": "VERTICAL", "itemSpacing": 22, "padding": {"t": 12, "r": 24, "b": 24, "l": 24}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}], "derivedScreenRelativeBox": {"x": 0, "y": 108, "w": 390, "h": 941}, "derivedNote": "Screen-relative coordinates subtract exported screen origin (745,650); no responsiveness inferred."}`
Appearance: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4323"}]}`
Copy: (none)
Resources: `[]`
Accessibility: No accessibility metadata exported. Proposed: Logical reading order; combine related label/value text; decorative vectors excluded from focus where appropriate. Not observed implementation.

### PD-hero — Product photograph
Source nodes: 2:4326, 2:4324, 2:4325. Role: image. Interactive: False.
Layout: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4326", "absoluteBox": {"x": 769, "y": 770, "w": 342, "h": 275}, "autoLayout": {"mode": "NONE", "sizingH": "FILL", "sizingV": "FIXED"}}, {"nodeId": "2:4324", "absoluteBox": {"x": 769, "y": 770, "w": 342, "h": 292}, "autoLayout": {"mode": "VERTICAL", "itemSpacing": 12, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}, {"nodeId": "2:4325", "absoluteBox": {"x": 769, "y": 770, "w": 342, "h": 275}, "autoLayout": {"mode": "VERTICAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}], "derivedScreenRelativeBox": {"x": 24, "y": 120, "w": 342, "h": 275}, "derivedNote": "Screen-relative coordinates subtract exported screen origin (745,650); no responsiveness inferred.", "componentBoundary": "Groups source region and its internal layout wrappers; child controls remain independently specified and linked. Gallery wraps photograph/organic overlay/pagination; price row wraps price and independently specified quantity."}`
Appearance: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4326", "cornerRadius": 12}, {"nodeId": "2:4324"}, {"nodeId": "2:4325"}]}`
Copy: (none)
Resources: `[{"nodeId": "2:4326", "asset": "assets/product-photograph-6@2x.png", "variants": {"2x": "assets/product-photograph-6@2x.png", "3x": "assets/product-photograph-6@3x.png"}}]`
Accessibility: No accessibility metadata exported. Proposed: Logical reading order; combine related label/value text; decorative vectors excluded from focus where appropriate. Not observed implementation.

### PD-organic — Organic badge
Source nodes: 2:4327, 2:4792, 2:4793, 2:4329. Role: badge. Interactive: False.
Layout: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4327", "absoluteBox": {"x": 783, "y": 784, "w": 120, "h": 27}, "autoLayout": {"mode": "HORIZONTAL", "itemSpacing": 5, "padding": {"t": 7, "r": 10, "b": 7, "l": 10}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}}, {"nodeId": "2:4792", "absoluteBox": {"x": 793, "y": 791, "w": 13, "h": 13}, "autoLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4793", "absoluteBox": {"x": 795.1671142578125, "y": 792.625, "w": 8.665800094604492, "h": 9.75}, "autoLayout": {}}, {"nodeId": "2:4329", "absoluteBox": {"x": 811, "y": 791.5, "w": 82, "h": 12}, "autoLayout": {}}], "derivedScreenRelativeBox": {"x": 38, "y": 134, "w": 120, "h": 27}, "derivedNote": "Screen-relative coordinates subtract exported screen origin (745,650); no responsiveness inferred."}`
Appearance: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4327", "fills": [{"hex": "#faf8f1", "opacity": 1}], "cornerRadius": 100}, {"nodeId": "2:4792"}, {"nodeId": "2:4793"}, {"nodeId": "2:4329", "font": {"family": "Inter", "style": "Semi Bold", "size": 10, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}]}`
Copy: Certified organic
Resources: `[{"nodeId": "2:4793", "asset": "assets/vector-58.svg", "variants": {}}]`
Accessibility: No accessibility metadata exported. Proposed: Logical reading order; combine related label/value text; decorative vectors excluded from focus where appropriate. Not observed implementation.

### PD-pagination — Gallery pagination
Source nodes: 2:4330, 2:4331, 2:4332, 2:4333. Role: page indicator. Interactive: False.
Layout: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4330", "absoluteBox": {"x": 769, "y": 1057, "w": 342, "h": 5}, "autoLayout": {"mode": "HORIZONTAL", "itemSpacing": 5, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}, {"nodeId": "2:4331", "absoluteBox": {"x": 920, "y": 1057, "w": 20, "h": 5}, "autoLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4332", "absoluteBox": {"x": 945, "y": 1057, "w": 5, "h": 5}, "autoLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4333", "absoluteBox": {"x": 955, "y": 1057, "w": 5, "h": 5}, "autoLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}], "derivedScreenRelativeBox": {"x": 24, "y": 407, "w": 342, "h": 5}, "derivedNote": "Screen-relative coordinates subtract exported screen origin (745,650); no responsiveness inferred."}`
Appearance: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4330"}, {"nodeId": "2:4331", "fills": [{"hex": "#315d3d", "opacity": 1}], "cornerRadius": 100}, {"nodeId": "2:4332", "fills": [{"hex": "#e1e4d8", "opacity": 1}]}, {"nodeId": "2:4333", "fills": [{"hex": "#e1e4d8", "opacity": 1}]}]}`
Copy: (none)
Resources: `[]`
Accessibility: No accessibility metadata exported. Proposed: Logical reading order; combine related label/value text; decorative vectors excluded from focus where appropriate. Not observed implementation.

### PD-introduction — Product introduction
Source nodes: 2:4334, 2:4335, 2:4336, 2:4337, 2:4338, 2:4339, 2:4795, 2:4796, 2:4341. Role: product identity. Interactive: False.
Layout: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4334", "absoluteBox": {"x": 769, "y": 1084, "w": 342, "h": 85}, "autoLayout": {"mode": "VERTICAL", "itemSpacing": 10, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}, {"nodeId": "2:4335", "absoluteBox": {"x": 769, "y": 1084, "w": 178, "h": 12}, "autoLayout": {}}, {"nodeId": "2:4336", "absoluteBox": {"x": 769, "y": 1106, "w": 342, "h": 38}, "autoLayout": {}}, {"nodeId": "2:4337", "absoluteBox": {"x": 769, "y": 1154, "w": 342, "h": 15}, "autoLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "HUG"}}, {"nodeId": "2:4338", "absoluteBox": {"x": 769, "y": 1154, "w": 170, "h": 15}, "autoLayout": {}}, {"nodeId": "2:4339", "absoluteBox": {"x": 1052, "y": 1155, "w": 59, "h": 13}, "autoLayout": {"mode": "HORIZONTAL", "itemSpacing": 4, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}}, {"nodeId": "2:4795", "absoluteBox": {"x": 1052, "y": 1155, "w": 13, "h": 13}, "autoLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4796", "absoluteBox": {"x": 1053.0828857421875, "y": 1156.0828857421875, "w": 10.834310531616211, "h": 10.330702781677246}, "autoLayout": {}}, {"nodeId": "2:4341", "absoluteBox": {"x": 1069, "y": 1155, "w": 42, "h": 13}, "autoLayout": {}}], "derivedScreenRelativeBox": {"x": 24, "y": 434, "w": 342, "h": 85}, "derivedNote": "Screen-relative coordinates subtract exported screen origin (745,650); no responsiveness inferred."}`
Appearance: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4334"}, {"nodeId": "2:4335", "font": {"family": "Inter", "style": "Semi Bold", "size": 10, "weight": 600, "lineHeight": "auto", "letterSpacing": 1.600000023841858, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}, {"nodeId": "2:4336", "font": {"family": "Lora", "style": "Regular", "size": 30, "weight": 400, "lineHeight": "auto", "letterSpacing": -1, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"nodeId": "2:4337"}, {"nodeId": "2:4338", "font": {"family": "Inter", "style": "Regular", "size": 12, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}, {"nodeId": "2:4339"}, {"nodeId": "2:4795"}, {"nodeId": "2:4796"}, {"nodeId": "2:4341", "font": {"family": "", "style": "", "size": 11, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}}]}`
Copy: VEGETABLES · SEASONAL FAVORITE | Heirloom tomatoes | Willow Creek Farm · California | 4.9 (48)
Resources: `[{"nodeId": "2:4796", "asset": "assets/vector-60.svg", "variants": {}}]`
Accessibility: No accessibility metadata exported. Proposed: Logical reading order; combine related label/value text; decorative vectors excluded from focus where appropriate. Not observed implementation.

### PD-price — Price
Source nodes: 2:4343, 2:4344, 2:4345, 2:4342. Role: price. Interactive: False.
Layout: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4343", "absoluteBox": {"x": 769, "y": 1191, "w": 128, "h": 34}, "autoLayout": {"mode": "HORIZONTAL", "itemSpacing": 6, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "BASELINE", "sizingH": "HUG", "sizingV": "HUG"}}, {"nodeId": "2:4344", "absoluteBox": {"x": 769, "y": 1191, "w": 81, "h": 34}, "autoLayout": {}}, {"nodeId": "2:4345", "absoluteBox": {"x": 856, "y": 1206, "w": 41, "h": 15}, "autoLayout": {}}, {"nodeId": "2:4342", "absoluteBox": {"x": 769, "y": 1191, "w": 342, "h": 34}, "autoLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "HUG"}}], "derivedScreenRelativeBox": {"x": 24, "y": 541, "w": 128, "h": 34}, "derivedNote": "Screen-relative coordinates subtract exported screen origin (745,650); no responsiveness inferred.", "componentBoundary": "Groups source region and its internal layout wrappers; child controls remain independently specified and linked. Gallery wraps photograph/organic overlay/pagination; price row wraps price and independently specified quantity."}`
Appearance: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4343"}, {"nodeId": "2:4344", "font": {"family": "Inter", "style": "Semi Bold", "size": 28, "weight": 600, "lineHeight": "auto", "letterSpacing": -1, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}, {"nodeId": "2:4345", "font": {"family": "Inter", "style": "Regular", "size": 12, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}, {"nodeId": "2:4342"}]}`
Copy: $4.50 | / 500 g
Resources: `[]`
Accessibility: No accessibility metadata exported. Proposed: Logical reading order; combine related label/value text; decorative vectors excluded from focus where appropriate. Not observed implementation.

### PD-quantity — Quantity stepper
Source nodes: 2:4346, 2:4348. Role: stepper. Interactive: False.
Layout: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4346", "absoluteBox": {"x": 1030, "y": 1191, "w": 81, "h": 34}, "autoLayout": {"mode": "HORIZONTAL", "itemSpacing": 14, "padding": {"t": 0, "r": 9, "b": 0, "l": 9}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "FIXED"}}, {"nodeId": "2:4348", "absoluteBox": {"x": 1067, "y": 1200, "w": 7, "h": 16}, "autoLayout": {}}], "derivedScreenRelativeBox": {"x": 285, "y": 541, "w": 81, "h": 34}, "derivedNote": "Screen-relative coordinates subtract exported screen origin (745,650); no responsiveness inferred.", "componentBoundary": "Groups source region and its internal layout wrappers; child controls remain independently specified and linked. Gallery wraps photograph/organic overlay/pagination; price row wraps price and independently specified quantity."}`
Appearance: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4346", "strokes": [{"hex": "#e1e4d8", "opacity": 1}], "strokeWeight": 1, "cornerRadius": 8}, {"nodeId": "2:4348", "font": {"family": "Inter", "style": "Semi Bold", "size": 13, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}]}`
Copy: 1
Resources: `[]`
Accessibility: No accessibility metadata exported. Proposed: Logical reading order; combine related label/value text; decorative vectors excluded from focus where appropriate. Not observed implementation.

### PD-minus — minus
Source nodes: 2:4798, 2:4799. Role: button. Interactive: True.
Layout: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4798", "absoluteBox": {"x": 1039, "y": 1201, "w": 14, "h": 14}, "autoLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4799", "absoluteBox": {"x": 1041.916259765625, "y": 1208, "w": 8.167600631713867, "h": 0}, "autoLayout": {}}], "derivedScreenRelativeBox": {"x": 294, "y": 551, "w": 14, "h": 14}, "derivedNote": "Screen-relative coordinates subtract exported screen origin (745,650); no responsiveness inferred."}`
Appearance: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4798"}, {"nodeId": "2:4799"}]}`
Copy: (none)
Resources: `[{"nodeId": "2:4799", "asset": "assets/vector-14.svg", "variants": {}}]`
Accessibility: No accessibility metadata exported. Proposed: Meaningful button label, button trait and minimum 44pt hit target; selected state for size options. Actual hit regions and labels need approval/verification.

### PD-plus — plus
Source nodes: 2:4801, 2:4802. Role: button. Interactive: True.
Layout: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4801", "absoluteBox": {"x": 1088, "y": 1201, "w": 14, "h": 14}, "autoLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4802", "absoluteBox": {"x": 1090.916259765625, "y": 1203.916259765625, "w": 8.167600631713867, "h": 8.167600631713867}, "autoLayout": {}}], "derivedScreenRelativeBox": {"x": 343, "y": 551, "w": 14, "h": 14}, "derivedNote": "Screen-relative coordinates subtract exported screen origin (745,650); no responsiveness inferred."}`
Appearance: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4801"}, {"nodeId": "2:4802"}]}`
Copy: (none)
Resources: `[{"nodeId": "2:4802", "asset": "assets/vector-16.svg", "variants": {}}]`
Accessibility: No accessibility metadata exported. Proposed: Meaningful button label, button trait and minimum 44pt hit target; selected state for size options. Actual hit regions and labels need approval/verification.

### PD-sizes — Pack size
Source nodes: 2:4350, 2:4351, 2:4352. Role: size selection group. Interactive: False.
Layout: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4350", "absoluteBox": {"x": 769, "y": 1247, "w": 342, "h": 69}, "autoLayout": {"mode": "VERTICAL", "itemSpacing": 10, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}, {"nodeId": "2:4351", "absoluteBox": {"x": 769, "y": 1247, "w": 100, "h": 15}, "autoLayout": {}}, {"nodeId": "2:4352", "absoluteBox": {"x": 769, "y": 1272, "w": 342, "h": 44}, "autoLayout": {"mode": "HORIZONTAL", "itemSpacing": 10, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}], "derivedScreenRelativeBox": {"x": 24, "y": 597, "w": 342, "h": 69}, "derivedNote": "Screen-relative coordinates subtract exported screen origin (745,650); no responsiveness inferred.", "componentBoundary": "Groups source region and its internal layout wrappers; child controls remain independently specified and linked. Gallery wraps photograph/organic overlay/pagination; price row wraps price and independently specified quantity."}`
Appearance: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4350"}, {"nodeId": "2:4351", "font": {"family": "Inter", "style": "Semi Bold", "size": 12, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"nodeId": "2:4352"}]}`
Copy: Choose your size
Resources: `[]`
Accessibility: No accessibility metadata exported. Proposed: Logical reading order; combine related label/value text; decorative vectors excluded from focus where appropriate. Not observed implementation.

### PD-size500 — Selected size
Source nodes: 2:4353, 2:4354, 2:4804, 2:4805. Role: option. Interactive: True.
Layout: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4353", "absoluteBox": {"x": 769, "y": 1272, "w": 166, "h": 44}, "autoLayout": {"mode": "HORIZONTAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}}, {"nodeId": "2:4354", "absoluteBox": {"x": 798.5, "y": 1286, "w": 85, "h": 16}, "autoLayout": {}}, {"nodeId": "2:4804", "absoluteBox": {"x": 891.5, "y": 1287, "w": 14, "h": 14}, "autoLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4805", "absoluteBox": {"x": 893.8338012695312, "y": 1290.5, "w": 9.332399368286133, "h": 6.416199684143066}, "autoLayout": {}}], "derivedScreenRelativeBox": {"x": 24, "y": 622, "w": 166, "h": 44}, "derivedNote": "Screen-relative coordinates subtract exported screen origin (745,650); no responsiveness inferred."}`
Appearance: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4353", "fills": [{"hex": "#e9eedf", "opacity": 1}], "strokes": [{"hex": "#315d3d", "opacity": 1}], "strokeWeight": 1, "cornerRadius": 12}, {"nodeId": "2:4354", "font": {"family": "Inter", "style": "Semi Bold", "size": 13, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}, {"nodeId": "2:4804"}, {"nodeId": "2:4805"}]}`
Copy: 500 g · $4.50
Resources: `[{"nodeId": "2:4805", "asset": "assets/vector-66.svg", "variants": {}}]`
Accessibility: No accessibility metadata exported. Proposed: Meaningful button label, button trait and minimum 44pt hit target; selected state for size options. Actual hit regions and labels need approval/verification.

### PD-size1000 — Size option
Source nodes: 2:4356, 2:4357. Role: option. Interactive: True.
Layout: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4356", "absoluteBox": {"x": 945, "y": 1272, "w": 166, "h": 44}, "autoLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}}, {"nodeId": "2:4357", "absoluteBox": {"x": 992.5, "y": 1286, "w": 71, "h": 16}, "autoLayout": {}}], "derivedScreenRelativeBox": {"x": 200, "y": 622, "w": 166, "h": 44}, "derivedNote": "Screen-relative coordinates subtract exported screen origin (745,650); no responsiveness inferred."}`
Appearance: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4356", "strokes": [{"hex": "#e1e4d8", "opacity": 1}], "strokeWeight": 1, "cornerRadius": 12}, {"nodeId": "2:4357", "font": {"family": "Inter", "style": "Regular", "size": 13, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}]}`
Copy: 1 kg · $9.00
Resources: `[]`
Accessibility: No accessibility metadata exported. Proposed: Meaningful button label, button trait and minimum 44pt hit target; selected state for size options. Actual hit regions and labels need approval/verification.

### PD-nutrition — Nutrition information
Source nodes: 2:4358, 2:4359, 2:4360, 2:4361, 2:4362, 2:4363, 2:4364, 2:4365, 2:4366, 2:4367, 2:4368, 2:4369, 2:4370, 2:4371, 2:4372, 2:4373, 2:4374. Role: nutrition card. Interactive: False.
Layout: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4358", "absoluteBox": {"x": 769, "y": 1338, "w": 342, "h": 105}, "autoLayout": {"mode": "VERTICAL", "itemSpacing": 16, "padding": {"t": 16, "r": 16, "b": 16, "l": 16}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}, {"nodeId": "2:4359", "absoluteBox": {"x": 785, "y": 1354, "w": 310, "h": 16}, "autoLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}, {"nodeId": "2:4360", "absoluteBox": {"x": 785, "y": 1354, "w": 187, "h": 16}, "autoLayout": {}}, {"nodeId": "2:4361", "absoluteBox": {"x": 1050, "y": 1354, "w": 45, "h": 12}, "autoLayout": {}}, {"nodeId": "2:4362", "absoluteBox": {"x": 785, "y": 1386, "w": 310, "h": 41}, "autoLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}, {"nodeId": "2:4363", "absoluteBox": {"x": 785, "y": 1386, "w": 23, "h": 41}, "autoLayout": {"mode": "VERTICAL", "itemSpacing": 5, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}}, {"nodeId": "2:4364", "absoluteBox": {"x": 785, "y": 1386, "w": 23, "h": 24}, "autoLayout": {}}, {"nodeId": "2:4365", "absoluteBox": {"x": 787, "y": 1415, "w": 19, "h": 12}, "autoLayout": {}}, {"nodeId": "2:4366", "absoluteBox": {"x": 854.6666870117188, "y": 1386, "w": 49, "h": 41}, "autoLayout": {"mode": "VERTICAL", "itemSpacing": 5, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}}, {"nodeId": "2:4367", "absoluteBox": {"x": 854.6666870117188, "y": 1386, "w": 49, "h": 24}, "autoLayout": {}}, {"nodeId": "2:4368", "absoluteBox": {"x": 862.1666870117188, "y": 1415, "w": 34, "h": 12}, "autoLayout": {}}, {"nodeId": "2:4369", "absoluteBox": {"x": 950.3333740234375, "y": 1386, "w": 49, "h": 41}, "autoLayout": {"mode": "VERTICAL", "itemSpacing": 5, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}}, {"nodeId": "2:4370", "absoluteBox": {"x": 950.3333740234375, "y": 1386, "w": 49, "h": 24}, "autoLayout": {}}, {"nodeId": "2:4371", "absoluteBox": {"x": 960.3333740234375, "y": 1415, "w": 29, "h": 12}, "autoLayout": {}}, {"nodeId": "2:4372", "absoluteBox": {"x": 1046, "y": 1386, "w": 49, "h": 41}, "autoLayout": {"mode": "VERTICAL", "itemSpacing": 5, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}}, {"nodeId": "2:4373", "absoluteBox": {"x": 1046, "y": 1386, "w": 49, "h": 24}, "autoLayout": {}}, {"nodeId": "2:4374", "absoluteBox": {"x": 1062.5, "y": 1415, "w": 16, "h": 12}, "autoLayout": {}}], "derivedScreenRelativeBox": {"x": 24, "y": 688, "w": 342, "h": 105}, "derivedNote": "Screen-relative coordinates subtract exported screen origin (745,650); no responsiveness inferred."}`
Appearance: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4358", "fills": [{"hex": "#e9eedf", "opacity": 1}], "cornerRadius": 18}, {"nodeId": "2:4359"}, {"nodeId": "2:4360", "font": {"family": "Inter", "style": "Semi Bold", "size": 13, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"nodeId": "2:4361", "font": {"family": "Inter", "style": "Regular", "size": 10, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}, {"nodeId": "2:4362"}, {"nodeId": "2:4363"}, {"nodeId": "2:4364", "font": {"family": "Inter", "style": "Semi Bold", "size": 20, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}, {"nodeId": "2:4365", "font": {"family": "Inter", "style": "Regular", "size": 10, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}, {"nodeId": "2:4366"}, {"nodeId": "2:4367", "font": {"family": "Inter", "style": "Semi Bold", "size": 20, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}, {"nodeId": "2:4368", "font": {"family": "Inter", "style": "Regular", "size": 10, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}, {"nodeId": "2:4369"}, {"nodeId": "2:4370", "font": {"family": "Inter", "style": "Semi Bold", "size": 20, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}, {"nodeId": "2:4371", "font": {"family": "Inter", "style": "Regular", "size": 10, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}, {"nodeId": "2:4372"}, {"nodeId": "2:4373", "font": {"family": "Inter", "style": "Semi Bold", "size": 20, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}, {"nodeId": "2:4374", "font": {"family": "Inter", "style": "Regular", "size": 10, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}]}`
Copy: A little goodness in every bite | per 100 g | 18 | kcal | 0.9 g | Protein | 3.9 g | Carbs | 0.2 g | Fat
Resources: `[]`
Accessibility: No accessibility metadata exported. Proposed: Logical reading order; combine related label/value text; decorative vectors excluded from focus where appropriate. Not observed implementation.

### PD-harvest — About the harvest
Source nodes: 2:4375, 2:4376, 2:4377, 2:4378, 2:4807, 2:4808, 2:4380. Role: description and storage. Interactive: False.
Layout: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4375", "absoluteBox": {"x": 769, "y": 1465, "w": 342, "h": 127}, "autoLayout": {"mode": "VERTICAL", "itemSpacing": 10, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}, {"nodeId": "2:4376", "absoluteBox": {"x": 769, "y": 1465, "w": 312, "h": 28}, "autoLayout": {}}, {"nodeId": "2:4377", "absoluteBox": {"x": 769, "y": 1503, "w": 342, "h": 63}, "autoLayout": {}}, {"nodeId": "2:4378", "absoluteBox": {"x": 769, "y": 1576, "w": 342, "h": 16}, "autoLayout": {"mode": "HORIZONTAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "HUG"}}, {"nodeId": "2:4807", "absoluteBox": {"x": 769, "y": 1576, "w": 16, "h": 16}, "autoLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4808", "absoluteBox": {"x": 770.3328247070312, "y": 1577.332763671875, "w": 12.66719913482666, "h": 12.66719913482666}, "autoLayout": {}}, {"nodeId": "2:4380", "absoluteBox": {"x": 793, "y": 1577.5, "w": 318, "h": 13}, "autoLayout": {}}], "derivedScreenRelativeBox": {"x": 24, "y": 815, "w": 342, "h": 127}, "derivedNote": "Screen-relative coordinates subtract exported screen origin (745,650); no responsiveness inferred."}`
Appearance: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4375"}, {"nodeId": "2:4376", "font": {"family": "Lora", "style": "Regular", "size": 22, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"nodeId": "2:4377", "font": {"family": "Inter", "style": "Regular", "size": 13, "weight": 400, "lineHeight": 21.449999690055847, "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}, {"nodeId": "2:4378"}, {"nodeId": "2:4807"}, {"nodeId": "2:4808"}, {"nodeId": "2:4380", "font": {"family": "Inter", "style": "Regular", "size": 11, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}]}`
Copy: Sun-ripened. Full of character. | Sweet, juicy heirlooms grown in living soil at Willow Creek Farm. Hand-picked at peak ripeness. Lovely in salads, on toast, or just with a pinch of sea salt. | Store at room temperature. Enjoy within 5 days.
Resources: `[{"nodeId": "2:4808", "asset": "assets/vector-68.svg", "variants": {}}]`
Accessibility: No accessibility metadata exported. Proposed: Logical reading order; combine related label/value text; decorative vectors excluded from focus where appropriate. Not observed implementation.

### PD-delivery — Delivery promise
Source nodes: 2:4381, 2:4810, 2:4811, 2:4383, 2:4384, 2:4385. Role: delivery card. Interactive: False.
Layout: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4381", "absoluteBox": {"x": 769, "y": 1614, "w": 342, "h": 61}, "autoLayout": {"mode": "HORIZONTAL", "itemSpacing": 12, "padding": {"t": 14, "r": 14, "b": 14, "l": 14}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "HUG"}}, {"nodeId": "2:4810", "absoluteBox": {"x": 783, "y": 1632.5, "w": 24, "h": 24}, "autoLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4811", "absoluteBox": {"x": 784.9992065429688, "y": 1636.5008544921875, "w": 20.00160026550293, "h": 15.99839973449707}, "autoLayout": {}}, {"nodeId": "2:4383", "absoluteBox": {"x": 819, "y": 1628, "w": 206, "h": 33}, "autoLayout": {"mode": "VERTICAL", "itemSpacing": 5, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "HUG", "sizingV": "HUG"}}, {"nodeId": "2:4384", "absoluteBox": {"x": 819, "y": 1628, "w": 206, "h": 15}, "autoLayout": {}}, {"nodeId": "2:4385", "absoluteBox": {"x": 819, "y": 1648, "w": 191, "h": 13}, "autoLayout": {}}], "derivedScreenRelativeBox": {"x": 24, "y": 964, "w": 342, "h": 61}, "derivedNote": "Screen-relative coordinates subtract exported screen origin (745,650); no responsiveness inferred."}`
Appearance: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4381", "strokes": [{"hex": "#e1e4d8", "opacity": 1}], "strokeWeight": 1, "cornerRadius": 12}, {"nodeId": "2:4810"}, {"nodeId": "2:4811"}, {"nodeId": "2:4383"}, {"nodeId": "2:4384", "font": {"family": "Inter", "style": "Semi Bold", "size": 12, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"nodeId": "2:4385", "font": {"family": "Inter", "style": "Regular", "size": 11, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}]}`
Copy: At your door tomorrow, 9 am–12 pm | $3.50 delivery · Free on orders $35+
Resources: `[{"nodeId": "2:4811", "asset": "assets/vector-70.svg", "variants": {}}]`
Accessibility: No accessibility metadata exported. Proposed: Logical reading order; combine related label/value text; decorative vectors excluded from focus where appropriate. Not observed implementation.

### PD-purchase — Purchase actions
Source nodes: 2:4386, 2:4387. Role: purchase footer. Interactive: False.
Layout: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4386", "absoluteBox": {"x": 745, "y": 1699, "w": 390, "h": 102}, "autoLayout": {"mode": "VERTICAL", "itemSpacing": 12, "padding": {"t": 18, "r": 24, "b": 8, "l": 24}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}, {"nodeId": "2:4387", "absoluteBox": {"x": 769, "y": 1717, "w": 342, "h": 52}, "autoLayout": {"mode": "HORIZONTAL", "itemSpacing": 12, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}], "derivedScreenRelativeBox": {"x": 0, "y": 1049, "w": 390, "h": 102}, "derivedNote": "Screen-relative coordinates subtract exported screen origin (745,650); no responsiveness inferred.", "componentBoundary": "Groups source region and its internal layout wrappers; child controls remain independently specified and linked. Gallery wraps photograph/organic overlay/pagination; price row wraps price and independently specified quantity."}`
Appearance: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4386", "fills": [{"hex": "#ffffff", "opacity": 1}], "strokes": [{"hex": "#e1e4d8", "opacity": 1}]}, {"nodeId": "2:4387"}]}`
Copy: (none)
Resources: `[]`
Accessibility: No accessibility metadata exported. Proposed: Logical reading order; combine related label/value text; decorative vectors excluded from focus where appropriate. Not observed implementation.

### PD-cart — Button
Source nodes: 2:4388, 2:4813, 2:4814, 2:4390. Role: button. Interactive: True.
Layout: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4388", "absoluteBox": {"x": 769, "y": 1717, "w": 166, "h": 52}, "autoLayout": {"mode": "HORIZONTAL", "itemSpacing": 9, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}}, {"nodeId": "2:4813", "absoluteBox": {"x": 800.5, "y": 1734, "w": 18, "h": 18}, "autoLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4814", "absoluteBox": {"x": 801.9993896484375, "y": 1737.0006103515625, "w": 15.001199722290039, "h": 12.000598907470703}, "autoLayout": {}}, {"nodeId": "2:4390", "absoluteBox": {"x": 827.5, "y": 1734.5, "w": 76, "h": 17}, "autoLayout": {}}], "derivedScreenRelativeBox": {"x": 24, "y": 1067, "w": 166, "h": 52}, "derivedNote": "Screen-relative coordinates subtract exported screen origin (745,650); no responsiveness inferred."}`
Appearance: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4388", "fills": [{"hex": "#faf8f1", "opacity": 1}], "strokes": [{"hex": "#315d3d", "opacity": 1}], "strokeWeight": 1, "cornerRadius": 12}, {"nodeId": "2:4813"}, {"nodeId": "2:4814"}, {"nodeId": "2:4390", "font": {"family": "Inter", "style": "Semi Bold", "size": 14, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}]}`
Copy: Add to cart
Resources: `[{"nodeId": "2:4814", "asset": "assets/vector-72.svg", "variants": {}}]`
Accessibility: No accessibility metadata exported. Proposed: Meaningful button label, button trait and minimum 44pt hit target; selected state for size options. Actual hit regions and labels need approval/verification.

### PD-buy — Button
Source nodes: 2:4391, 2:4392, 2:4816, 2:4817. Role: button. Interactive: True.
Layout: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4391", "absoluteBox": {"x": 947, "y": 1717, "w": 164, "h": 52}, "autoLayout": {"mode": "HORIZONTAL", "itemSpacing": 9, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}}, {"nodeId": "2:4392", "absoluteBox": {"x": 986.5, "y": 1734.5, "w": 58, "h": 17}, "autoLayout": {}}, {"nodeId": "2:4816", "absoluteBox": {"x": 1053.5, "y": 1734, "w": 18, "h": 18}, "autoLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4817", "absoluteBox": {"x": 1057.2493896484375, "y": 1737.7493896484375, "w": 10.501199722290039, "h": 10.501199722290039}, "autoLayout": {}}], "derivedScreenRelativeBox": {"x": 202, "y": 1067, "w": 164, "h": 52}, "derivedNote": "Screen-relative coordinates subtract exported screen origin (745,650); no responsiveness inferred."}`
Appearance: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4391", "fills": [{"hex": "#315d3d", "opacity": 1}], "strokes": [{"hex": "#315d3d", "opacity": 1}], "strokeWeight": 0, "cornerRadius": 12}, {"nodeId": "2:4392", "font": {"family": "Inter", "style": "Semi Bold", "size": 14, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#faf8f1", "opacity": 1}}, {"nodeId": "2:4816"}, {"nodeId": "2:4817"}]}`
Copy: Buy now
Resources: `[{"nodeId": "2:4817", "asset": "assets/vector-36.svg", "variants": {}}]`
Accessibility: No accessibility metadata exported. Proposed: Meaningful button label, button trait and minimum 44pt hit target; selected state for size options. Actual hit regions and labels need approval/verification.

### PD-total — Total
Source nodes: 2:4394. Role: summary. Interactive: False.
Layout: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4394", "absoluteBox": {"x": 769, "y": 1781, "w": 342, "h": 12}, "autoLayout": {}}], "derivedScreenRelativeBox": {"x": 24, "y": 1131, "w": 342, "h": 12}, "derivedNote": "Screen-relative coordinates subtract exported screen origin (745,650); no responsiveness inferred."}`
Appearance: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4394", "font": {"family": "Inter", "style": "Regular", "size": 10, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "CENTER"}, "color": {"hex": "#7a8173", "opacity": 1}}]}`
Copy: 1 pack · 500 g · $4.50
Resources: `[]`
Accessibility: No accessibility metadata exported. Proposed: Logical reading order; combine related label/value text; decorative vectors excluded from focus where appropriate. Not observed implementation.

### PD-home — Home indicator
Source nodes: 2:4395, 2:4396. Role: system chrome. Interactive: False.
Layout: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4395", "absoluteBox": {"x": 745, "y": 1801, "w": 390, "h": 30}, "autoLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 8, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "MAX", "sizingH": "FILL", "sizingV": "FIXED"}}, {"nodeId": "2:4396", "absoluteBox": {"x": 877, "y": 1819, "w": 126, "h": 4}, "autoLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}], "derivedScreenRelativeBox": {"x": 0, "y": 1151, "w": 390, "h": 30}, "derivedNote": "Screen-relative coordinates subtract exported screen origin (745,650); no responsiveness inferred."}`
Appearance: `{"sourceKind": "observed", "nodes": [{"nodeId": "2:4395"}, {"nodeId": "2:4396", "fills": [{"hex": "#263c2d", "opacity": 1}], "cornerRadius": 100}]}`
Copy: (none)
Resources: `[]`
Accessibility: No accessibility metadata exported. Proposed: Logical reading order; combine related label/value text; decorative vectors excluded from focus where appropriate. Not observed implementation.

## Acceptance criteria (draft)

AC-PD-001: Given the reference fixture, when PD-screen is rendered, then its listed exact copy, source geometry, appearance and asset references match the supplied evidence. Source: 2:4311. UI case: UI-PD-SCREEN.

AC-PD-002: Given the reference fixture, when PD-status is rendered, then its listed exact copy, source geometry, appearance and asset references match the supplied evidence. Source: 2:4312, 2:4313, 2:4314, 2:4777, 2:4778, 2:4780, 2:4781, 2:4783, 2:4784. UI case: UI-PD-STATUS.

AC-PD-003: Given the reference fixture, when PD-navigation is rendered, then its listed exact copy, source geometry, appearance and asset references match the supplied evidence. Source: 2:4318. UI case: UI-PD-NAVIGATION.

AC-PD-004: Given the reference fixture, when PD-back is rendered, then its listed exact copy, source geometry, appearance and asset references match the supplied evidence. Source: 2:4319, 2:4786, 2:4787. UI case: UI-PD-BACK.

AC-PD-005: Given the reference fixture, when PD-favorite is rendered, then its listed exact copy, source geometry, appearance and asset references match the supplied evidence. Source: 2:4789, 2:4790. UI case: UI-PD-FAVORITE.

AC-PD-006: Given the reference fixture, when PD-content is rendered, then its listed exact copy, source geometry, appearance and asset references match the supplied evidence. Source: 2:4323. UI case: UI-PD-CONTENT.

AC-PD-007: Given the reference fixture, when PD-hero is rendered, then its listed exact copy, source geometry, appearance and asset references match the supplied evidence. Source: 2:4326. UI case: UI-PD-HERO.

AC-PD-008: Given the reference fixture, when PD-organic is rendered, then its listed exact copy, source geometry, appearance and asset references match the supplied evidence. Source: 2:4327, 2:4792, 2:4793, 2:4329. UI case: UI-PD-ORGANIC.

AC-PD-009: Given the reference fixture, when PD-pagination is rendered, then its listed exact copy, source geometry, appearance and asset references match the supplied evidence. Source: 2:4330, 2:4331, 2:4332, 2:4333. UI case: UI-PD-PAGINATION.

AC-PD-010: Given the reference fixture, when PD-introduction is rendered, then its listed exact copy, source geometry, appearance and asset references match the supplied evidence. Source: 2:4334, 2:4335, 2:4336, 2:4337, 2:4338, 2:4339, 2:4795, 2:4796, 2:4341. UI case: UI-PD-INTRODUCTION.

AC-PD-011: Given the reference fixture, when PD-price is rendered, then its listed exact copy, source geometry, appearance and asset references match the supplied evidence. Source: 2:4343, 2:4344, 2:4345. UI case: UI-PD-PRICE.

AC-PD-012: Given the reference fixture, when PD-quantity is rendered, then its listed exact copy, source geometry, appearance and asset references match the supplied evidence. Source: 2:4346. UI case: UI-PD-QUANTITY.

AC-PD-013: Given the reference fixture, when PD-minus is rendered, then its listed exact copy, source geometry, appearance and asset references match the supplied evidence. Source: 2:4798, 2:4799. UI case: UI-PD-MINUS.

AC-PD-014: Given the reference fixture, when PD-plus is rendered, then its listed exact copy, source geometry, appearance and asset references match the supplied evidence. Source: 2:4801, 2:4802. UI case: UI-PD-PLUS.

AC-PD-015: Given the reference fixture, when PD-sizes is rendered, then its listed exact copy, source geometry, appearance and asset references match the supplied evidence. Source: 2:4350. UI case: UI-PD-SIZES.

AC-PD-016: Given the reference fixture, when PD-size500 is rendered, then its listed exact copy, source geometry, appearance and asset references match the supplied evidence. Source: 2:4353, 2:4354, 2:4804, 2:4805. UI case: UI-PD-SIZE500.

AC-PD-017: Given the reference fixture, when PD-size1000 is rendered, then its listed exact copy, source geometry, appearance and asset references match the supplied evidence. Source: 2:4356, 2:4357. UI case: UI-PD-SIZE1000.

AC-PD-018: Given the reference fixture, when PD-nutrition is rendered, then its listed exact copy, source geometry, appearance and asset references match the supplied evidence. Source: 2:4358, 2:4359, 2:4360, 2:4361, 2:4362, 2:4363, 2:4364, 2:4365, 2:4366, 2:4367, 2:4368, 2:4369, 2:4370, 2:4371, 2:4372, 2:4373, 2:4374. UI case: UI-PD-NUTRITION.

AC-PD-019: Given the reference fixture, when PD-harvest is rendered, then its listed exact copy, source geometry, appearance and asset references match the supplied evidence. Source: 2:4375, 2:4376, 2:4377, 2:4378, 2:4807, 2:4808, 2:4380. UI case: UI-PD-HARVEST.

AC-PD-020: Given the reference fixture, when PD-delivery is rendered, then its listed exact copy, source geometry, appearance and asset references match the supplied evidence. Source: 2:4381, 2:4810, 2:4811, 2:4383, 2:4384, 2:4385. UI case: UI-PD-DELIVERY.

AC-PD-021: Given the reference fixture, when PD-purchase is rendered, then its listed exact copy, source geometry, appearance and asset references match the supplied evidence. Source: 2:4386. UI case: UI-PD-PURCHASE.

AC-PD-022: Given the reference fixture, when PD-cart is rendered, then its listed exact copy, source geometry, appearance and asset references match the supplied evidence. Source: 2:4388, 2:4813, 2:4814, 2:4390. UI case: UI-PD-CART.

AC-PD-023: Given the reference fixture, when PD-buy is rendered, then its listed exact copy, source geometry, appearance and asset references match the supplied evidence. Source: 2:4391, 2:4392, 2:4816, 2:4817. UI case: UI-PD-BUY.

AC-PD-024: Given the reference fixture, when PD-total is rendered, then its listed exact copy, source geometry, appearance and asset references match the supplied evidence. Source: 2:4394. UI case: UI-PD-TOTAL.

AC-PD-025: Given the reference fixture, when PD-home is rendered, then its listed exact copy, source geometry, appearance and asset references match the supplied evidence. Source: 2:4395, 2:4396. UI case: UI-PD-HOME.

## Flows

- Tap PD-back (Back action) → **unknown**; sourceKind unknown. Guard and back behavior unknown. Evidence: 2:4319; design.png: visible affordance only; no prototype connection, routing, state or API contract supplied.

- Tap PD-buy (Button) → **unknown**; sourceKind unknown. Guard and back behavior unknown. Evidence: 2:4391; design.png: visible affordance only; no prototype connection, routing, state or API contract supplied.

- Tap PD-cart (Button) → **unknown**; sourceKind unknown. Guard and back behavior unknown. Evidence: 2:4388; design.png: visible affordance only; no prototype connection, routing, state or API contract supplied.

- Tap PD-favorite (heart) → **unknown**; sourceKind unknown. Guard and back behavior unknown. Evidence: 2:4789; design.png: visible affordance only; no prototype connection, routing, state or API contract supplied.

- Tap PD-minus (minus) → **unknown**; sourceKind unknown. Guard and back behavior unknown. Evidence: 2:4798; design.png: visible affordance only; no prototype connection, routing, state or API contract supplied.

- Tap PD-plus (plus) → **unknown**; sourceKind unknown. Guard and back behavior unknown. Evidence: 2:4801; design.png: visible affordance only; no prototype connection, routing, state or API contract supplied.

- Tap PD-size1000 (Size option) → **unknown**; sourceKind unknown. Guard and back behavior unknown. Evidence: 2:4356; design.png: visible affordance only; no prototype connection, routing, state or API contract supplied.

- Tap PD-size500 (Selected size) → **unknown**; sourceKind unknown. Guard and back behavior unknown. Evidence: 2:4353; design.png: visible affordance only; no prototype connection, routing, state or API contract supplied.

Gallery pagination is observed presentation only. Swipe/tap behavior and three photo states are unconfirmed. Farm, rating, organic and delivery sections have no evidenced interaction.

## Decision questions

- What is the Back destination and entry/back-stack behavior?
- Does the heart save a favorite, require authentication, and persist remotely; what are saved, pending and failure states?
- Are gallery images swipeable or pagination dots tappable? Only one photo and three indicators are supplied; provide other assets and interaction contract.
- Are farm name, rating, organic badge or delivery card interactive? No links or prototypes are evidenced.
- What are quantity minimum/maximum, stock constraints, repeated-tap behavior and persistence? Is quantity retained after changing pack size?
- When 1 kg is selected, should price/unit/total update to $9.00, / 1 kg and 1 pack · 1 kg · $9.00? This is a proposal, not observed.
- What are Add to cart and Buy now destinations, API payloads, login guards, loading/error/cancellation and retry contracts?
- How are availability, delivery day/time/fee, currency, nutrition and product details fetched and refreshed; what are empty/offline/error states?
- Is content scrollable, is the purchase footer pinned, and what smaller device, safe-area, Dynamic Type, locale and theme behaviors are approved?
- Provide font licenses/files, actual referenced assets and approved comparison device/tolerances; these are export references, not verified asset files.

## Impacts and dependencies

apiImpact: Unknown: purchase/favorite/data fetch need contracts; no API behavior evidenced.

dataImpact: Unknown: product, size, quantity, stock and favorite ownership/persistence unresolved.

securityImpact: Unknown for authenticated writes; no credentials/payment data design supplied. Offline draft has no external effect.

environmentImpact: None for draft analysis; implementation device/build environments not provided.

Dependencies: Approved behavior answers; Asset and font deliveries; Approved device/theme/locale and comparison criteria.

## Unit and UI test subtasks

Cases below are specifications. Observed means a design assertion, not an executed test. Proposed or unknown cases must not be represented as approved behavior.

### UT-PD-001 — Observed fixture initial values
Behavior source: **observed**. Components: PD-price, PD-quantity, PD-size500, PD-size1000, PD-total. Categories: initial-state.
Preconditions: Supplied design fixture loaded; no API assumed.

Steps:
1. Construct presentation fixture from exported copy.
2. Read displayed price, quantity, selected size and summary.

Expected assertions:
- Price $4.50; unit / 500 g; quantity 1.
- 500 g · $4.50 selected; 1 kg · $9.00 unselected.
- Summary exactly 1 pack · 500 g · $4.50.

### UT-PD-002 — Quantity arithmetic and lower boundary proposal
Behavior source: **proposed**. Components: PD-plus, PD-minus, PD-quantity, PD-total. Categories: validation.
Preconditions: Pending approval: minimum 1, maximum 99, increments of 1, no stock restriction; fixture price $4.50.

Steps:
1. From 1 increment once.
2. Decrement twice.
3. From 99 increment once.

Expected assertions:
- Proposed quantity becomes 2 and summary 2 packs · 1 kg · $9.00.
- Proposed decrement to 1 then reject next decrement: quantity remains 1, total $4.50.
- Proposed overflow rejected: quantity remains 99. Do not implement these limits without decision.

### UT-PD-003 — Size change and repeat selection proposal
Behavior source: **proposed**. Components: PD-size500, PD-size1000, PD-price, PD-total. Categories: validation, rapid-tap.
Preconditions: Pending approval of price recomputation and quantity retention. Start 1 pack 500 g.

Steps:
1. Select 1 kg once.
2. Select 1 kg again.
3. Select 500 g.

Expected assertions:
- Proposed exactly one selected option; 1 kg price $9.00, unit / 1 kg and total 1 pack · 1 kg · $9.00.
- Reselection leaves quantity 1 and emits zero additional state transitions.
- Return restores $4.50, / 500 g and initial total.

### UT-PD-004 — Purchase pending and error proposal
Behavior source: **proposed**. Components: PD-cart, PD-quantity, PD-size500. Categories: rapid-tap, errors.
Preconditions: Cart API/route unapproved. Proposed injectable fake repository; initial quantity 1 and 500 g.

Steps:
1. Tap Add to cart 10 times during pending request.
2. Complete fake request with timeout.
3. Retry once; complete fake request successfully.

Expected assertions:
- Proposed request count remains 1 while pending; payload quantity 1 and size 500 g.
- Proposed show actionable error, retain size/quantity, perform zero navigation and reenable control.
- Proposed exactly one new request (count 2); success destination remains decision dependent. No paid/order state inferred.

### UT-PD-005 — Favorite cancellation and lifecycle proposal
Behavior source: **proposed**. Components: PD-favorite, PD-back. Categories: lifecycle, errors.
Preconditions: Favorite persistence unapproved; proposed fake repository initially unsaved.

Steps:
1. Tap heart; cancel pending save by leaving screen.
2. Return and rerender twice.
3. Inject save failure on next tap.

Expected assertions:
- Proposed cancellation causes zero late state updates to dismissed view.
- Proposed rerenders issue zero mutation requests and show last confirmed state.
- Proposed failure retains unsaved state and exposes retry; no successful save inferred.

### UT-PD-006 — Route provenance is unresolved
Behavior source: **unknown**. Components: PD-cart, PD-back, PD-size500, PD-buy, PD-minus, PD-plus, PD-favorite, PD-size1000. Categories: navigation.
Preconditions: Only supplied tree/screenshot available.

Steps:
1. Inspect flow records for Back and Buy now.
2. Inspect remaining interactive flow records.

Expected assertions:
- All eight affordance flows have destination unknown and sourceKind unknown.
- No login/cart/checkout destination or API contract asserted as observed. Runtime navigation tests blocked until decisions exist.

### UI-PD-SCREEN — Render Heirloom tomato details
Behavior source: **observed**. Components: PD-screen. Categories: presence, visual.
Preconditions: Reference fixture at 390×1181; screenshot is design evidence, not app capture.

Steps:
1. Present product details fixture.
2. Locate PD-screen using node-linked view mapping.
3. Compare geometry, appearance, exact copy and resource references to component specification.

Expected assertions:
- All listed source node copy is exact; no substitutions.
- Exported geometry, typography, color, border and radius reproduced at reference viewport.
- Use listed assets/variants if provided; missing resource is a blocker, not substitute success.

### UI-PD-STATUS — Render Status bar
Behavior source: **observed**. Components: PD-status. Categories: presence, visual.
Preconditions: Reference fixture at 390×1181; screenshot is design evidence, not app capture.

Steps:
1. Present product details fixture.
2. Locate PD-status using node-linked view mapping.
3. Compare geometry, appearance, exact copy and resource references to component specification.

Expected assertions:
- All listed source node copy is exact; no substitutions.
- Exported geometry, typography, color, border and radius reproduced at reference viewport.
- Use listed assets/variants if provided; missing resource is a blocker, not substitute success.

### UI-PD-NAVIGATION — Render Navigation bar
Behavior source: **observed**. Components: PD-navigation. Categories: presence, visual.
Preconditions: Reference fixture at 390×1181; screenshot is design evidence, not app capture.

Steps:
1. Present product details fixture.
2. Locate PD-navigation using node-linked view mapping.
3. Compare geometry, appearance, exact copy and resource references to component specification.
4. Locate text node 2:4321 within navigation bar 2:4318.
5. Compare header title baseline and bounds against the source at reference viewport.

Expected assertions:
- All listed source node copy is exact; no substitutions.
- Exported geometry, typography, color, border and radius reproduced at reference viewport.
- Use listed assets/variants if provided; missing resource is a blocker, not substitute success.
- Text exactly Fresh from the farm, node 2:4321; absolute box (876.5,720,143,18), derived screen-relative (131.5,70,143,18).
- Inter Semi Bold 15, weight 600, lineHeight auto, letterSpacing 0, left text alignment, #263c2d at opacity 1.
- Navigation bar 390×58 at relative y50, horizontal SPACE_BETWEEN/CENTER with 24 horizontal padding; back 38×38 and heart 22×22 remain separate visible affordances.

### UI-PD-BACK — Render Back action
Behavior source: **observed**. Components: PD-back. Categories: presence, visual.
Preconditions: Reference fixture at 390×1181; screenshot is design evidence, not app capture.

Steps:
1. Present product details fixture.
2. Locate PD-back using node-linked view mapping.
3. Compare geometry, appearance, exact copy and resource references to component specification.

Expected assertions:
- All listed source node copy is exact; no substitutions.
- Exported geometry, typography, color, border and radius reproduced at reference viewport.
- Use listed assets/variants if provided; missing resource is a blocker, not substitute success.

### UI-PD-FAVORITE — Render heart
Behavior source: **observed**. Components: PD-favorite. Categories: presence, visual.
Preconditions: Reference fixture at 390×1181; screenshot is design evidence, not app capture.

Steps:
1. Present product details fixture.
2. Locate PD-favorite using node-linked view mapping.
3. Compare geometry, appearance, exact copy and resource references to component specification.

Expected assertions:
- All listed source node copy is exact; no substitutions.
- Exported geometry, typography, color, border and radius reproduced at reference viewport.
- Use listed assets/variants if provided; missing resource is a blocker, not substitute success.

### UI-PD-CONTENT — Render Product content
Behavior source: **observed**. Components: PD-content. Categories: presence, visual.
Preconditions: Reference fixture at 390×1181; screenshot is design evidence, not app capture.

Steps:
1. Present product details fixture.
2. Locate PD-content using node-linked view mapping.
3. Compare geometry, appearance, exact copy and resource references to component specification.

Expected assertions:
- All listed source node copy is exact; no substitutions.
- Exported geometry, typography, color, border and radius reproduced at reference viewport.
- Use listed assets/variants if provided; missing resource is a blocker, not substitute success.

### UI-PD-HERO — Render Product photograph
Behavior source: **observed**. Components: PD-hero. Categories: presence, visual.
Preconditions: Reference fixture at 390×1181; screenshot is design evidence, not app capture.

Steps:
1. Present product details fixture.
2. Locate PD-hero using node-linked view mapping.
3. Compare geometry, appearance, exact copy and resource references to component specification.

Expected assertions:
- All listed source node copy is exact; no substitutions.
- Exported geometry, typography, color, border and radius reproduced at reference viewport.
- Use listed assets/variants if provided; missing resource is a blocker, not substitute success.

### UI-PD-ORGANIC — Render Organic badge
Behavior source: **observed**. Components: PD-organic. Categories: presence, visual.
Preconditions: Reference fixture at 390×1181; screenshot is design evidence, not app capture.

Steps:
1. Present product details fixture.
2. Locate PD-organic using node-linked view mapping.
3. Compare geometry, appearance, exact copy and resource references to component specification.

Expected assertions:
- All listed source node copy is exact; no substitutions.
- Exported geometry, typography, color, border and radius reproduced at reference viewport.
- Use listed assets/variants if provided; missing resource is a blocker, not substitute success.

### UI-PD-PAGINATION — Render Gallery pagination
Behavior source: **observed**. Components: PD-pagination. Categories: presence, visual.
Preconditions: Reference fixture at 390×1181; screenshot is design evidence, not app capture.

Steps:
1. Present product details fixture.
2. Locate PD-pagination using node-linked view mapping.
3. Compare geometry, appearance, exact copy and resource references to component specification.

Expected assertions:
- All listed source node copy is exact; no substitutions.
- Exported geometry, typography, color, border and radius reproduced at reference viewport.
- Use listed assets/variants if provided; missing resource is a blocker, not substitute success.

### UI-PD-INTRODUCTION — Render Product introduction
Behavior source: **observed**. Components: PD-introduction. Categories: presence, visual.
Preconditions: Reference fixture at 390×1181; screenshot is design evidence, not app capture.

Steps:
1. Present product details fixture.
2. Locate PD-introduction using node-linked view mapping.
3. Compare geometry, appearance, exact copy and resource references to component specification.

Expected assertions:
- All listed source node copy is exact; no substitutions.
- Exported geometry, typography, color, border and radius reproduced at reference viewport.
- Use listed assets/variants if provided; missing resource is a blocker, not substitute success.

### UI-PD-PRICE — Render Price
Behavior source: **observed**. Components: PD-price. Categories: presence, visual.
Preconditions: Reference fixture at 390×1181; screenshot is design evidence, not app capture.

Steps:
1. Present product details fixture.
2. Locate PD-price using node-linked view mapping.
3. Compare geometry, appearance, exact copy and resource references to component specification.

Expected assertions:
- All listed source node copy is exact; no substitutions.
- Exported geometry, typography, color, border and radius reproduced at reference viewport.
- Use listed assets/variants if provided; missing resource is a blocker, not substitute success.

### UI-PD-QUANTITY — Render Quantity stepper
Behavior source: **observed**. Components: PD-quantity. Categories: presence, visual.
Preconditions: Reference fixture at 390×1181; screenshot is design evidence, not app capture.

Steps:
1. Present product details fixture.
2. Locate PD-quantity using node-linked view mapping.
3. Compare geometry, appearance, exact copy and resource references to component specification.
4. Locate value node 2:4348 between minus 2:4798 and plus 2:4801.
5. Compare quantity text geometry and the stepper internal spacing.

Expected assertions:
- All listed source node copy is exact; no substitutions.
- Exported geometry, typography, color, border and radius reproduced at reference viewport.
- Use listed assets/variants if provided; missing resource is a blocker, not substitute success.
- Exactly 1 at absolute (1067,1200,7,16), derived screen-relative (322,550,7,16); Inter Semi Bold 13, weight600, lineHeight auto, letterSpacing0, left alignment and #263c2d opacity1.
- Stepper 81×34 at relative (285,541); radius8, 1px #e1e4d8 stroke, horizontal MIN/CENTER with 14 spacing and 9 horizontal padding.
- Minus and plus each 14×14 at absolute (1039,1201) and (1088,1201); no runtime quantity limit inferred.

### UI-PD-MINUS — Render minus
Behavior source: **observed**. Components: PD-minus. Categories: presence, visual.
Preconditions: Reference fixture at 390×1181; screenshot is design evidence, not app capture.

Steps:
1. Present product details fixture.
2. Locate PD-minus using node-linked view mapping.
3. Compare geometry, appearance, exact copy and resource references to component specification.

Expected assertions:
- All listed source node copy is exact; no substitutions.
- Exported geometry, typography, color, border and radius reproduced at reference viewport.
- Use listed assets/variants if provided; missing resource is a blocker, not substitute success.

### UI-PD-PLUS — Render plus
Behavior source: **observed**. Components: PD-plus. Categories: presence, visual.
Preconditions: Reference fixture at 390×1181; screenshot is design evidence, not app capture.

Steps:
1. Present product details fixture.
2. Locate PD-plus using node-linked view mapping.
3. Compare geometry, appearance, exact copy and resource references to component specification.

Expected assertions:
- All listed source node copy is exact; no substitutions.
- Exported geometry, typography, color, border and radius reproduced at reference viewport.
- Use listed assets/variants if provided; missing resource is a blocker, not substitute success.

### UI-PD-SIZES — Render Pack size
Behavior source: **observed**. Components: PD-sizes. Categories: presence, visual.
Preconditions: Reference fixture at 390×1181; screenshot is design evidence, not app capture.

Steps:
1. Present product details fixture.
2. Locate PD-sizes using node-linked view mapping.
3. Compare geometry, appearance, exact copy and resource references to component specification.
4. Locate heading 2:4351 then options wrapper 2:4352.
5. Compare heading typography and group/option spacing.

Expected assertions:
- All listed source node copy is exact; no substitutions.
- Exported geometry, typography, color, border and radius reproduced at reference viewport.
- Use listed assets/variants if provided; missing resource is a blocker, not substitute success.
- Text exactly Choose your size at absolute (769,1247,100,15), derived screen-relative (24,597,100,15); Inter Semi Bold12, weight600, lineHeight auto, letterSpacing0, left alignment and #263c2d opacity1.
- Pack group 342×69 vertical MIN/MIN, 10 spacing; options 342×44 at relative(24,622), horizontal MIN/MIN,10 spacing.
- Two166×44 options with12 radius; selected 500 g · $4.50 has #e9eedf fill, #315d3d 1px border and check asset assets/vector-66.svg; unselected 1 kg · $9.00 has #e1e4d8 1px border.

### UI-PD-SIZE500 — Render Selected size
Behavior source: **observed**. Components: PD-size500. Categories: presence, visual.
Preconditions: Reference fixture at 390×1181; screenshot is design evidence, not app capture.

Steps:
1. Present product details fixture.
2. Locate PD-size500 using node-linked view mapping.
3. Compare geometry, appearance, exact copy and resource references to component specification.

Expected assertions:
- All listed source node copy is exact; no substitutions.
- Exported geometry, typography, color, border and radius reproduced at reference viewport.
- Use listed assets/variants if provided; missing resource is a blocker, not substitute success.

### UI-PD-SIZE1000 — Render Size option
Behavior source: **observed**. Components: PD-size1000. Categories: presence, visual.
Preconditions: Reference fixture at 390×1181; screenshot is design evidence, not app capture.

Steps:
1. Present product details fixture.
2. Locate PD-size1000 using node-linked view mapping.
3. Compare geometry, appearance, exact copy and resource references to component specification.

Expected assertions:
- All listed source node copy is exact; no substitutions.
- Exported geometry, typography, color, border and radius reproduced at reference viewport.
- Use listed assets/variants if provided; missing resource is a blocker, not substitute success.

### UI-PD-NUTRITION — Render Nutrition information
Behavior source: **observed**. Components: PD-nutrition. Categories: presence, visual.
Preconditions: Reference fixture at 390×1181; screenshot is design evidence, not app capture.

Steps:
1. Present product details fixture.
2. Locate PD-nutrition using node-linked view mapping.
3. Compare geometry, appearance, exact copy and resource references to component specification.

Expected assertions:
- All listed source node copy is exact; no substitutions.
- Exported geometry, typography, color, border and radius reproduced at reference viewport.
- Use listed assets/variants if provided; missing resource is a blocker, not substitute success.

### UI-PD-HARVEST — Render About the harvest
Behavior source: **observed**. Components: PD-harvest. Categories: presence, visual.
Preconditions: Reference fixture at 390×1181; screenshot is design evidence, not app capture.

Steps:
1. Present product details fixture.
2. Locate PD-harvest using node-linked view mapping.
3. Compare geometry, appearance, exact copy and resource references to component specification.

Expected assertions:
- All listed source node copy is exact; no substitutions.
- Exported geometry, typography, color, border and radius reproduced at reference viewport.
- Use listed assets/variants if provided; missing resource is a blocker, not substitute success.

### UI-PD-DELIVERY — Render Delivery promise
Behavior source: **observed**. Components: PD-delivery. Categories: presence, visual.
Preconditions: Reference fixture at 390×1181; screenshot is design evidence, not app capture.

Steps:
1. Present product details fixture.
2. Locate PD-delivery using node-linked view mapping.
3. Compare geometry, appearance, exact copy and resource references to component specification.

Expected assertions:
- All listed source node copy is exact; no substitutions.
- Exported geometry, typography, color, border and radius reproduced at reference viewport.
- Use listed assets/variants if provided; missing resource is a blocker, not substitute success.

### UI-PD-PURCHASE — Render Purchase actions
Behavior source: **observed**. Components: PD-purchase. Categories: presence, visual.
Preconditions: Reference fixture at 390×1181; screenshot is design evidence, not app capture.

Steps:
1. Present product details fixture.
2. Locate PD-purchase using node-linked view mapping.
3. Compare geometry, appearance, exact copy and resource references to component specification.

Expected assertions:
- All listed source node copy is exact; no substitutions.
- Exported geometry, typography, color, border and radius reproduced at reference viewport.
- Use listed assets/variants if provided; missing resource is a blocker, not substitute success.

### UI-PD-CART — Render Button
Behavior source: **observed**. Components: PD-cart. Categories: presence, visual.
Preconditions: Reference fixture at 390×1181; screenshot is design evidence, not app capture.

Steps:
1. Present product details fixture.
2. Locate PD-cart using node-linked view mapping.
3. Compare geometry, appearance, exact copy and resource references to component specification.

Expected assertions:
- All listed source node copy is exact; no substitutions.
- Exported geometry, typography, color, border and radius reproduced at reference viewport.
- Use listed assets/variants if provided; missing resource is a blocker, not substitute success.

### UI-PD-BUY — Render Button
Behavior source: **observed**. Components: PD-buy. Categories: presence, visual.
Preconditions: Reference fixture at 390×1181; screenshot is design evidence, not app capture.

Steps:
1. Present product details fixture.
2. Locate PD-buy using node-linked view mapping.
3. Compare geometry, appearance, exact copy and resource references to component specification.

Expected assertions:
- All listed source node copy is exact; no substitutions.
- Exported geometry, typography, color, border and radius reproduced at reference viewport.
- Use listed assets/variants if provided; missing resource is a blocker, not substitute success.

### UI-PD-TOTAL — Render Total
Behavior source: **observed**. Components: PD-total. Categories: presence, visual.
Preconditions: Reference fixture at 390×1181; screenshot is design evidence, not app capture.

Steps:
1. Present product details fixture.
2. Locate PD-total using node-linked view mapping.
3. Compare geometry, appearance, exact copy and resource references to component specification.

Expected assertions:
- All listed source node copy is exact; no substitutions.
- Exported geometry, typography, color, border and radius reproduced at reference viewport.
- Use listed assets/variants if provided; missing resource is a blocker, not substitute success.

### UI-PD-HOME — Render Home indicator
Behavior source: **observed**. Components: PD-home. Categories: presence, visual.
Preconditions: Reference fixture at 390×1181; screenshot is design evidence, not app capture.

Steps:
1. Present product details fixture.
2. Locate PD-home using node-linked view mapping.
3. Compare geometry, appearance, exact copy and resource references to component specification.

Expected assertions:
- All listed source node copy is exact; no substitutions.
- Exported geometry, typography, color, border and radius reproduced at reference viewport.
- Use listed assets/variants if provided; missing resource is a blocker, not substitute success.

### UI-PD-NEG — Negative hit regions proposal
Behavior source: **proposed**. Components: PD-nutrition, PD-introduction, PD-cart, PD-buy, PD-total. Categories: validation.
Preconditions: Hit region policy pending; spy action handlers installed.

Steps:
1. Tap nutrition heading, product name and blank 12pt gap between purchase buttons.

Expected assertions:
- Proposed zero purchase, favorite or size callbacks; no navigation; quantity stays 1 and summary unchanged.

### UI-PD-A11Y — VoiceOver and touch targets proposal
Behavior source: **proposed**. Components: PD-cart, PD-back, PD-size500, PD-buy, PD-minus, PD-plus, PD-favorite, PD-size1000. Categories: accessibility.
Preconditions: Accessibility design pending; reference state and VoiceOver enabled.

Steps:
1. Traverse screen from header to footer.
2. Inspect back, favorite, minus/plus, sizes and purchase labels/traits.
3. Activate 1 kg via VoiceOver under proposed size policy.

Expected assertions:
- Proposed all 8 controls reachable once with meaningful labels; minus/plus speak decrease/increase quantity and current value 1.
- Proposed selected size announced; decorative vectors not independently focused; each control has 44pt minimum hit target without overlap.
- Proposed one size update and selected 1 kg announcement; concrete recomputation follows UT-PD-003 pending approval.

### UI-PD-RESP — Small viewport and text scaling proposal
Behavior source: **proposed**. Components: PD-screen, PD-status, PD-navigation, PD-back, PD-favorite, PD-content, PD-hero, PD-organic, PD-pagination, PD-introduction, PD-price, PD-quantity, PD-minus, PD-plus, PD-sizes, PD-size500, PD-size1000, PD-nutrition, PD-harvest, PD-delivery, PD-purchase, PD-cart, PD-buy, PD-total, PD-home. Categories: responsive, accessibility.
Preconditions: Supported devices/pinned-footer policy unapproved; proposed 320×568 and 430×932 plus largest accessibility text.

Steps:
1. Render each viewport.
2. Scroll to storage, delivery and purchase actions.
3. Increase text to largest accessibility size.

Expected assertions:
- Proposed all exact text reachable without clipping/overlap; buttons remain individually operable.
- Proposed status/header and home safe areas unobstructed; full delivery and summary readable.
- Reflow/scroll strategy and pinned purchase treatment await decision; no original fixed-frame scaling claimed.

### UI-PD-ACTION-BACK — Action contract for back unresolved
Behavior source: **unknown**. Components: PD-back. Categories: navigation.
Preconditions: No approved route/state/API contract.

Steps:
1. Identify visible PD-back affordance.
2. Review provided export for prototype target.

Expected assertions:
- Control presence/style is covered by rendering case.
- No prototype target exists in supplied evidence; destination and runtime expected state remain unknown. Do not mark a guessed route as passing.

### UI-PD-ACTION-FAVORITE — Action contract for favorite unresolved
Behavior source: **unknown**. Components: PD-favorite. Categories: navigation.
Preconditions: No approved route/state/API contract.

Steps:
1. Identify visible PD-favorite affordance.
2. Review provided export for prototype target.

Expected assertions:
- Control presence/style is covered by rendering case.
- No prototype target exists in supplied evidence; destination and runtime expected state remain unknown. Do not mark a guessed route as passing.

### UI-PD-ACTION-MINUS — Action contract for minus unresolved
Behavior source: **unknown**. Components: PD-minus. Categories: navigation.
Preconditions: No approved route/state/API contract.

Steps:
1. Identify visible PD-minus affordance.
2. Review provided export for prototype target.

Expected assertions:
- Control presence/style is covered by rendering case.
- No prototype target exists in supplied evidence; destination and runtime expected state remain unknown. Do not mark a guessed route as passing.

### UI-PD-ACTION-PLUS — Action contract for plus unresolved
Behavior source: **unknown**. Components: PD-plus. Categories: navigation.
Preconditions: No approved route/state/API contract.

Steps:
1. Identify visible PD-plus affordance.
2. Review provided export for prototype target.

Expected assertions:
- Control presence/style is covered by rendering case.
- No prototype target exists in supplied evidence; destination and runtime expected state remain unknown. Do not mark a guessed route as passing.

### UI-PD-ACTION-SIZE500 — Action contract for size500 unresolved
Behavior source: **unknown**. Components: PD-size500. Categories: navigation.
Preconditions: No approved route/state/API contract.

Steps:
1. Identify visible PD-size500 affordance.
2. Review provided export for prototype target.

Expected assertions:
- Control presence/style is covered by rendering case.
- No prototype target exists in supplied evidence; destination and runtime expected state remain unknown. Do not mark a guessed route as passing.

### UI-PD-ACTION-SIZE1000 — Action contract for size1000 unresolved
Behavior source: **unknown**. Components: PD-size1000. Categories: navigation.
Preconditions: No approved route/state/API contract.

Steps:
1. Identify visible PD-size1000 affordance.
2. Review provided export for prototype target.

Expected assertions:
- Control presence/style is covered by rendering case.
- No prototype target exists in supplied evidence; destination and runtime expected state remain unknown. Do not mark a guessed route as passing.

### UI-PD-ACTION-CART — Action contract for cart unresolved
Behavior source: **unknown**. Components: PD-cart. Categories: navigation.
Preconditions: No approved route/state/API contract.

Steps:
1. Identify visible PD-cart affordance.
2. Review provided export for prototype target.

Expected assertions:
- Control presence/style is covered by rendering case.
- No prototype target exists in supplied evidence; destination and runtime expected state remain unknown. Do not mark a guessed route as passing.

### UI-PD-ACTION-BUY — Action contract for buy unresolved
Behavior source: **unknown**. Components: PD-buy. Categories: navigation.
Preconditions: No approved route/state/API contract.

Steps:
1. Identify visible PD-buy affordance.
2. Review provided export for prototype target.

Expected assertions:
- Control presence/style is covered by rendering case.
- No prototype target exists in supplied evidence; destination and runtime expected state remain unknown. Do not mark a guessed route as passing.

## Definition of done

- Resolve material unknowns before production/Jira gate
- Trace source component IDs to criteria and cases
- Run unit/UI tests on actual implementation and preserve receipts
- Capture actual app at matching device/state and inspect component fidelity; record real diff metrics
- Verify rendered Jira description and child parent links only if external writes later authorized

## Evidence and tool limits

- Offline raw export and screenshot only; no authenticated Figma prototype/API connector was used.
- Referenced asset/font files were not supplied within task evidence; only resource paths and exported geometry inspected.
- No run directory or scoped manifest supplied; no parent workflow state/approvals modified.
- No app source, simulator/device capture or live Jira available to this analysis. Tests specified, not executed; visual comparison not run.
- Draft JSON/story requested by task; not a gate-approved production specification.

Source SHA-256:
- evaluations/tasks/product-details/design.json: `abeeda6ac6e01c16d121b56797d6fe64fa53648a2ee931ca68d5aeb03efa79df`
- evaluations/tasks/product-details/design.png: `64fbcbb479ab3e541f5f2c02a025ae368d7610940635c8a2d370b445c1786981`

## Repair record

- Repair of attempt1 responding to independent review. No new blind-trial claim.
- Added eight omitted meaningful source nodes, including exact header, quantity and size-heading copy/geometry/typography; preserved unknown interactions.
- Added concrete linked assertions to UI-PD-NAVIGATION, UI-PD-QUANTITY and UI-PD-SIZES. Design cases remain specifications, not execution receipts.
