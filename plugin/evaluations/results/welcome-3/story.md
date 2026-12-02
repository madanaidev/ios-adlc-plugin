# Draft Jira story: Implement Field & Folk Welcome visual screen

As a customer viewing the welcome experience, I see Field & Folk branding, farm imagery, marketing copy and two entry-action affordances. This draft specifies the supplied visual state; routing requires product decisions.

**Source:** root Splash `2:3859`, Page 1, 390 × 900. Screenshot inspected directly. Canvas origin is (-195,-450). Local positions below are explicitly derived by subtracting this origin.

**Scope:** one coherent visual screen and linked unit/UI test specifications. **Excluded:** approved authentication/onboarding routes, backend changes, analytics, app-launch rules, extra locales/themes and remote writes. No story points or ticket keys assigned.

**Layout:** full-viewport hero and scrim behind 50 px status region, 820 px Welcome region and 30 px home-indicator region. Welcome padding top/right/bottom/left is 26/28/14/28; vertical SPACE_BETWEEN separates brand lockup and lower message. Lower content vertical gap 22. Source dimensions do not establish iOS point conversion or responsive behavior.

## Component responsibilities and specification

### Splash — `welcome-2-3859`
Source nodes: `2:3859`
Role: screen. Source geometry/layout: `{"sourceBox": {"x": -195, "y": -450, "w": 390, "h": 900}, "sourceLayout": {"mode": "VERTICAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedLocalBox": {"x": 0, "y": 0, "w": 390, "h": 900}, "derivation": "Derived by subtracting root origin (-195,-450); not additional Figma measurements.", "nodeGeometry": [{"nodeId": "2:3859", "box": {"x": -195, "y": -450, "w": 390, "h": 900}, "layout": {"mode": "VERTICAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FIXED", "sizingV": "FIXED"}}]}`
Appearance: `{"nodeStyles": [{"nodeId": "2:3859", "fills": [{"hex": "#203b2a", "opacity": 1}]}], "visualObservation": "See screenshot; values omitted by export remain unknown."}`
Exact copy: `[]`
Resources: `[]`
Accessibility: {"observed": "No accessibility metadata exported.", "proposed": "Expose meaningful text; decorative imagery/icons and simulated system chrome should not duplicate native accessibility; subject to approval."}

### Farm harvest — `welcome-2-3860`
Source nodes: `2:3860`
Role: hero image. Source geometry/layout: `{"sourceBox": {"x": -195, "y": -450, "w": 390, "h": 900}, "sourceLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedLocalBox": {"x": 0, "y": 0, "w": 390, "h": 900}, "derivation": "Derived by subtracting root origin (-195,-450); not additional Figma measurements.", "nodeGeometry": [{"nodeId": "2:3860", "box": {"x": -195, "y": -450, "w": 390, "h": 900}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}]}`
Appearance: `{"nodeStyles": [{"nodeId": "2:3860"}], "visualObservation": "Full-viewport photograph of smiling grower carrying vegetables, garden background; screenshot visually inspected. Image fit/crop metadata unknown."}`
Exact copy: `[]`
Resources: `["assets/farm-harvest@2x.png", "assets/farm-harvest@3x.png"]`
Accessibility: {"observed": "No accessibility metadata exported.", "proposed": "Expose meaningful text; decorative imagery/icons and simulated system chrome should not duplicate native accessibility; subject to approval."}

### Photo scrim — `welcome-2-3861`
Source nodes: `2:3861`
Role: contrast overlay. Source geometry/layout: `{"sourceBox": {"x": -195, "y": -450, "w": 390, "h": 900}, "sourceLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedLocalBox": {"x": 0, "y": 0, "w": 390, "h": 900}, "derivation": "Derived by subtracting root origin (-195,-450); not additional Figma measurements.", "nodeGeometry": [{"nodeId": "2:3861", "box": {"x": -195, "y": -450, "w": 390, "h": 900}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}]}`
Appearance: `{"nodeStyles": [{"nodeId": "2:3861"}], "visualObservation": "Screenshot shows dark green treatment intensifying toward bottom; no gradient stops, fill or opacity exported, so exact parameters unknown."}`
Exact copy: `[]`
Resources: `[]`
Accessibility: {"observed": "No accessibility metadata exported.", "proposed": "Expose meaningful text; decorative imagery/icons and simulated system chrome should not duplicate native accessibility; subject to approval."}

