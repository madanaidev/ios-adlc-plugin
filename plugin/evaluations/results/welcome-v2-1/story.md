# STORY-WELCOME-01 — Render Field & Folk welcome screen from supplied design

Draft specification; no product behavior approval or test execution claimed.

## Evidence and scope

Page 1, root `2:3859` named Splash; Welcome frame `2:3868`. Source is 390×900. SHA-256: design.json `d6b4c5789ce0d151e332e13a2b6a059d3ba5d3e91e9997fecc92e99b5c62ba4e`, design.png `028781d140910aec89b417c7f619950c9910b9f5209ffe21f09568085be7a0f3`.

All local coordinates below are **derived** by subtracting root origin (-195,-450). Raw bounds and complete exported layout/font properties remain in result.json. The screenshot was directly inspected. Asset paths are references, not verified files.

## Component specification

### WELCOME-2-3859 — Splash

Source: `2:3859`. Role: frame. Interactive: False.
Layout: `{"sourceBox": {"x": -195, "y": -450, "w": 390, "h": 900}, "sourceLayout": {"mode": "VERTICAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedLocalBox": {"x": 0, "y": 0, "w": 390, "h": 900}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{"fills": [{"hex": "#203b2a", "opacity": 1}]}`
Resources: None exported.
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-3860 — Farm harvest

Source: `2:3860`. Role: rectangle. Interactive: False.
Layout: `{"sourceBox": {"x": -195, "y": -450, "w": 390, "h": 900}, "sourceLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedLocalBox": {"x": 0, "y": 0, "w": 390, "h": 900}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{"screenshotObservation": "Grower carrying a crate of produce in a garden; fills entire reference viewport.", "crop": "Exact crop/scale mode unavailable; aspect-fill is proposed, not exported."}`
Resources: assets/farm-harvest@2x.png, assets/farm-harvest@3x.png
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-3861 — Photo scrim

Source: `2:3861`. Role: rectangle. Interactive: False.
Layout: `{"sourceBox": {"x": -195, "y": -450, "w": 390, "h": 900}, "sourceLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedLocalBox": {"x": 0, "y": 0, "w": 390, "h": 900}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{"screenshotObservation": "Transparent-looking upper photo becomes dark green toward lower screen.", "unknown": "Gradient stops, opacity, fill type and colors not exported; do not estimate as exact tokens."}`
Resources: None exported.
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-3862 — Status bar

Source: `2:3862`. Role: frame. Interactive: False.
Layout: `{"sourceBox": {"x": -195, "y": -450, "w": 390, "h": 50}, "sourceLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 24, "b": 0, "l": 24}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedLocalBox": {"x": 0, "y": 0, "w": 390, "h": 50}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{}`
Resources: None exported.
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-3863 — Time

Source: `2:3863`. Role: text. Interactive: False.
Layout: `{"sourceBox": {"x": -171, "y": -433.5, "w": 30, "h": 17}, "sourceLayout": {}, "derivedLocalBox": {"x": 24, "y": 16.5, "w": 30, "h": 17}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{"font": {"family": "Inter", "style": "Semi Bold", "size": 14, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#faf8f1", "opacity": 1}}`
Exact copy:
```text
9:41
```
Resources: None exported.
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-3864 — Device status

Source: `2:3864`. Role: frame. Interactive: False.
Layout: `{"sourceBox": {"x": 102, "y": -433.5, "w": 69, "h": 17}, "sourceLayout": {"mode": "HORIZONTAL", "itemSpacing": 5, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}, "derivedLocalBox": {"x": 297, "y": 16.5, "w": 69, "h": 17}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{}`
Resources: None exported.
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-4516 — ios-signal

Source: `2:4516`. Role: frame. Interactive: False.
Layout: `{"sourceBox": {"x": 102, "y": -433.5, "w": 17, "h": 17}, "sourceLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedLocalBox": {"x": 297, "y": 16.5, "w": 17, "h": 17}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{}`
Resources: None exported.
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-4517 — Vector

Source: `2:4517`. Role: vector. Interactive: False.
Layout: `{"sourceBox": {"x": 102, "y": -429.77191162109375, "w": 16.31999969482422, "h": 10.393799781799316}, "sourceLayout": {}, "derivedLocalBox": {"x": 297, "y": 20.22808837890625, "w": 16.31999969482422, "h": 10.393799781799316}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{"unknown": "Vector path, stroke and fill unavailable; resource referenced but asset bytes not supplied."}`
Resources: assets/vector-238.svg
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-4519 — ios-wifi-signal

Source: `2:4519`. Role: frame. Interactive: False.
Layout: `{"sourceBox": {"x": 124, "y": -433.5, "w": 17, "h": 17}, "sourceLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedLocalBox": {"x": 319, "y": 16.5, "w": 17, "h": 17}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{}`
Resources: None exported.
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-4520 — Vector

Source: `2:4520`. Role: vector. Interactive: False.
Layout: `{"sourceBox": {"x": 124.8499984741211, "y": -430.6643981933594, "w": 14.570448875427246, "h": 10.479022979736328}, "sourceLayout": {}, "derivedLocalBox": {"x": 319.8499984741211, "y": 19.335601806640625, "w": 14.570448875427246, "h": 10.479022979736328}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{"unknown": "Vector path, stroke and fill unavailable; resource referenced but asset bytes not supplied."}`
Resources: assets/vector-240.svg
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-4522 — ios-battery-full