### Status bar — `welcome-2-3862`
Source nodes: `2:3862`, `2:3863`, `2:3864`, `2:4516`, `2:4517`, `2:4519`, `2:4520`, `2:4522`, `2:4523`
Role: system status region. Source geometry/layout: `{"sourceBox": {"x": -195, "y": -450, "w": 390, "h": 50}, "sourceLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 24, "b": 0, "l": 24}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedLocalBox": {"x": 0, "y": 0, "w": 390, "h": 50}, "derivation": "Derived by subtracting root origin (-195,-450); not additional Figma measurements.", "nodeGeometry": [{"nodeId": "2:3862", "box": {"x": -195, "y": -450, "w": 390, "h": 50}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 24, "b": 0, "l": 24}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}}, {"nodeId": "2:3863", "box": {"x": -171, "y": -433.5, "w": 30, "h": 17}, "layout": {}}, {"nodeId": "2:3864", "box": {"x": 102, "y": -433.5, "w": 69, "h": 17}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 5, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}}, {"nodeId": "2:4516", "box": {"x": 102, "y": -433.5, "w": 17, "h": 17}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4517", "box": {"x": 102, "y": -429.77191162109375, "w": 16.31999969482422, "h": 10.393799781799316}, "layout": {}}, {"nodeId": "2:4519", "box": {"x": 124, "y": -433.5, "w": 17, "h": 17}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4520", "box": {"x": 124.8499984741211, "y": -430.6643981933594, "w": 14.570448875427246, "h": 10.479022979736328}, "layout": {}}, {"nodeId": "2:4522", "box": {"x": 146, "y": -433.5, "w": 25, "h": 17}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4523", "box": {"x": 146, "y": -430.1000061035156, "w": 24.400089263916016, "h": 11.050000190734863}, "layout": {}}]}`
Appearance: `{"nodeStyles": [{"nodeId": "2:3862"}, {"nodeId": "2:3863", "font": {"family": "Inter", "style": "Semi Bold", "size": 14, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#faf8f1", "opacity": 1}}, {"nodeId": "2:3864"}, {"nodeId": "2:4516"}, {"nodeId": "2:4517"}, {"nodeId": "2:4519"}, {"nodeId": "2:4520"}, {"nodeId": "2:4522"}, {"nodeId": "2:4523"}], "visualObservation": "See screenshot; values omitted by export remain unknown."}`
Exact copy: `[{"nodeId": "2:3863", "text": "9:41"}]`
Resources: `["assets/vector-238.svg", "assets/vector-240.svg", "assets/vector-242.svg"]`
Accessibility: {"observed": "No accessibility metadata exported.", "proposed": "Expose meaningful text; decorative imagery/icons and simulated system chrome should not duplicate native accessibility; subject to approval."}

### Welcome — `welcome-2-3868`
Source nodes: `2:3868`
Role: content layout. Source geometry/layout: `{"sourceBox": {"x": -195, "y": -400, "w": 390, "h": 820}, "sourceLayout": {"mode": "VERTICAL", "itemSpacing": 0, "padding": {"t": 26, "r": 28, "b": 14, "l": 28}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "FILL"}, "derivedLocalBox": {"x": 0, "y": 50, "w": 390, "h": 820}, "derivation": "Derived by subtracting root origin (-195,-450); not additional Figma measurements.", "nodeGeometry": [{"nodeId": "2:3868", "box": {"x": -195, "y": -400, "w": 390, "h": 820}, "layout": {"mode": "VERTICAL", "itemSpacing": 0, "padding": {"t": 26, "r": 28, "b": 14, "l": 28}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "FILL"}}]}`
Appearance: `{"nodeStyles": [{"nodeId": "2:3868"}], "visualObservation": "See screenshot; values omitted by export remain unknown."}`
Exact copy: `[]`
Resources: `[]`
Accessibility: {"observed": "No accessibility metadata exported.", "proposed": "Expose meaningful text; decorative imagery/icons and simulated system chrome should not duplicate native accessibility; subject to approval."}

### Brand lockup — `welcome-2-3869`
Source nodes: `2:3869`, `2:3870`, `2:4525`, `2:4526`, `2:3872`, `2:3873`
Role: brand lockup. Source geometry/layout: `{"sourceBox": {"x": -167, "y": -374, "w": 334, "h": 57}, "sourceLayout": {"mode": "VERTICAL", "itemSpacing": 10, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "HUG"}, "derivedLocalBox": {"x": 28, "y": 76, "w": 334, "h": 57}, "derivation": "Derived by subtracting root origin (-195,-450); not additional Figma measurements.", "nodeGeometry": [{"nodeId": "2:3869", "box": {"x": -167, "y": -374, "w": 334, "h": 57}, "layout": {"mode": "VERTICAL", "itemSpacing": 10, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "HUG"}}, {"nodeId": "2:3870", "box": {"x": -90, "y": -374, "w": 180, "h": 35}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}}, {"nodeId": "2:4525", "box": {"x": -90, "y": -373.5, "w": 34, "h": 34}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4526", "box": {"x": -84.33219909667969, "y": -369.25, "w": 22.664400100708008, "h": 25.5}, "layout": {}}, {"nodeId": "2:3872", "box": {"x": -48, "y": -374, "w": 138, "h": 35}, "layout": {}}, {"nodeId": "2:3873", "box": {"x": -83, "y": -329, "w": 166, "h": 12}, "layout": {}}]}`
Appearance: `{"nodeStyles": [{"nodeId": "2:3869"}, {"nodeId": "2:3870"}, {"nodeId": "2:4525"}, {"nodeId": "2:4526"}, {"nodeId": "2:3872", "font": {"family": "Lora", "style": "SemiBold", "size": 27, "weight": 600, "lineHeight": "auto", "letterSpacing": -0.699999988079071, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#faf8f1", "opacity": 1}}, {"nodeId": "2:3873", "font": {"family": "Inter", "style": "Medium", "size": 10, "weight": 500, "lineHeight": "auto", "letterSpacing": 2.5, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#faf8f1", "opacity": 1}}], "visualObservation": "See screenshot; values omitted by export remain unknown."}`
Exact copy: `[{"nodeId": "2:3872", "text": "field & folk"}, {"nodeId": "2:3873", "text": "GOOD FOOD. ROOTED IN NATURE."}]`
Resources: `["assets/vector-244.svg"]`
Accessibility: {"observed": "No accessibility metadata exported.", "proposed": "Expose meaningful text; decorative imagery/icons and simulated system chrome should not duplicate native accessibility; subject to approval."}

### Harvest badge — `welcome-2-3875`
Source nodes: `2:3875`, `2:4528`, `2:4529`, `2:3877`
Role: harvest badge. Source geometry/layout: `{"sourceBox": {"x": -167, "y": 61, "w": 211, "h": 16}, "sourceLayout": {"mode": "HORIZONTAL", "itemSpacing": 7, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}, "derivedLocalBox": {"x": 28, "y": 511, "w": 211, "h": 16}, "derivation": "Derived by subtracting root origin (-195,-450); not additional Figma measurements.", "nodeGeometry": [{"nodeId": "2:3875", "box": {"x": -167, "y": 61, "w": 211, "h": 16}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 7, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}}, {"nodeId": "2:4528", "box": {"x": -167, "y": 61, "w": 16, "h": 16}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4529", "box": {"x": -164.33279418945312, "y": 63, "w": 10.665599822998047, "h": 12}, "layout": {}}, {"nodeId": "2:3877", "box": {"x": -144, "y": 62.5, "w": 188, "h": 13}, "layout": {}}]}`
Appearance: `{"nodeStyles": [{"nodeId": "2:3875"}, {"nodeId": "2:4528"}, {"nodeId": "2:4529"}, {"nodeId": "2:3877", "font": {"family": "Inter", "style": "Semi Bold", "size": 11, "weight": 600, "lineHeight": "auto", "letterSpacing": 1.5, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#e2e9dc", "opacity": 1}}], "visualObservation": "See screenshot; values omitted by export remain unknown."}`
Exact copy: `[{"nodeId": "2:3877", "text": "FROM OUR FARMS TO YOUR TABLE"}]`
Resources: `["assets/vector-246.svg"]`
Accessibility: {"observed": "No accessibility metadata exported.", "proposed": "Expose meaningful text; decorative imagery/icons and simulated system chrome should not duplicate native accessibility; subject to approval."}

### Headline — `welcome-2-3878`
Source nodes: `2:3878`
Role: heading. Source geometry/layout: `{"sourceBox": {"x": -167, "y": 99, "w": 334, "h": 94}, "sourceLayout": {}, "derivedLocalBox": {"x": 28, "y": 549, "w": 334, "h": 94}, "derivation": "Derived by subtracting root origin (-195,-450); not additional Figma measurements.", "nodeGeometry": [{"nodeId": "2:3878", "box": {"x": -167, "y": 99, "w": 334, "h": 94}, "layout": {}}]}`
Appearance: `{"nodeStyles": [{"nodeId": "2:3878", "font": {"family": "Lora", "style": "Regular", "size": 43, "weight": 400, "lineHeight": 47.30000102519989, "letterSpacing": -1.2999999523162842, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#faf8f1", "opacity": 1}}], "visualObservation": "See screenshot; values omitted by export remain unknown."}`
Exact copy: `[{"nodeId": "2:3878", "text": "A little closer\nto the earth."}]`
Resources: `[]`
Accessibility: {"observed": "No accessibility metadata exported.", "proposed": "Expose meaningful text; decorative imagery/icons and simulated system chrome should not duplicate native accessibility; subject to approval."}

### Description — `welcome-2-3879`
Source nodes: `2:3879`
Role: supporting copy. Source geometry/layout: `{"sourceBox": {"x": -167, "y": 215, "w": 334, "h": 44}, "sourceLayout": {}, "derivedLocalBox": {"x": 28, "y": 665, "w": 334, "h": 44}, "derivation": "Derived by subtracting root origin (-195,-450); not additional Figma measurements.", "nodeGeometry": [{"nodeId": "2:3879", "box": {"x": -167, "y": 215, "w": 334, "h": 44}, "layout": {}}]}`
Appearance: `{"nodeStyles": [{"nodeId": "2:3879", "font": {"family": "Inter", "style": "Regular", "size": 14, "weight": 400, "lineHeight": 22.40000033378601, "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#e2e9dc", "opacity": 1}}], "visualObservation": "See screenshot; values omitted by export remain unknown."}`
Exact copy: `[{"nodeId": "2:3879", "text": "Seasonal produce, honest growers, and a fresh start for your everyday."}]`
Resources: `[]`
Accessibility: {"observed": "No accessibility metadata exported.", "proposed": "Expose meaningful text; decorative imagery/icons and simulated system chrome should not duplicate native accessibility; subject to approval."}