Source: `2:4522`. Role: frame. Interactive: False.
Layout: `{"sourceBox": {"x": 146, "y": -433.5, "w": 25, "h": 17}, "sourceLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedLocalBox": {"x": 341, "y": 16.5, "w": 25, "h": 17}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{}`
Resources: None exported.
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-4523 — Vector

Source: `2:4523`. Role: vector. Interactive: False.
Layout: `{"sourceBox": {"x": 146, "y": -430.1000061035156, "w": 24.400089263916016, "h": 11.050000190734863}, "sourceLayout": {}, "derivedLocalBox": {"x": 341, "y": 19.899993896484375, "w": 24.400089263916016, "h": 11.050000190734863}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{"unknown": "Vector path, stroke and fill unavailable; resource referenced but asset bytes not supplied."}`
Resources: assets/vector-242.svg
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-3868 — Welcome

Source: `2:3868`. Role: frame. Interactive: False.
Layout: `{"sourceBox": {"x": -195, "y": -400, "w": 390, "h": 820}, "sourceLayout": {"mode": "VERTICAL", "itemSpacing": 0, "padding": {"t": 26, "r": 28, "b": 14, "l": 28}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "FILL"}, "derivedLocalBox": {"x": 0, "y": 50, "w": 390, "h": 820}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{}`
Resources: None exported.
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-3869 — Brand lockup

Source: `2:3869`. Role: frame. Interactive: False.
Layout: `{"sourceBox": {"x": -167, "y": -374, "w": 334, "h": 57}, "sourceLayout": {"mode": "VERTICAL", "itemSpacing": 10, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "HUG"}, "derivedLocalBox": {"x": 28, "y": 76, "w": 334, "h": 57}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{}`
Resources: None exported.
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-3870 — Brand

Source: `2:3870`. Role: frame. Interactive: False.
Layout: `{"sourceBox": {"x": -90, "y": -374, "w": 180, "h": 35}, "sourceLayout": {"mode": "HORIZONTAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}, "derivedLocalBox": {"x": 105, "y": 76, "w": 180, "h": 35}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{}`
Resources: None exported.
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-4525 — sprout

Source: `2:4525`. Role: frame. Interactive: False.
Layout: `{"sourceBox": {"x": -90, "y": -373.5, "w": 34, "h": 34}, "sourceLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedLocalBox": {"x": 105, "y": 76.5, "w": 34, "h": 34}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{}`
Resources: None exported.
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-4526 — Vector

Source: `2:4526`. Role: vector. Interactive: False.
Layout: `{"sourceBox": {"x": -84.33219909667969, "y": -369.25, "w": 22.664400100708008, "h": 25.5}, "sourceLayout": {}, "derivedLocalBox": {"x": 110.66780090332031, "y": 80.75, "w": 22.664400100708008, "h": 25.5}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{"unknown": "Vector path, stroke and fill unavailable; resource referenced but asset bytes not supplied."}`
Resources: assets/vector-244.svg
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-3872 — Wordmark

Source: `2:3872`. Role: text. Interactive: False.
Layout: `{"sourceBox": {"x": -48, "y": -374, "w": 138, "h": 35}, "sourceLayout": {}, "derivedLocalBox": {"x": 147, "y": 76, "w": 138, "h": 35}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{"font": {"family": "Lora", "style": "SemiBold", "size": 27, "weight": 600, "lineHeight": "auto", "letterSpacing": -0.699999988079071, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#faf8f1", "opacity": 1}}`
Exact copy:
```text
field & folk
```
Resources: None exported.
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-3873 — Brand promise

Source: `2:3873`. Role: text. Interactive: False.
Layout: `{"sourceBox": {"x": -83, "y": -329, "w": 166, "h": 12}, "sourceLayout": {}, "derivedLocalBox": {"x": 112, "y": 121, "w": 166, "h": 12}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{"font": {"family": "Inter", "style": "Medium", "size": 10, "weight": 500, "lineHeight": "auto", "letterSpacing": 2.5, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#faf8f1", "opacity": 1}}`
Exact copy:
```text
GOOD FOOD. ROOTED IN NATURE.
```
Resources: None exported.
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-3874 — Welcome message

Source: `2:3874`. Role: frame. Interactive: False.
Layout: `{"sourceBox": {"x": -167, "y": 61, "w": 334, "h": 345}, "sourceLayout": {"mode": "VERTICAL", "itemSpacing": 22, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}, "derivedLocalBox": {"x": 28, "y": 511, "w": 334, "h": 345}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{}`
Resources: None exported.
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-3875 — Harvest badge

Source: `2:3875`. Role: frame. Interactive: False.
Layout: `{"sourceBox": {"x": -167, "y": 61, "w": 211, "h": 16}, "sourceLayout": {"mode": "HORIZONTAL", "itemSpacing": 7, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}, "derivedLocalBox": {"x": 28, "y": 511, "w": 211, "h": 16}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{}`
Resources: None exported.
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-4528 — sprout