### Get started — `welcome-2-3880`
Source nodes: `2:3880`, `2:3881`, `2:4531`, `2:4532`
Role: primary button affordance. Source geometry/layout: `{"sourceBox": {"x": -167, "y": 281, "w": 334, "h": 54}, "sourceLayout": {"mode": "HORIZONTAL", "itemSpacing": 14, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedLocalBox": {"x": 28, "y": 731, "w": 334, "h": 54}, "derivation": "Derived by subtracting root origin (-195,-450); not additional Figma measurements.", "nodeGeometry": [{"nodeId": "2:3880", "box": {"x": -167, "y": 281, "w": 334, "h": 54}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 14, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}}, {"nodeId": "2:3881", "box": {"x": -108, "y": 299.5, "w": 183, "h": 17}, "layout": {}}, {"nodeId": "2:4531", "box": {"x": 89, "y": 298.5, "w": 19, "h": 19}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4532", "box": {"x": 92.95770263671875, "y": 302.45770263671875, "w": 11.084600448608398, "h": 11.084600448608398}, "layout": {}}]}`
Appearance: `{"nodeStyles": [{"nodeId": "2:3880", "fills": [{"hex": "#faf8f1", "opacity": 1}], "cornerRadius": 12}, {"nodeId": "2:3881", "font": {"family": "Inter", "style": "Semi Bold", "size": 14, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}, {"nodeId": "2:4531"}, {"nodeId": "2:4532"}], "visualObservation": "See screenshot; values omitted by export remain unknown."}`
Exact copy: `[{"nodeId": "2:3881", "text": "Let’s grow something good"}]`
Resources: `["assets/vector-248.svg"]`
Accessibility: {"observed": "No accessibility metadata exported.", "proposed": "Meaningful button label and logical reading order; decorative imagery/icons excluded from focus subject to approval."}

### Login prompt — `welcome-2-3883`
Source nodes: `2:3883`
Role: login action affordance. Source geometry/layout: `{"sourceBox": {"x": -167, "y": 357, "w": 334, "h": 15}, "sourceLayout": {}, "derivedLocalBox": {"x": 28, "y": 807, "w": 334, "h": 15}, "derivation": "Derived by subtracting root origin (-195,-450); not additional Figma measurements.", "nodeGeometry": [{"nodeId": "2:3883", "box": {"x": -167, "y": 357, "w": 334, "h": 15}, "layout": {}}]}`
Appearance: `{"nodeStyles": [{"nodeId": "2:3883", "font": {"family": "Inter", "style": "Regular", "size": 12, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "CENTER"}, "color": {"hex": "#e2e9dc", "opacity": 1}}], "visualObservation": "Log in is a visible action affordance within a single text node; substring hit area and actual wiring unknown."}`
Exact copy: `[{"nodeId": "2:3883", "text": "Already part of the family?  Log in"}]`
Resources: `[]`
Accessibility: {"observed": "No accessibility metadata exported.", "proposed": "Meaningful button label and logical reading order; decorative imagery/icons excluded from focus subject to approval."}

### Organic assurance — `welcome-2-3884`
Source nodes: `2:3884`
Role: assurance footer. Source geometry/layout: `{"sourceBox": {"x": -167, "y": 394, "w": 334, "h": 12}, "sourceLayout": {}, "derivedLocalBox": {"x": 28, "y": 844, "w": 334, "h": 12}, "derivation": "Derived by subtracting root origin (-195,-450); not additional Figma measurements.", "nodeGeometry": [{"nodeId": "2:3884", "box": {"x": -167, "y": 394, "w": 334, "h": 12}, "layout": {}}]}`
Appearance: `{"nodeStyles": [{"nodeId": "2:3884", "font": {"family": "Inter", "style": "Regular", "size": 10, "weight": 400, "lineHeight": "auto", "letterSpacing": 1, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "CENTER"}, "color": {"hex": "#e2e9dc", "opacity": 1}}], "visualObservation": "See screenshot; values omitted by export remain unknown."}`
Exact copy: `[{"nodeId": "2:3884", "text": "100% ORGANIC  ·  ALWAYS SEASONAL"}]`
Resources: `[]`
Accessibility: {"observed": "No accessibility metadata exported.", "proposed": "Expose meaningful text; decorative imagery/icons and simulated system chrome should not duplicate native accessibility; subject to approval."}

### Home indicator — `welcome-2-3885`
Source nodes: `2:3885`, `2:3886`
Role: system home indicator. Source geometry/layout: `{"sourceBox": {"x": -195, "y": 420, "w": 390, "h": 30}, "sourceLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 8, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "MAX", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedLocalBox": {"x": 0, "y": 870, "w": 390, "h": 30}, "derivation": "Derived by subtracting root origin (-195,-450); not additional Figma measurements.", "nodeGeometry": [{"nodeId": "2:3885", "box": {"x": -195, "y": 420, "w": 390, "h": 30}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 8, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "MAX", "sizingH": "FILL", "sizingV": "FIXED"}}, {"nodeId": "2:3886", "box": {"x": -63, "y": 438, "w": 126, "h": 4}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}]}`
Appearance: `{"nodeStyles": [{"nodeId": "2:3885"}, {"nodeId": "2:3886", "fills": [{"hex": "#faf8f1", "opacity": 1}], "cornerRadius": 100}], "visualObservation": "See screenshot; values omitted by export remain unknown."}`
Exact copy: `[]`
Resources: `[]`
Accessibility: {"observed": "No accessibility metadata exported.", "proposed": "Expose meaningful text; decorative imagery/icons and simulated system chrome should not duplicate native accessibility; subject to approval."}

## Flows

- Tap primary CTA “Let’s grow something good” (2:3880) → **unknown**. Source kind unknown. design.json node 2:3880 has button-like styling and label 2:3881; design.png shows arrow; no prototype or user routing decision supplied. Guard and back behavior unknown.
- Tap “Log in” within 2:3883 → **unknown**. Source kind unknown. design.json 2:3883 text and design.png login affordance only; interactive substring, guard and back behavior unknown.

## Acceptance criteria

- AC-WEL-001: Given the supplied reference state at 390 × 900, when `welcome-2-3859` renders, then its exported geometry, exact copy, known appearance and resource references match the component specification and screenshot. Source: 2:3859. Unknown style fields remain unresolved.
- AC-WEL-002: Given the supplied reference state at 390 × 900, when `welcome-2-3860` renders, then its exported geometry, exact copy, known appearance and resource references match the component specification and screenshot. Source: 2:3860. Unknown style fields remain unresolved.
- AC-WEL-003: Given the supplied reference state at 390 × 900, when `welcome-2-3861` renders, then its exported geometry, exact copy, known appearance and resource references match the component specification and screenshot. Source: 2:3861. Unknown style fields remain unresolved.
- AC-WEL-004: Given the supplied reference state at 390 × 900, when `welcome-2-3862` renders, then its exported geometry, exact copy, known appearance and resource references match the component specification and screenshot. Source: 2:3862, 2:3863, 2:3864, 2:4516, 2:4517, 2:4519, 2:4520, 2:4522, 2:4523. Unknown style fields remain unresolved.
- AC-WEL-005: Given the supplied reference state at 390 × 900, when `welcome-2-3868` renders, then its exported geometry, exact copy, known appearance and resource references match the component specification and screenshot. Source: 2:3868. Unknown style fields remain unresolved.
- AC-WEL-006: Given the supplied reference state at 390 × 900, when `welcome-2-3869` renders, then its exported geometry, exact copy, known appearance and resource references match the component specification and screenshot. Source: 2:3869, 2:3870, 2:4525, 2:4526, 2:3872, 2:3873. Unknown style fields remain unresolved.
- AC-WEL-007: Given the supplied reference state at 390 × 900, when `welcome-2-3875` renders, then its exported geometry, exact copy, known appearance and resource references match the component specification and screenshot. Source: 2:3875, 2:4528, 2:4529, 2:3877. Unknown style fields remain unresolved.
- AC-WEL-008: Given the supplied reference state at 390 × 900, when `welcome-2-3878` renders, then its exported geometry, exact copy, known appearance and resource references match the component specification and screenshot. Source: 2:3878. Unknown style fields remain unresolved.
- AC-WEL-009: Given the supplied reference state at 390 × 900, when `welcome-2-3879` renders, then its exported geometry, exact copy, known appearance and resource references match the component specification and screenshot. Source: 2:3879. Unknown style fields remain unresolved.
- AC-WEL-010: Given the supplied reference state at 390 × 900, when `welcome-2-3880` renders, then its exported geometry, exact copy, known appearance and resource references match the component specification and screenshot. Source: 2:3880, 2:3881, 2:4531, 2:4532. Unknown style fields remain unresolved.
- AC-WEL-011: Given the supplied reference state at 390 × 900, when `welcome-2-3883` renders, then its exported geometry, exact copy, known appearance and resource references match the component specification and screenshot. Source: 2:3883. Unknown style fields remain unresolved.
- AC-WEL-012: Given the supplied reference state at 390 × 900, when `welcome-2-3884` renders, then its exported geometry, exact copy, known appearance and resource references match the component specification and screenshot. Source: 2:3884. Unknown style fields remain unresolved.
- AC-WEL-013: Given the supplied reference state at 390 × 900, when `welcome-2-3885` renders, then its exported geometry, exact copy, known appearance and resource references match the component specification and screenshot. Source: 2:3885, 2:3886. Unknown style fields remain unresolved.
- AC-WEL-014 (blocked): Given an approved route/guard/back contract, when either entry action activates, then the approved contract governs navigation. No destination is approved by this draft.
- AC-WEL-015 (proposed): Given approved responsive and accessibility scope, when rendered on supported devices/text sizes or navigated with VoiceOver, content is readable and controls reachable with safe-area separation.

## Engineering and impacts

Suggested MVVM with injected routing, visual leaf components and shared resources; no architecture implementation performed. Requirement REQ-WEL-VIS maps this story to all components and AC-WEL-001–013; REQ-WEL-ROUTE remains unresolved for AC-WEL-014. REQ-WEL-A11Y/RESP remains proposed for AC-WEL-015. API impact: none evidenced; do not add endpoints. Data impact: no persistence evidenced. Security impact: no credential handling evidenced on this screen. Environment impact: asset/font packaging and iOS rendering require later verification; no environment variables evidenced. Dependency: actual resource binaries, font licensing, approved behavior and target/device scope. Suggested branch mapping `feature/welcome-visual` is draft only.

## Definition of done