Source: `2:4528`. Role: frame. Interactive: False.
Layout: `{"sourceBox": {"x": -167, "y": 61, "w": 16, "h": 16}, "sourceLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedLocalBox": {"x": 28, "y": 511, "w": 16, "h": 16}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{}`
Resources: None exported.
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-4529 — Vector

Source: `2:4529`. Role: vector. Interactive: False.
Layout: `{"sourceBox": {"x": -164.33279418945312, "y": 63, "w": 10.665599822998047, "h": 12}, "sourceLayout": {}, "derivedLocalBox": {"x": 30.667205810546875, "y": 513, "w": 10.665599822998047, "h": 12}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{"unknown": "Vector path, stroke and fill unavailable; resource referenced but asset bytes not supplied."}`
Resources: assets/vector-246.svg
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-3877 — Overline

Source: `2:3877`. Role: text. Interactive: False.
Layout: `{"sourceBox": {"x": -144, "y": 62.5, "w": 188, "h": 13}, "sourceLayout": {}, "derivedLocalBox": {"x": 51, "y": 512.5, "w": 188, "h": 13}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{"font": {"family": "Inter", "style": "Semi Bold", "size": 11, "weight": 600, "lineHeight": "auto", "letterSpacing": 1.5, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#e2e9dc", "opacity": 1}}`
Exact copy:
```text
FROM OUR FARMS TO YOUR TABLE
```
Resources: None exported.
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-3878 — Headline

Source: `2:3878`. Role: text. Interactive: False.
Layout: `{"sourceBox": {"x": -167, "y": 99, "w": 334, "h": 94}, "sourceLayout": {}, "derivedLocalBox": {"x": 28, "y": 549, "w": 334, "h": 94}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{"font": {"family": "Lora", "style": "Regular", "size": 43, "weight": 400, "lineHeight": 47.30000102519989, "letterSpacing": -1.2999999523162842, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#faf8f1", "opacity": 1}}`
Exact copy:
```text
A little closer
to the earth.
```
Resources: None exported.
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-3879 — Description

Source: `2:3879`. Role: text. Interactive: False.
Layout: `{"sourceBox": {"x": -167, "y": 215, "w": 334, "h": 44}, "sourceLayout": {}, "derivedLocalBox": {"x": 28, "y": 665, "w": 334, "h": 44}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{"font": {"family": "Inter", "style": "Regular", "size": 14, "weight": 400, "lineHeight": 22.40000033378601, "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#e2e9dc", "opacity": 1}}`
Exact copy:
```text
Seasonal produce, honest growers, and a fresh start for your everyday.
```
Resources: None exported.
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-3880 — Get started

Source: `2:3880`. Role: primary action. Interactive: True.
Layout: `{"sourceBox": {"x": -167, "y": 281, "w": 334, "h": 54}, "sourceLayout": {"mode": "HORIZONTAL", "itemSpacing": 14, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedLocalBox": {"x": 28, "y": 731, "w": 334, "h": 54}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{"fills": [{"hex": "#faf8f1", "opacity": 1}], "cornerRadius": 12}`
Resources: None exported.
Accessibility: No accessibility metadata supplied. Proposal: Expose a single button with meaningful label and >=44pt target; suppress decorative child icon focus.

### WELCOME-2-3881 — Label

Source: `2:3881`. Role: text. Interactive: False.
Layout: `{"sourceBox": {"x": -108, "y": 299.5, "w": 183, "h": 17}, "sourceLayout": {}, "derivedLocalBox": {"x": 87, "y": 749.5, "w": 183, "h": 17}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{"font": {"family": "Inter", "style": "Semi Bold", "size": 14, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}`
Exact copy:
```text
Let’s grow something good
```
Resources: None exported.
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-4531 — arrow-right

Source: `2:4531`. Role: frame. Interactive: False.
Layout: `{"sourceBox": {"x": 89, "y": 298.5, "w": 19, "h": 19}, "sourceLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedLocalBox": {"x": 284, "y": 748.5, "w": 19, "h": 19}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{}`
Resources: None exported.
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-4532 — Vector

Source: `2:4532`. Role: vector. Interactive: False.
Layout: `{"sourceBox": {"x": 92.95770263671875, "y": 302.45770263671875, "w": 11.084600448608398, "h": 11.084600448608398}, "sourceLayout": {}, "derivedLocalBox": {"x": 287.95770263671875, "y": 752.4577026367188, "w": 11.084600448608398, "h": 11.084600448608398}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{"unknown": "Vector path, stroke and fill unavailable; resource referenced but asset bytes not supplied."}`
Resources: assets/vector-248.svg
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-3883 — Login prompt

Source: `2:3883`. Role: existing-member action affordance; interactive span unverified. Interactive: True.
Layout: `{"sourceBox": {"x": -167, "y": 357, "w": 334, "h": 15}, "sourceLayout": {}, "derivedLocalBox": {"x": 28, "y": 807, "w": 334, "h": 15}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{"font": {"family": "Inter", "style": "Regular", "size": 12, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "CENTER"}, "color": {"hex": "#e2e9dc", "opacity": 1}}`
Exact copy:
```text
Already part of the family?  Log in
```
Resources: None exported.
Accessibility: No accessibility metadata supplied. Proposal: Expose a single button with meaningful label and >=44pt target; suppress decorative child icon focus.