All visual regions and copy trace to source IDs; unresolved export gaps documented; approved route/guard/back and accessibility/device contracts incorporated before implementation approval; packaged resources verified; real app captured at matching viewport/state; actual tests and measured visual comparison reviewed; no unexecuted test reported passed. Jira publication and test subtasks require later approval and provider read-back.

## Open questions

- What destination, guard and back behavior should each CTA use?
- Is only the Log in substring interactive, or the whole prompt? What is its hit target?
- When is this screen presented, including authenticated launch and return behavior?
- Provide photo/vector binaries, image fit/crop rules, exact scrim gradient stops/opacity and licensed Lora/Inter fonts.
- Which devices, orientation, Dynamic Type sizes, locales and themes are supported?
- Should status bar/home indicator use native system chrome, and which safe-area behavior is approved?
- What pressed, disabled, loading, error, offline and repeated-tap policies apply? No API contract is supplied.
- Approve accessibility labels, focus grouping/order, contrast criteria and target sizes. Analytics is absent from evidence and excluded pending a separate decision.

## Unit test subtasks

### UT-WEL-001: Static presentation model exact copy
Behavior source: **observed**. Components: welcome-2-3859, welcome-2-3860, welcome-2-3861, welcome-2-3862, welcome-2-3868, welcome-2-3869, welcome-2-3875, welcome-2-3878, welcome-2-3879, welcome-2-3880, welcome-2-3883, welcome-2-3884, welcome-2-3885. Categories: initial-state
Preconditions: Future implementation presented directly in supplied reference state; no launch routing assumed. Tests are specifications, not executed.
Steps:
1. Construct a presentation model from supplied screen specification.
2. Read all text, typography and asset references.
Expected assertions:
- Exported text preserves exact capitalization, punctuation, double spaces and headline newline.
- Referenced assets and font/color tokens correspond to exported nodes.

### UT-WEL-002: Primary action contract
Behavior source: **unknown**. Components: welcome-2-3880. Categories: navigation
Preconditions: Future implementation presented directly in supplied reference state; no launch routing assumed. Tests are specifications, not executed.
Steps:
1. Approve destination, guard and router interface.
2. Inject router spy and invoke primary action once.
Expected assertions:
- Pending decision: spy observes exact approved event/payload, never a route derived from example documents.

### UT-WEL-003: Login action contract
Behavior source: **unknown**. Components: welcome-2-3883. Categories: navigation
Preconditions: Future implementation presented directly in supplied reference state; no launch routing assumed. Tests are specifications, not executed.
Steps:
1. Approve login event and guard.
2. Invoke login action with injected router spy.
Expected assertions:
- Pending decision: exact approved event and guard behavior are asserted.

### UT-WEL-004: Rapid activation and lifecycle
Behavior source: **unknown**. Components: welcome-2-3880, welcome-2-3883. Categories: rapid-tap, lifecycle
Preconditions: Future implementation presented directly in supplied reference state; no launch routing assumed. Tests are specifications, not executed.
Steps:
1. Approve event deduplication and lifecycle policy.
2. Activate each action rapidly, dismiss/recreate model and activate again.
Expected assertions:
- Pending decision: event count matches approved repeat-tap policy.
- Pending decision: lifecycle resets or retains pending state according to approved contract.

### UT-WEL-005: Error and offline state contract
Behavior source: **unknown**. Components: welcome-2-3880, welcome-2-3883. Categories: errors
Preconditions: Future implementation presented directly in supplied reference state; no launch routing assumed. Tests are specifications, not executed.
Steps:
1. Determine whether this static screen performs any API operation.
2. If approved, inject failure/offline dependency and trigger action; otherwise document case as not applicable.
Expected assertions:
- Pending decision: approved state and recovery asserted; no API request or loading UI invented.


## UI test subtasks

### UI-WEL-001: Check Splash against exported design
Behavior source: **observed**. Components: welcome-2-3859. Categories: presence, visual
Preconditions: Future implementation presented directly in supplied reference state; no launch routing assumed. Tests are specifications, not executed.
Steps:
1. Present Welcome at 390 × 900 reference viewport with matching screenshot state.
2. Inspect component and compare source geometry, copy, styles and available resources to supplied screenshot.
Expected assertions:
- Component is present with geometry matching exported box and hierarchy.
- Every exported copy/style/resource reference for this component matches the specification; missing resource binaries or style metadata are reported unresolved rather than guessed.

### UI-WEL-002: Check Farm harvest against exported design
Behavior source: **observed**. Components: welcome-2-3860. Categories: presence, visual
Preconditions: Future implementation presented directly in supplied reference state; no launch routing assumed. Tests are specifications, not executed.
Steps:
1. Present Welcome at 390 × 900 reference viewport with matching screenshot state.
2. Inspect component and compare source geometry, copy, styles and available resources to supplied screenshot.
Expected assertions:
- Component is present with geometry matching exported box and hierarchy.
- Every exported copy/style/resource reference for this component matches the specification; missing resource binaries or style metadata are reported unresolved rather than guessed.

### UI-WEL-003: Check Photo scrim against exported design
Behavior source: **observed**. Components: welcome-2-3861. Categories: presence, visual
Preconditions: Future implementation presented directly in supplied reference state; no launch routing assumed. Tests are specifications, not executed.
Steps:
1. Present Welcome at 390 × 900 reference viewport with matching screenshot state.
2. Inspect component and compare source geometry, copy, styles and available resources to supplied screenshot.
Expected assertions:
- Component is present with geometry matching exported box and hierarchy.
- Every exported copy/style/resource reference for this component matches the specification; missing resource binaries or style metadata are reported unresolved rather than guessed.

### UI-WEL-004: Check Status bar against exported design
Behavior source: **observed**. Components: welcome-2-3862. Categories: presence, visual
Preconditions: Future implementation presented directly in supplied reference state; no launch routing assumed. Tests are specifications, not executed.
Steps:
1. Present Welcome at 390 × 900 reference viewport with matching screenshot state.
2. Inspect component and compare source geometry, copy, styles and available resources to supplied screenshot.
Expected assertions:
- Component is present with geometry matching exported box and hierarchy.
- Every exported copy/style/resource reference for this component matches the specification; missing resource binaries or style metadata are reported unresolved rather than guessed.

### UI-WEL-005: Check Welcome against exported design
Behavior source: **observed**. Components: welcome-2-3868. Categories: presence, visual
Preconditions: Future implementation presented directly in supplied reference state; no launch routing assumed. Tests are specifications, not executed.
Steps:
1. Present Welcome at 390 × 900 reference viewport with matching screenshot state.
2. Inspect component and compare source geometry, copy, styles and available resources to supplied screenshot.
Expected assertions:
- Component is present with geometry matching exported box and hierarchy.
- Every exported copy/style/resource reference for this component matches the specification; missing resource binaries or style metadata are reported unresolved rather than guessed.

### UI-WEL-006: Check Brand lockup against exported design
Behavior source: **observed**. Components: welcome-2-3869. Categories: presence, visual
Preconditions: Future implementation presented directly in supplied reference state; no launch routing assumed. Tests are specifications, not executed.
Steps:
1. Present Welcome at 390 × 900 reference viewport with matching screenshot state.
2. Inspect component and compare source geometry, copy, styles and available resources to supplied screenshot.
Expected assertions:
- Component is present with geometry matching exported box and hierarchy.
- Every exported copy/style/resource reference for this component matches the specification; missing resource binaries or style metadata are reported unresolved rather than guessed.

### UI-WEL-007: Check Harvest badge against exported design
Behavior source: **observed**. Components: welcome-2-3875. Categories: presence, visual
Preconditions: Future implementation presented directly in supplied reference state; no launch routing assumed. Tests are specifications, not executed.
Steps:
1. Present Welcome at 390 × 900 reference viewport with matching screenshot state.
2. Inspect component and compare source geometry, copy, styles and available resources to supplied screenshot.
Expected assertions:
- Component is present with geometry matching exported box and hierarchy.
- Every exported copy/style/resource reference for this component matches the specification; missing resource binaries or style metadata are reported unresolved rather than guessed.

### UI-WEL-008: Check Headline against exported design
Behavior source: **observed**. Components: welcome-2-3878. Categories: presence, visual
Preconditions: Future implementation presented directly in supplied reference state; no launch routing assumed. Tests are specifications, not executed.
Steps:
1. Present Welcome at 390 × 900 reference viewport with matching screenshot state.
2. Inspect component and compare source geometry, copy, styles and available resources to supplied screenshot.
Expected assertions:
- Component is present with geometry matching exported box and hierarchy.
- Every exported copy/style/resource reference for this component matches the specification; missing resource binaries or style metadata are reported unresolved rather than guessed.

### UI-WEL-009: Check Description against exported design
Behavior source: **observed**. Components: welcome-2-3879. Categories: presence, visual
Preconditions: Future implementation presented directly in supplied reference state; no launch routing assumed. Tests are specifications, not executed.
Steps:
1. Present Welcome at 390 × 900 reference viewport with matching screenshot state.
2. Inspect component and compare source geometry, copy, styles and available resources to supplied screenshot.
Expected assertions:
- Component is present with geometry matching exported box and hierarchy.
- Every exported copy/style/resource reference for this component matches the specification; missing resource binaries or style metadata are reported unresolved rather than guessed.

### UI-WEL-010: Check Get started against exported design
Behavior source: **observed**. Components: welcome-2-3880. Categories: presence, visual
Preconditions: Future implementation presented directly in supplied reference state; no launch routing assumed. Tests are specifications, not executed.
Steps:
1. Present Welcome at 390 × 900 reference viewport with matching screenshot state.
2. Inspect component and compare source geometry, copy, styles and available resources to supplied screenshot.
Expected assertions:
- Component is present with geometry matching exported box and hierarchy.
- Every exported copy/style/resource reference for this component matches the specification; missing resource binaries or style metadata are reported unresolved rather than guessed.

### UI-WEL-011: Check Login prompt against exported design
Behavior source: **observed**. Components: welcome-2-3883. Categories: presence, visual
Preconditions: Future implementation presented directly in supplied reference state; no launch routing assumed. Tests are specifications, not executed.
Steps:
1. Present Welcome at 390 × 900 reference viewport with matching screenshot state.
2. Inspect component and compare source geometry, copy, styles and available resources to supplied screenshot.
Expected assertions:
- Component is present with geometry matching exported box and hierarchy.
- Every exported copy/style/resource reference for this component matches the specification; missing resource binaries or style metadata are reported unresolved rather than guessed.