### WELCOME-2-3884 — Organic assurance

Source: `2:3884`. Role: text. Interactive: False.
Layout: `{"sourceBox": {"x": -167, "y": 394, "w": 334, "h": 12}, "sourceLayout": {}, "derivedLocalBox": {"x": 28, "y": 844, "w": 334, "h": 12}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{"font": {"family": "Inter", "style": "Regular", "size": 10, "weight": 400, "lineHeight": "auto", "letterSpacing": 1, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "CENTER"}, "color": {"hex": "#e2e9dc", "opacity": 1}}`
Exact copy:
```text
100% ORGANIC  ·  ALWAYS SEASONAL
```
Resources: None exported.
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-3885 — Home indicator

Source: `2:3885`. Role: frame. Interactive: False.
Layout: `{"sourceBox": {"x": -195, "y": 420, "w": 390, "h": 30}, "sourceLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 8, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "MAX", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedLocalBox": {"x": 0, "y": 870, "w": 390, "h": 30}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{}`
Resources: None exported.
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

### WELCOME-2-3886 — Gesture handle

Source: `2:3886`. Role: rectangle. Interactive: False.
Layout: `{"sourceBox": {"x": -63, "y": 438, "w": 126, "h": 4}, "sourceLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedLocalBox": {"x": 132, "y": 888, "w": 126, "h": 4}, "derivation": "Local coordinates derived by subtracting root origin (-195,-450); units are exported design units, not verified runtime points."}`
Appearance: `{"fills": [{"hex": "#faf8f1", "opacity": 1}], "cornerRadius": 100}`
Resources: None exported.
Accessibility: No accessibility metadata supplied. Proposal: Treat layout/decoration as nonfocusable; expose meaningful text in visual reading order. Native system bars should retain system semantics.

## Flows

- Tap primary CTA “Let’s grow something good” (2:3880) → **unknown**. Guard/back behavior unknown. Evidence: design.json node 2:3880 and children 2:3881, 2:4531, 2:4532 show CTA affordance; design.png shows button. No prototype connection or user routing decision supplied.
- Tap “Log in” within login prompt (2:3883); exact hit region unresolved → **unknown**. Guard/back behavior unknown. Evidence: design.json node 2:3883 contains “Already part of the family?  Log in”; design.png shows login affordance. No interaction metadata or prototype connection supplied.

## Acceptance criteria

- AC-WELCOME-01: Given the reference welcome fixture at 390×900, when rendered, then Full viewport 390×900; source base #203b2a; grower/crate photograph and lower dark-green scrim match supplied screenshot. Exact scrim/crop tokens remain unavailable. Components: WELCOME-2-3859, WELCOME-2-3860, WELCOME-2-3861.
- AC-WELCOME-02: Given the reference welcome fixture at 390×900, when rendered, then Top 50-unit band; time 9:41 at local (24,16.5); white cellular/Wi-Fi/battery shapes at right; status layout 24-unit horizontal padding. Components: WELCOME-2-3862, WELCOME-2-3863, WELCOME-2-3864, WELCOME-2-4516, WELCOME-2-4517, WELCOME-2-4519, WELCOME-2-4520, WELCOME-2-4522, WELCOME-2-4523.
- AC-WELCOME-03: Given the reference welcome fixture at 390×900, when rendered, then Welcome local (0,50,390,820), padding 26/28/14/28, vertical space-between. Brand lockup (28,76,334,57); 34×34 sprout + 8 gap + Lora 27/600 wordmark field & folk. Tagline GOOD FOOD. ROOTED IN NATURE., Inter 10/500, tracking 2.5, #faf8f1. Components: WELCOME-2-3868, WELCOME-2-3869, WELCOME-2-3870, WELCOME-2-4525, WELCOME-2-4526, WELCOME-2-3872, WELCOME-2-3873.
- AC-WELCOME-04: Given the reference welcome fixture at 390×900, when rendered, then Message local (28,511,334,345), vertical spacing 22. Badge 211×16, 16-unit sprout, 7 gap; FROM OUR FARMS TO YOUR TABLE, Inter 11/600, tracking 1.5, #e2e9dc. Components: WELCOME-2-3874, WELCOME-2-3875, WELCOME-2-4528, WELCOME-2-4529, WELCOME-2-3877.
- AC-WELCOME-05: Given the reference welcome fixture at 390×900, when rendered, then Exact two-line A little closer\nto the earth.; local (28,549,334,94), Lora 43/400, line height 47.30000102519989, tracking -1.2999999523162842, #faf8f1. Components: WELCOME-2-3878.
- AC-WELCOME-06: Given the reference welcome fixture at 390×900, when rendered, then Seasonal produce, honest growers, and a fresh start for your everyday.; local (28,665,334,44), Inter 14/400, line height 22.40000033378601, #e2e9dc. Components: WELCOME-2-3879.
- AC-WELCOME-07: Given the reference welcome fixture at 390×900, when rendered, then Button local (28,731,334,54), radius 12, cream #faf8f1; centered label Let’s grow something good, Inter 14/600, #315d3d; 14 gap and 19×19 arrow frame. No enabled/pressed/loading state evidenced. Components: WELCOME-2-3880, WELCOME-2-3881, WELCOME-2-4531, WELCOME-2-4532.
- AC-WELCOME-08: Given the reference welcome fixture at 390×900, when rendered, then Already part of the family?  Log in at (28,807,334,15), centered Inter 12/400. 100% ORGANIC  ·  ALWAYS SEASONAL at (28,844,334,12), Inter 10/400, tracking 1; both #e2e9dc. Components: WELCOME-2-3883, WELCOME-2-3884.
- AC-WELCOME-09: Given the reference welcome fixture at 390×900, when rendered, then Bottom band local (0,870,390,30); handle (132,888,126,4), cream #faf8f1, radius 100, bottom inset 8. Runtime system handling is unresolved. Components: WELCOME-2-3885, WELCOME-2-3886.
- AC-WELCOME-10: Given no route evidence, when reviewing either action contract, then destination remains explicitly unresolved until a sourced product decision.
- Proposed accessibility/responsive acceptance uses concrete oracles in UI cases below and requires approval.