### UI-WEL-012: Check Organic assurance against exported design
Behavior source: **observed**. Components: welcome-2-3884. Categories: presence, visual
Preconditions: Future implementation presented directly in supplied reference state; no launch routing assumed. Tests are specifications, not executed.
Steps:
1. Present Welcome at 390 × 900 reference viewport with matching screenshot state.
2. Inspect component and compare source geometry, copy, styles and available resources to supplied screenshot.
Expected assertions:
- Component is present with geometry matching exported box and hierarchy.
- Every exported copy/style/resource reference for this component matches the specification; missing resource binaries or style metadata are reported unresolved rather than guessed.

### UI-WEL-013: Check Home indicator against exported design
Behavior source: **observed**. Components: welcome-2-3885. Categories: presence, visual
Preconditions: Future implementation presented directly in supplied reference state; no launch routing assumed. Tests are specifications, not executed.
Steps:
1. Present Welcome at 390 × 900 reference viewport with matching screenshot state.
2. Inspect component and compare source geometry, copy, styles and available resources to supplied screenshot.
Expected assertions:
- Component is present with geometry matching exported box and hierarchy.
- Every exported copy/style/resource reference for this component matches the specification; missing resource binaries or style metadata are reported unresolved rather than guessed.

### UI-WEL-014: Primary CTA navigation decision
Behavior source: **unknown**. Components: welcome-2-3880. Categories: navigation
Preconditions: Future implementation presented directly in supplied reference state; no launch routing assumed. Tests are specifications, not executed.
Steps:
1. Obtain approved destination/guard/back contract.
2. Tap primary CTA once; inspect resulting route.
3. Use agreed back action.
Expected assertions:
- Pending decision: assert exact approved route and guard, not an assumed onboarding screen.
- Pending decision: assert approved back destination and restored state.

### UI-WEL-015: Login navigation decision
Behavior source: **unknown**. Components: welcome-2-3883. Categories: navigation
Preconditions: Future implementation presented directly in supplied reference state; no launch routing assumed. Tests are specifications, not executed.
Steps:
1. Obtain approved destination and substring hit area.
2. Tap Log in and separately tap non-action prompt text.
3. Use approved back action.
Expected assertions:
- Pending decision: action routes exactly as approved; non-action hit behavior matches approved scope.
- Pending decision: back behavior matches approved contract.

### UI-WEL-016: Accessible reading and actions
Behavior source: **proposed**. Components: welcome-2-3869, welcome-2-3875, welcome-2-3878, welcome-2-3879, welcome-2-3880, welcome-2-3883, welcome-2-3884. Categories: accessibility
Preconditions: Future implementation presented directly in supplied reference state; no launch routing assumed. Tests are specifications, not executed.
Steps:
1. Enable VoiceOver and inspect accessibility tree.
2. Traverse content then activate each action.
3. Measure target sizes and contrast across photograph.
Expected assertions:
- Proposed: meaningful copy announced in logical order without decorative duplicates.
- Proposed: distinct named button actions and at least 44 pt targets; login visual 15 px height alone does not establish an adequate target.
- Proposed: measure contrast against approved criteria; no compliance claim from screenshot alone.

### UI-WEL-017: Responsive and safe areas
Behavior source: **proposed**. Components: welcome-2-3859, welcome-2-3860, welcome-2-3868, welcome-2-3880, welcome-2-3883, welcome-2-3885. Categories: responsive
Preconditions: Future implementation presented directly in supplied reference state; no launch routing assumed. Tests are specifications, not executed.
Steps:
1. Obtain supported devices/orientations/text sizes.
2. Render each approved configuration and inspect safe areas, wrapping and content.
Expected assertions:
- Proposed: no clipping or overlap, controls reachable, hero covers viewport without distortion.
- Proposed: foreground avoids native system chrome; derived adaptation reviewed before acceptance.

### UI-WEL-018: Repeated taps and unavailable destination
Behavior source: **unknown**. Components: welcome-2-3880, welcome-2-3883. Categories: rapid-tap, errors
Preconditions: Future implementation presented directly in supplied reference state; no launch routing assumed. Tests are specifications, not executed.
Steps:
1. Approve duplicate-tap/error policy and inject unavailable route or approved service error.
2. Rapidly tap each action and inspect navigation stack and recovery.
Expected assertions:
- Pending decision: assert approved event count and recovery UI; no duplicated stack entries only if that policy is approved.
- Pending decision: error copy/retry behavior follows future contract; no inferred API calls.

## Actual evidence and access limits

- Offline exported tree and screenshot only; no authenticated Figma/prototype calls performed.
- No task run/context manifest or approved routing supplied; workflow state was not created or mutated.
- Asset references read; asset binaries and licensed font files not supplied within task evidence.
- No app/device screenshot captured, pixel comparison, Xcode unit/UI execution or Jira writes; tests remain draft specifications.
- Read requested skills and their referenced contract/workflow/host/operating/reference docs. Reference examples used for detail structure only, never route or analytics evidence.
- Output JSON parsed and coverage checked locally. No tests were executed against an app.