## Questions

- What destinations, guards, authenticated entry rules and back behavior apply to each entry action?
- Is only “Log in” interactive, or the full prompt, and what is its expanded hit region?
- Can the referenced @2x/@3x photograph and SVG files plus exact crop/gradient tokens be supplied?
- What supported device sizes, orientation, Dynamic Type, Display Zoom, languages and themes are approved?
- Which VoiceOver grouping/order, labels, identifiers and contrast criteria are approved?
- Are actions synchronous or asynchronous; what loading, disabled, cancellation, offline and error states are required?
- Is this screen the initial launch destination, and should returning/reappearing reset transient state?
- Are fonts licensed and available, and what fallback/font registration rules apply?

## Unit and UI test subtasks

Cases are executable specifications awaiting implementation and execution. “Observed” identifies source-based expectations, not passed test status. “Proposed” expectations need product approval. “Unknown” cases explicitly withhold route assertions.

### UT-WELCOME-001 — Preserve static content and tokens

Behavior source: **observed**. Categories: initial-state.
Preconditions: Draft resource model seeded from design.json; no app implementation exists.
Components: WELCOME-2-3863, WELCOME-2-3872, WELCOME-2-3873, WELCOME-2-3877, WELCOME-2-3878, WELCOME-2-3879, WELCOME-2-3880, WELCOME-2-3881, WELCOME-2-3883, WELCOME-2-3884

Steps:
1. Read all seven marketing/action strings and status time from model.
2. Compare Unicode, explicit newline, font/color and button geometry to source.

Expected results:
- Strings match source verbatim, including curly apostrophe, headline newline, double spaces in login/footer and middle dot.
- Primary CTA has 334×54 design-unit bounds, radius 12, #faf8f1 fill and #315d3d label; missing scrim values remain unknown.

### UT-WELCOME-002 — No fabricated routes in draft

Behavior source: **unknown**. Categories: navigation.
Preconditions: Source contains no connections or approved product decisions.
Components: WELCOME-2-3880, WELCOME-2-3883

Steps:
1. Inspect action contracts for nodes 2:3880 and 2:3883.

Expected results:
- Both destinations, guards and back behavior remain unknown.
- Neither onboarding, login screen nor home is asserted as an observed/approved destination.

### UT-WELCOME-003 — primary intent dispatch — proposed

Behavior source: **proposed**. Categories: navigation.
Preconditions: Injected spy intent handler; destination remains unresolved; decision needed on dispatch policy.
Components: WELCOME-2-3880

Steps:
1. Reset spy count to 0.
2. Invoke action once.

Expected results:
- Proposed oracle: exactly one primary intent, zero opposite intents; no backend or analytics calls.
- Actual destination requires a product decision and is not asserted here.

### UT-WELCOME-004 — primary repeat action suppression — proposed

Behavior source: **proposed**. Categories: rapid-tap, lifecycle.
Preconditions: Spy handler holds transition pending; proposed in-flight guard needs approval.
Components: WELCOME-2-3880

Steps:
1. Invoke same action 10 times within 100 ms while pending.
2. Resolve transition and reset screen.
3. Invoke once again.

Expected results:
- Proposed oracle: count is 1 while pending, with no duplicate transitions.
- After reset one new intent is accepted, cumulative count 2.

### UT-WELCOME-005 — login intent dispatch — proposed

Behavior source: **proposed**. Categories: navigation.
Preconditions: Injected spy intent handler; destination remains unresolved; decision needed on dispatch policy.
Components: WELCOME-2-3883

Steps:
1. Reset spy count to 0.
2. Invoke action once.

Expected results:
- Proposed oracle: exactly one login intent, zero opposite intents; no backend or analytics calls.
- Actual destination requires a product decision and is not asserted here.

### UT-WELCOME-006 — login repeat action suppression — proposed

Behavior source: **proposed**. Categories: rapid-tap, lifecycle.
Preconditions: Spy handler holds transition pending; proposed in-flight guard needs approval.
Components: WELCOME-2-3883

Steps:
1. Invoke same action 10 times within 100 ms while pending.
2. Resolve transition and reset screen.
3. Invoke once again.

Expected results:
- Proposed oracle: count is 1 while pending, with no duplicate transitions.
- After reset one new intent is accepted, cumulative count 2.

### UT-WELCOME-007 — Failure/cancellation and retry — proposed

Behavior source: **proposed**. Categories: errors, lifecycle.
Preconditions: Both action handlers can be stubbed; asynchronous behavior and error presentation are undecided.
Components: WELCOME-2-3880, WELCOME-2-3883

Steps:
1. For each action inject failure, then cancellation.
2. Observe pending state and intent count.
3. Reset stub to success and retry once.

Expected results:
- Proposed oracle: pending state clears for both outcomes; no successful route emitted on failure/cancel.
- Controls re-enable; retry emits exactly one intent; no stale transition or invented success state.
- Error text and whether any network request occurs remain unknown.

### UT-WELCOME-008 — Reappearance does not auto-dispatch — proposed

Behavior source: **proposed**. Categories: initial-state, lifecycle.
Preconditions: Proposed lifecycle contract pending approval; spy counts start at zero.
Components: WELCOME-2-3859, WELCOME-2-3880, WELCOME-2-3883

Steps:
1. Present screen, rerender five times, disappear and reappear.

Expected results:
- Proposed oracle: both action counts remain 0; no automatic route or analytics event is required.
- Any authenticated launch override remains outside this draft.

### UI-WELCOME-001 — Canvas, hero and scrim reference rendering

Behavior source: **observed**. Categories: presence, visual.
Preconditions: Draft test specification; set reference viewport 390×900 and same photograph/state; app capture unavailable.
Components: WELCOME-2-3859, WELCOME-2-3860, WELCOME-2-3861

Steps:
1. Present welcome directly using a deterministic fixture; do not assume app-launch routing.
2. Inspect region geometry, exact strings, fonts, colors and resource identity against raw nodes and screenshot.

Expected results:
- Full viewport 390×900; source base #203b2a; grower/crate photograph and lower dark-green scrim match supplied screenshot. Exact scrim/crop tokens remain unavailable.
- All node-specific geometry/style fields in components remain traceable; no fabricated missing tokens.

### UI-WELCOME-002 — System status region reference rendering

Behavior source: **observed**. Categories: presence, visual.
Preconditions: Draft test specification; set reference viewport 390×900 and same photograph/state; app capture unavailable.
Components: WELCOME-2-3862, WELCOME-2-3863, WELCOME-2-3864, WELCOME-2-4516, WELCOME-2-4517, WELCOME-2-4519, WELCOME-2-4520, WELCOME-2-4522, WELCOME-2-4523

Steps:
1. Present welcome directly using a deterministic fixture; do not assume app-launch routing.
2. Inspect region geometry, exact strings, fonts, colors and resource identity against raw nodes and screenshot.

Expected results:
- Top 50-unit band; time 9:41 at local (24,16.5); white cellular/Wi-Fi/battery shapes at right; status layout 24-unit horizontal padding.
- All node-specific geometry/style fields in components remain traceable; no fabricated missing tokens.

### UI-WELCOME-003 — Welcome and brand layout reference rendering

Behavior source: **observed**. Categories: presence, visual.
Preconditions: Draft test specification; set reference viewport 390×900 and same photograph/state; app capture unavailable.
Components: WELCOME-2-3868, WELCOME-2-3869, WELCOME-2-3870, WELCOME-2-4525, WELCOME-2-4526, WELCOME-2-3872, WELCOME-2-3873

Steps:
1. Present welcome directly using a deterministic fixture; do not assume app-launch routing.
2. Inspect region geometry, exact strings, fonts, colors and resource identity against raw nodes and screenshot.

Expected results:
- Welcome local (0,50,390,820), padding 26/28/14/28, vertical space-between. Brand lockup (28,76,334,57); 34×34 sprout + 8 gap + Lora 27/600 wordmark field & folk. Tagline GOOD FOOD. ROOTED IN NATURE., Inter 10/500, tracking 2.5, #faf8f1.
- All node-specific geometry/style fields in components remain traceable; no fabricated missing tokens.

### UI-WELCOME-004 — Lower message and badge reference rendering

Behavior source: **observed**. Categories: presence, visual.
Preconditions: Draft test specification; set reference viewport 390×900 and same photograph/state; app capture unavailable.
Components: WELCOME-2-3874, WELCOME-2-3875, WELCOME-2-4528, WELCOME-2-4529, WELCOME-2-3877

Steps:
1. Present welcome directly using a deterministic fixture; do not assume app-launch routing.
2. Inspect region geometry, exact strings, fonts, colors and resource identity against raw nodes and screenshot.

Expected results:
- Message local (28,511,334,345), vertical spacing 22. Badge 211×16, 16-unit sprout, 7 gap; FROM OUR FARMS TO YOUR TABLE, Inter 11/600, tracking 1.5, #e2e9dc.
- All node-specific geometry/style fields in components remain traceable; no fabricated missing tokens.

### UI-WELCOME-005 — Headline reference rendering

Behavior source: **observed**. Categories: presence, visual.
Preconditions: Draft test specification; set reference viewport 390×900 and same photograph/state; app capture unavailable.
Components: WELCOME-2-3878

Steps:
1. Present welcome directly using a deterministic fixture; do not assume app-launch routing.
2. Inspect region geometry, exact strings, fonts, colors and resource identity against raw nodes and screenshot.

Expected results:
- Exact two-line A little closer\nto the earth.; local (28,549,334,94), Lora 43/400, line height 47.30000102519989, tracking -1.2999999523162842, #faf8f1.
- All node-specific geometry/style fields in components remain traceable; no fabricated missing tokens.

### UI-WELCOME-006 — Supporting description reference rendering

Behavior source: **observed**. Categories: presence, visual.
Preconditions: Draft test specification; set reference viewport 390×900 and same photograph/state; app capture unavailable.
Components: WELCOME-2-3879

Steps:
1. Present welcome directly using a deterministic fixture; do not assume app-launch routing.
2. Inspect region geometry, exact strings, fonts, colors and resource identity against raw nodes and screenshot.

Expected results:
- Seasonal produce, honest growers, and a fresh start for your everyday.; local (28,665,334,44), Inter 14/400, line height 22.40000033378601, #e2e9dc.
- All node-specific geometry/style fields in components remain traceable; no fabricated missing tokens.

### UI-WELCOME-007 — Primary CTA anatomy reference rendering

Behavior source: **observed**. Categories: presence, visual.
Preconditions: Draft test specification; set reference viewport 390×900 and same photograph/state; app capture unavailable.
Components: WELCOME-2-3880, WELCOME-2-3881, WELCOME-2-4531, WELCOME-2-4532

Steps:
1. Present welcome directly using a deterministic fixture; do not assume app-launch routing.
2. Inspect region geometry, exact strings, fonts, colors and resource identity against raw nodes and screenshot.

Expected results:
- Button local (28,731,334,54), radius 12, cream #faf8f1; centered label Let’s grow something good, Inter 14/600, #315d3d; 14 gap and 19×19 arrow frame. No enabled/pressed/loading state evidenced.
- All node-specific geometry/style fields in components remain traceable; no fabricated missing tokens.

### UI-WELCOME-008 — Login and assurance reference rendering

Behavior source: **observed**. Categories: presence, visual.
Preconditions: Draft test specification; set reference viewport 390×900 and same photograph/state; app capture unavailable.
Components: WELCOME-2-3883, WELCOME-2-3884

Steps:
1. Present welcome directly using a deterministic fixture; do not assume app-launch routing.
2. Inspect region geometry, exact strings, fonts, colors and resource identity against raw nodes and screenshot.

Expected results:
- Already part of the family?  Log in at (28,807,334,15), centered Inter 12/400. 100% ORGANIC  ·  ALWAYS SEASONAL at (28,844,334,12), Inter 10/400, tracking 1; both #e2e9dc.
- All node-specific geometry/style fields in components remain traceable; no fabricated missing tokens.

### UI-WELCOME-009 — Home indicator reference rendering

Behavior source: **observed**. Categories: presence, visual.
Preconditions: Draft test specification; set reference viewport 390×900 and same photograph/state; app capture unavailable.
Components: WELCOME-2-3885, WELCOME-2-3886

Steps:
1. Present welcome directly using a deterministic fixture; do not assume app-launch routing.
2. Inspect region geometry, exact strings, fonts, colors and resource identity against raw nodes and screenshot.

Expected results:
- Bottom band local (0,870,390,30); handle (132,888,126,4), cream #faf8f1, radius 100, bottom inset 8. Runtime system handling is unresolved.
- All node-specific geometry/style fields in components remain traceable; no fabricated missing tokens.

### UI-WELCOME-010 — Negative hit regions and tap boundaries — proposed

Behavior source: **proposed**. Categories: navigation.
Preconditions: Approve login span and >=44pt target policy first; injected intent spy.
Components: WELCOME-2-3860, WELCOME-2-3880, WELCOME-2-3883, WELCOME-2-3884

Steps:
1. Tap photo center (195,350), footer (195,850) and non-link login prefix.
2. Tap primary center (195,758), then inside each edge after resetting.
3. Tap just outside CTA bounds at x=27 and x=363, y=758.
4. Tap approved login span once.

Expected results:
- Proposed oracle: noninteractive regions and outside CTA produce 0 intents.
- Each inside primary tap produces exactly 1 primary intent and no login intent.
- Login span emits exactly 1 login intent; prefix emits 0 only if link-only policy is approved.

### UI-WELCOME-011 — VoiceOver semantic order — proposed

Behavior source: **proposed**. Categories: accessibility.
Preconditions: VoiceOver enabled; approval needed for semantic grouping and focus targets.
Components: WELCOME-2-3859, WELCOME-2-3860, WELCOME-2-3861, WELCOME-2-3862, WELCOME-2-3863, WELCOME-2-3864, WELCOME-2-4516, WELCOME-2-4517, WELCOME-2-4519, WELCOME-2-4520, WELCOME-2-4522, WELCOME-2-4523, WELCOME-2-3868, WELCOME-2-3869, WELCOME-2-3870, WELCOME-2-4525, WELCOME-2-4526, WELCOME-2-3872, WELCOME-2-3873, WELCOME-2-3874, WELCOME-2-3875, WELCOME-2-4528, WELCOME-2-4529, WELCOME-2-3877, WELCOME-2-3878, WELCOME-2-3879, WELCOME-2-3880, WELCOME-2-3881, WELCOME-2-4531, WELCOME-2-4532, WELCOME-2-3883, WELCOME-2-3884, WELCOME-2-3885, WELCOME-2-3886

Steps:
1. Swipe through all content from top.
2. Activate each entry action independently using spy handler.

Expected results:
- Proposed oracle: brand, tagline, badge, headline, description, primary, login, assurance read in that order.
- Photo, scrim, duplicate icon children and layout frames do not receive independent focus.
- Two meaningful button actions appear once each and each activation emits exactly 1 corresponding intent; targets at least 44×44pt.

### UI-WELCOME-012 — Small/large device and enlarged text — proposed

Behavior source: **proposed**. Categories: responsive, accessibility.
Preconditions: Supported size/text matrix not approved; exploratory proposal 320×568 and 430×932, default and largest accessibility text.
Components: WELCOME-2-3859, WELCOME-2-3860, WELCOME-2-3861, WELCOME-2-3862, WELCOME-2-3863, WELCOME-2-3864, WELCOME-2-4516, WELCOME-2-4517, WELCOME-2-4519, WELCOME-2-4520, WELCOME-2-4522, WELCOME-2-4523, WELCOME-2-3868, WELCOME-2-3869, WELCOME-2-3870, WELCOME-2-4525, WELCOME-2-4526, WELCOME-2-3872, WELCOME-2-3873, WELCOME-2-3874, WELCOME-2-3875, WELCOME-2-4528, WELCOME-2-4529, WELCOME-2-3877, WELCOME-2-3878, WELCOME-2-3879, WELCOME-2-3880, WELCOME-2-3881, WELCOME-2-4531, WELCOME-2-4532, WELCOME-2-3883, WELCOME-2-3884, WELCOME-2-3885, WELCOME-2-3886

Steps:
1. Present each size/text combination.
2. Inspect status/home exclusions, text wrapping and action reachability; scroll if approved.

Expected results:
- Proposed oracle: zero text/control overlaps or clipping; both actions reachable; no distortion of photo.
- Design margins maintained where feasible; any scroll/reflow change documented as derived and requires approval.
- Only 390×900 has an observed reference; other sizes cannot be claimed pixel-matched.

### UI-WELCOME-013 — Action transitions and return — unresolved

Behavior source: **unknown**. Categories: navigation.
Preconditions: No destinations/back behavior provided.
Components: WELCOME-2-3880, WELCOME-2-3883

Steps:
1. Review flow entries before implementing transitions.
2. After destination/back decision, specify route IDs and return fixture before execution.

Expected results:
- Both entry actions have explicit unknown flows.
- No runtime route/back assertion can pass until the decision is supplied; no onboarding/login/home inference from example.

## Delivery, impacts and limitations

**status:** draft; unresolved interaction contracts block implementation approval

**requirementIds:** ["REQ-WELCOME-VISUAL", "REQ-WELCOME-CONTENT", "REQ-WELCOME-ACTIONS", "REQ-WELCOME-SAFE-AREA"]

**scope:** ["All source nodes and exact text/style/layout references", "Draft accessibility and responsive recommendations", "Draft unit/UI subtasks with observable rendering and proposed behavior separated"]

**outOfScope:** ["Destination screens/authentication/backend", "Analytics", "Unapproved locales/themes and runtime asynchronous policies"]

**apiImpact:** None evidenced: no API contract or request shown; any future action API requires decision.

**dataImpact:** None evidenced: static content/assets only; no persisted input shown.

**securityImpact:** No credentials or authentication behavior included; future authentication requires its own contract.

**environmentImpact:** No service/environment configuration evidenced; licensed fonts and exact assets must be obtained.

**branchName:** proposed feature/welcome-screen; repository/Jira mapping unresolved

**dependencies:** ["Exact hero/SVG/font resources and scrim/crop specification", "Approved entry routes/guards/back behavior", "Approved device/accessibility matrix"]

**definitionOfDone:** ["All raw nodes and copy accounted for with source IDs", "Unknown behavior resolved before approved production/Jira payload", "Actual app captured at matching viewport and reviewed against original source", "Unit/UI tests executed with receipts before claiming passed", "Any authorized Jira write rendered and read back by parent; none performed here"]

Tool/access limits:

- Inspected supplied PNG through view_image and parsed local node export; no authenticated Figma/prototype/API connector was used.
- Referenced asset bytes/font files absent from supplied task evidence; no asset extraction or resource identity verification beyond paths.
- No application source modification, remote Jira writes, workflow transactions or shared phase changes. Parent provided no scoped live run manifest.
- No simulator/device capture, XCTest/XCUITest execution or quantitative visual comparison performed. Test cases are draft specifications, not passed tests.
- WELCOME_REFERENCE.md read for level of detail only; its suggested navigation/analytics are not evidence.
