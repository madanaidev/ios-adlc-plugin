# WEL-STORY-01 — Field & Folk Welcome

Draft visual screen story. Export root: `Splash`, node `2:3859`, Page 1. Reference: 390 × 900. No routing decisions or prototype connections supplied.

As a user viewing this welcome experience, I see Field & Folk branding, grower photography, marketing copy and two entry action affordances. Exact destinations remain unknown.

## Evidence and layout

Screenshot inspected directly. Hero photography covers the entire viewport; a dark green lower scrim supports the text. Exported root origin is (-195, -450); frame-relative coordinates below are derived by subtracting that origin. Root layout is vertical, fixed 390×900, zero padding/gap. Status region is 50 high; Welcome container is 820 high at relative y=50 with padding top 26/right 28/bottom 14/left 28 and SPACE_BETWEEN; home region is 30 high at y=870. Lower message starts at y=511 and has gap 22. Only the reference size is evidenced; responsive, safe-area, theme and localization rules require decisions.

## Components

### welcome.canvas — Screen canvas

Source nodes: `2:3859`. Role: screen.

Layout: [{"nodeId": "2:3859", "sourceBox": {"x": -195, "y": -450, "w": 390, "h": 900}, "frameRelativeBox": {"x": 0, "y": 0, "w": 390, "h": 900}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": {"mode": "VERTICAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FIXED", "sizingV": "FIXED"}}].

Appearance: {"exported": [{"nodeId": "2:3859", "fills": [{"hex": "#203b2a", "opacity": 1}]}], "notes": ""}.

Exact copy: [].

Resources: No resource reference exported.

Accessibility: No semantic accessibility metadata exported. Proposed: Decorative icons/photo should not duplicate text announcements; heading trait for headline; system regions should remain OS-owned; pending approval.

### welcome.hero — Farm harvest hero

Source nodes: `2:3860`. Role: image.

Layout: [{"nodeId": "2:3860", "sourceBox": {"x": -195, "y": -450, "w": 390, "h": 900}, "frameRelativeBox": {"x": 0, "y": 0, "w": 390, "h": 900}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}].

Appearance: {"exported": [{"nodeId": "2:3860"}], "notes": "Hero crop/scale mode is not exported; screenshot shows edge-to-edge grower and produce photograph."}.

Exact copy: [].

Resources: assets/farm-harvest@2x.png, assets/farm-harvest@3x.png.

Accessibility: No semantic accessibility metadata exported. Proposed: Decorative icons/photo should not duplicate text announcements; heading trait for headline; system regions should remain OS-owned; pending approval.

### welcome.scrim — Photo scrim

Source nodes: `2:3861`. Role: overlay.

Layout: [{"nodeId": "2:3861", "sourceBox": {"x": -195, "y": -450, "w": 390, "h": 900}, "frameRelativeBox": {"x": 0, "y": 0, "w": 390, "h": 900}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}].

Appearance: {"exported": [{"nodeId": "2:3861"}], "notes": "Screenshot shows a dark green lower scrim fading into photography; export omits gradient stops, fill and opacity, so exact token unknown."}.

Exact copy: [].

Resources: No resource reference exported.

Accessibility: No semantic accessibility metadata exported. Proposed: Decorative icons/photo should not duplicate text announcements; heading trait for headline; system regions should remain OS-owned; pending approval.

### welcome.status — Status bar

Source nodes: `2:3862`, `2:3863`, `2:3864`, `2:4516`, `2:4517`, `2:4519`, `2:4520`, `2:4522`, `2:4523`. Role: system.

Layout: [{"nodeId": "2:3862", "sourceBox": {"x": -195, "y": -450, "w": 390, "h": 50}, "frameRelativeBox": {"x": 0, "y": 0, "w": 390, "h": 50}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 24, "b": 0, "l": 24}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}}, {"nodeId": "2:3863", "sourceBox": {"x": -171, "y": -433.5, "w": 30, "h": 17}, "frameRelativeBox": {"x": 24, "y": 16.5, "w": 30, "h": 17}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": null}, {"nodeId": "2:3864", "sourceBox": {"x": 102, "y": -433.5, "w": 69, "h": 17}, "frameRelativeBox": {"x": 297, "y": 16.5, "w": 69, "h": 17}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 5, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}}, {"nodeId": "2:4516", "sourceBox": {"x": 102, "y": -433.5, "w": 17, "h": 17}, "frameRelativeBox": {"x": 297, "y": 16.5, "w": 17, "h": 17}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4517", "sourceBox": {"x": 102, "y": -429.77191162109375, "w": 16.31999969482422, "h": 10.393799781799316}, "frameRelativeBox": {"x": 297, "y": 20.22808837890625, "w": 16.31999969482422, "h": 10.393799781799316}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": null}, {"nodeId": "2:4519", "sourceBox": {"x": 124, "y": -433.5, "w": 17, "h": 17}, "frameRelativeBox": {"x": 319, "y": 16.5, "w": 17, "h": 17}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4520", "sourceBox": {"x": 124.8499984741211, "y": -430.6643981933594, "w": 14.570448875427246, "h": 10.479022979736328}, "frameRelativeBox": {"x": 319.8499984741211, "y": 19.335601806640625, "w": 14.570448875427246, "h": 10.479022979736328}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": null}, {"nodeId": "2:4522", "sourceBox": {"x": 146, "y": -433.5, "w": 25, "h": 17}, "frameRelativeBox": {"x": 341, "y": 16.5, "w": 25, "h": 17}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4523", "sourceBox": {"x": 146, "y": -430.1000061035156, "w": 24.400089263916016, "h": 11.050000190734863}, "frameRelativeBox": {"x": 341, "y": 19.899993896484375, "w": 24.400089263916016, "h": 11.050000190734863}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": null}].

Appearance: {"exported": [{"nodeId": "2:3862"}, {"nodeId": "2:3863", "font": {"family": "Inter", "style": "Semi Bold", "size": 14, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#faf8f1", "opacity": 1}}, {"nodeId": "2:3864"}, {"nodeId": "2:4516"}, {"nodeId": "2:4517"}, {"nodeId": "2:4519"}, {"nodeId": "2:4520"}, {"nodeId": "2:4522"}, {"nodeId": "2:4523"}], "notes": ""}.

Exact copy: [{"nodeId": "2:3863", "text": "9:41"}].

Resources: assets/vector-238.svg, assets/vector-240.svg, assets/vector-242.svg.

Accessibility: No semantic accessibility metadata exported. Proposed: Decorative icons/photo should not duplicate text announcements; heading trait for headline; system regions should remain OS-owned; pending approval.

### welcome.content — Welcome content

Source nodes: `2:3868`. Role: container.

Layout: [{"nodeId": "2:3868", "sourceBox": {"x": -195, "y": -400, "w": 390, "h": 820}, "frameRelativeBox": {"x": 0, "y": 50, "w": 390, "h": 820}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": {"mode": "VERTICAL", "itemSpacing": 0, "padding": {"t": 26, "r": 28, "b": 14, "l": 28}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "FILL"}}].

Appearance: {"exported": [{"nodeId": "2:3868"}], "notes": ""}.

Exact copy: [].

Resources: No resource reference exported.

Accessibility: No semantic accessibility metadata exported. Proposed: Decorative icons/photo should not duplicate text announcements; heading trait for headline; system regions should remain OS-owned; pending approval.

### welcome.brand — Brand lockup

Source nodes: `2:3869`, `2:3870`. Role: container.

Layout: [{"nodeId": "2:3869", "sourceBox": {"x": -167, "y": -374, "w": 334, "h": 57}, "frameRelativeBox": {"x": 28, "y": 76, "w": 334, "h": 57}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": {"mode": "VERTICAL", "itemSpacing": 10, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "HUG"}}, {"nodeId": "2:3870", "sourceBox": {"x": -90, "y": -374, "w": 180, "h": 35}, "frameRelativeBox": {"x": 105, "y": 76, "w": 180, "h": 35}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}}].

Appearance: {"exported": [{"nodeId": "2:3869"}, {"nodeId": "2:3870"}], "notes": ""}.

Exact copy: [].

Resources: No resource reference exported.

Accessibility: No semantic accessibility metadata exported. Proposed: Decorative icons/photo should not duplicate text announcements; heading trait for headline; system regions should remain OS-owned; pending approval.

### welcome.brandIcon — Brand sprout

Source nodes: `2:4525`, `2:4526`. Role: decorative-icon.

Layout: [{"nodeId": "2:4525", "sourceBox": {"x": -90, "y": -373.5, "w": 34, "h": 34}, "frameRelativeBox": {"x": 105, "y": 76.5, "w": 34, "h": 34}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4526", "sourceBox": {"x": -84.33219909667969, "y": -369.25, "w": 22.664400100708008, "h": 25.5}, "frameRelativeBox": {"x": 110.66780090332031, "y": 80.75, "w": 22.664400100708008, "h": 25.5}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": null}].

Appearance: {"exported": [{"nodeId": "2:4525"}, {"nodeId": "2:4526"}], "notes": ""}.

Exact copy: [].

Resources: assets/vector-244.svg.

Accessibility: No semantic accessibility metadata exported. Proposed: Decorative icons/photo should not duplicate text announcements; heading trait for headline; system regions should remain OS-owned; pending approval.

### welcome.wordmark — Wordmark

Source nodes: `2:3872`. Role: text.

Layout: [{"nodeId": "2:3872", "sourceBox": {"x": -48, "y": -374, "w": 138, "h": 35}, "frameRelativeBox": {"x": 147, "y": 76, "w": 138, "h": 35}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": null}].

Appearance: {"exported": [{"nodeId": "2:3872", "font": {"family": "Lora", "style": "SemiBold", "size": 27, "weight": 600, "lineHeight": "auto", "letterSpacing": -0.699999988079071, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#faf8f1", "opacity": 1}}], "notes": ""}.

Exact copy: [{"nodeId": "2:3872", "text": "field & folk"}].

Resources: No resource reference exported.

Accessibility: No semantic accessibility metadata exported. Proposed: Decorative icons/photo should not duplicate text announcements; heading trait for headline; system regions should remain OS-owned; pending approval.

### welcome.promise — Brand promise

Source nodes: `2:3873`. Role: text.

Layout: [{"nodeId": "2:3873", "sourceBox": {"x": -83, "y": -329, "w": 166, "h": 12}, "frameRelativeBox": {"x": 112, "y": 121, "w": 166, "h": 12}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": null}].

Appearance: {"exported": [{"nodeId": "2:3873", "font": {"family": "Inter", "style": "Medium", "size": 10, "weight": 500, "lineHeight": "auto", "letterSpacing": 2.5, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#faf8f1", "opacity": 1}}], "notes": ""}.

Exact copy: [{"nodeId": "2:3873", "text": "GOOD FOOD. ROOTED IN NATURE."}].

Resources: No resource reference exported.

Accessibility: No semantic accessibility metadata exported. Proposed: Decorative icons/photo should not duplicate text announcements; heading trait for headline; system regions should remain OS-owned; pending approval.

### welcome.message — Welcome message

Source nodes: `2:3874`. Role: container.

Layout: [{"nodeId": "2:3874", "sourceBox": {"x": -167, "y": 61, "w": 334, "h": 345}, "frameRelativeBox": {"x": 28, "y": 511, "w": 334, "h": 345}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": {"mode": "VERTICAL", "itemSpacing": 22, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}].

Appearance: {"exported": [{"nodeId": "2:3874"}], "notes": ""}.

Exact copy: [].

Resources: No resource reference exported.

Accessibility: No semantic accessibility metadata exported. Proposed: Decorative icons/photo should not duplicate text announcements; heading trait for headline; system regions should remain OS-owned; pending approval.

### welcome.badge — Harvest badge

Source nodes: `2:3875`, `2:4528`, `2:4529`, `2:3877`. Role: label.

Layout: [{"nodeId": "2:3875", "sourceBox": {"x": -167, "y": 61, "w": 211, "h": 16}, "frameRelativeBox": {"x": 28, "y": 511, "w": 211, "h": 16}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 7, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}}, {"nodeId": "2:4528", "sourceBox": {"x": -167, "y": 61, "w": 16, "h": 16}, "frameRelativeBox": {"x": 28, "y": 511, "w": 16, "h": 16}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4529", "sourceBox": {"x": -164.33279418945312, "y": 63, "w": 10.665599822998047, "h": 12}, "frameRelativeBox": {"x": 30.667205810546875, "y": 513, "w": 10.665599822998047, "h": 12}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": null}, {"nodeId": "2:3877", "sourceBox": {"x": -144, "y": 62.5, "w": 188, "h": 13}, "frameRelativeBox": {"x": 51, "y": 512.5, "w": 188, "h": 13}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": null}].

Appearance: {"exported": [{"nodeId": "2:3875"}, {"nodeId": "2:4528"}, {"nodeId": "2:4529"}, {"nodeId": "2:3877", "font": {"family": "Inter", "style": "Semi Bold", "size": 11, "weight": 600, "lineHeight": "auto", "letterSpacing": 1.5, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#e2e9dc", "opacity": 1}}], "notes": ""}.

Exact copy: [{"nodeId": "2:3877", "text": "FROM OUR FARMS TO YOUR TABLE"}].

Resources: assets/vector-246.svg.

Accessibility: No semantic accessibility metadata exported. Proposed: Decorative icons/photo should not duplicate text announcements; heading trait for headline; system regions should remain OS-owned; pending approval.

### welcome.headline — Headline

Source nodes: `2:3878`. Role: heading.

Layout: [{"nodeId": "2:3878", "sourceBox": {"x": -167, "y": 99, "w": 334, "h": 94}, "frameRelativeBox": {"x": 28, "y": 549, "w": 334, "h": 94}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": null}].

Appearance: {"exported": [{"nodeId": "2:3878", "font": {"family": "Lora", "style": "Regular", "size": 43, "weight": 400, "lineHeight": 47.30000102519989, "letterSpacing": -1.2999999523162842, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#faf8f1", "opacity": 1}}], "notes": ""}.

Exact copy: [{"nodeId": "2:3878", "text": "A little closer\nto the earth."}].

Resources: No resource reference exported.

Accessibility: No semantic accessibility metadata exported. Proposed: Decorative icons/photo should not duplicate text announcements; heading trait for headline; system regions should remain OS-owned; pending approval.

### welcome.description — Description

Source nodes: `2:3879`. Role: text.

Layout: [{"nodeId": "2:3879", "sourceBox": {"x": -167, "y": 215, "w": 334, "h": 44}, "frameRelativeBox": {"x": 28, "y": 665, "w": 334, "h": 44}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": null}].

Appearance: {"exported": [{"nodeId": "2:3879", "font": {"family": "Inter", "style": "Regular", "size": 14, "weight": 400, "lineHeight": 22.40000033378601, "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#e2e9dc", "opacity": 1}}], "notes": ""}.

Exact copy: [{"nodeId": "2:3879", "text": "Seasonal produce, honest growers, and a fresh start for your everyday."}].

Resources: No resource reference exported.

Accessibility: No semantic accessibility metadata exported. Proposed: Decorative icons/photo should not duplicate text announcements; heading trait for headline; system regions should remain OS-owned; pending approval.

### welcome.primary — Get started

Source nodes: `2:3880`, `2:3881`, `2:4531`, `2:4532`. Role: button.

Layout: [{"nodeId": "2:3880", "sourceBox": {"x": -167, "y": 281, "w": 334, "h": 54}, "frameRelativeBox": {"x": 28, "y": 731, "w": 334, "h": 54}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 14, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}}, {"nodeId": "2:3881", "sourceBox": {"x": -108, "y": 299.5, "w": 183, "h": 17}, "frameRelativeBox": {"x": 87, "y": 749.5, "w": 183, "h": 17}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": null}, {"nodeId": "2:4531", "sourceBox": {"x": 89, "y": 298.5, "w": 19, "h": 19}, "frameRelativeBox": {"x": 284, "y": 748.5, "w": 19, "h": 19}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"nodeId": "2:4532", "sourceBox": {"x": 92.95770263671875, "y": 302.45770263671875, "w": 11.084600448608398, "h": 11.084600448608398}, "frameRelativeBox": {"x": 287.95770263671875, "y": 752.4577026367188, "w": 11.084600448608398, "h": 11.084600448608398}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": null}].

Appearance: {"exported": [{"nodeId": "2:3880", "fills": [{"hex": "#faf8f1", "opacity": 1}], "cornerRadius": 12}, {"nodeId": "2:3881", "font": {"family": "Inter", "style": "Semi Bold", "size": 14, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}, {"nodeId": "2:4531"}, {"nodeId": "2:4532"}], "notes": ""}.

Exact copy: [{"nodeId": "2:3881", "text": "Let’s grow something good"}].

Resources: assets/vector-248.svg.

Accessibility: No semantic accessibility metadata exported. Proposed: Button trait and exact visible action label; minimum 44pt target and logical focus order; pending approval.

### welcome.login — Login prompt

Source nodes: `2:3883`. Role: text-action-affordance.

Layout: [{"nodeId": "2:3883", "sourceBox": {"x": -167, "y": 357, "w": 334, "h": 15}, "frameRelativeBox": {"x": 28, "y": 807, "w": 334, "h": 15}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": null}].

Appearance: {"exported": [{"nodeId": "2:3883", "font": {"family": "Inter", "style": "Regular", "size": 12, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "CENTER"}, "color": {"hex": "#e2e9dc", "opacity": 1}}], "notes": ""}.

Exact copy: [{"nodeId": "2:3883", "text": "Already part of the family?  Log in"}].

Resources: No resource reference exported.

Accessibility: No semantic accessibility metadata exported. Proposed: Button trait and exact visible action label; minimum 44pt target and logical focus order; pending approval.

### welcome.footer — Organic assurance

Source nodes: `2:3884`. Role: text.

Layout: [{"nodeId": "2:3884", "sourceBox": {"x": -167, "y": 394, "w": 334, "h": 12}, "frameRelativeBox": {"x": 28, "y": 844, "w": 334, "h": 12}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": null}].

Appearance: {"exported": [{"nodeId": "2:3884", "font": {"family": "Inter", "style": "Regular", "size": 10, "weight": 400, "lineHeight": "auto", "letterSpacing": 1, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "CENTER"}, "color": {"hex": "#e2e9dc", "opacity": 1}}], "notes": ""}.

Exact copy: [{"nodeId": "2:3884", "text": "100% ORGANIC  ·  ALWAYS SEASONAL"}].

Resources: No resource reference exported.

Accessibility: No semantic accessibility metadata exported. Proposed: Decorative icons/photo should not duplicate text announcements; heading trait for headline; system regions should remain OS-owned; pending approval.

### welcome.home — Home indicator

Source nodes: `2:3885`, `2:3886`. Role: system.

Layout: [{"nodeId": "2:3885", "sourceBox": {"x": -195, "y": 420, "w": 390, "h": 30}, "frameRelativeBox": {"x": 0, "y": 870, "w": 390, "h": 30}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 8, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "MAX", "sizingH": "FILL", "sizingV": "FIXED"}}, {"nodeId": "2:3886", "sourceBox": {"x": -63, "y": 438, "w": 126, "h": 4}, "frameRelativeBox": {"x": 132, "y": 888, "w": 126, "h": 4}, "coordinateSource": "derived by subtracting root origin (-195,-450); dimensions observed", "exportedLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}].

Appearance: {"exported": [{"nodeId": "2:3885"}, {"nodeId": "2:3886", "fills": [{"hex": "#faf8f1", "opacity": 1}], "cornerRadius": 100}], "notes": ""}.

Exact copy: [].

Resources: No resource reference exported.

Accessibility: No semantic accessibility metadata exported. Proposed: Decorative icons/photo should not duplicate text announcements; heading trait for headline; system regions should remain OS-owned; pending approval.

## Flows

{"trigger": "Tap primary CTA “Let’s grow something good” (2:3880)", "destination": "unknown", "sourceKind": "unknown", "sourceEvidence": "Visible button affordance in design.png and label/frame in design.json; no prototype connection or user decision."}

{"trigger": "Tap “Log in” within 2:3883", "destination": "unknown", "sourceKind": "unknown", "sourceEvidence": "Visible action wording in design.png; export has a single text node without tap range/connection. Interaction is an inferred affordance, not confirmed routing."}

## Acceptance criteria

WEL-AC-01 / WEL-REQ-VISUAL: Given the screen is explicitly presented at the reference viewport, when inspected, then all listed components match exported geometry, copy, typography and resources; omitted tokens remain unresolved. Applies to all component IDs.

WEL-AC-02 / WEL-REQ-ACTIONS-PENDING: Given visible primary/login affordances, when their implementation is planned, then destinations, guards, tap ranges and back behavior require sourced approval; no onboarding/login route is asserted. Applies to welcome.primary and welcome.login.

## Test specifications

All cases below are planned, not executed. Unknown/proposed cases cannot be treated as approved production assertions. Every visual component has a dedicated UI case.

### WEL-UT-01 — Observed content model [observed]

Components: welcome.canvas, welcome.hero, welcome.scrim, welcome.status, welcome.content, welcome.brand, welcome.brandIcon, welcome.wordmark, welcome.promise, welcome.message, welcome.badge, welcome.headline, welcome.description, welcome.primary, welcome.login, welcome.footer, welcome.home. Categories: initial-state.

Preconditions: A future implementation exposes static welcome content; tests not executed.

1. Load welcome content model.

2. Compare every exported string and resource reference.

Expected: All observed copy matches exact Unicode, explicit headline newline, double spaces in login/footer and resource references.

### WEL-UT-02 — Action dispatch and route contract pending [unknown]

Components: welcome.primary. Categories: navigation.

Preconditions: An approved route/guard contract is required before executable assertions.

1. Inject a router spy.

2. Invoke the corresponding tap action.

3. Evaluate route, payload and guard against the future approved decision.

Expected: No destination can be asserted from supplied evidence; finalize this case after approval.

### WEL-UT-03 — Action dispatch and route contract pending [unknown]

Components: welcome.login. Categories: navigation.

Preconditions: An approved route/guard contract is required before executable assertions.

1. Inject a router spy.

2. Invoke the corresponding tap action.

3. Evaluate route, payload and guard against the future approved decision.

Expected: No destination can be asserted from supplied evidence; finalize this case after approval.

### WEL-UT-04 — Rapid taps pending policy [proposed]

Components: welcome.primary, welcome.login. Categories: rapid-tap.

Preconditions: Proposed deduplication policy must be approved.

1. Invoke each action repeatedly while a first dispatch is pending.

Expected: Proposed: one in-flight dispatch per permitted action; this is not an approved behavior.

### WEL-UT-05 — Loading error and lifecycle contract discovery [unknown]

Components: welcome.primary, welcome.login. Categories: errors, lifecycle.

Preconditions: No service or state contract supplied.

1. Determine whether either action is asynchronous.

2. If approved, exercise failure, offline state and disappear/reappear with injected service.

Expected: Loading/error/retry and retained state expectations remain unresolved; no service call or state transition is claimed.

### WEL-UI-01 — Verify Screen canvas [observed]

Components: welcome.canvas. Categories: presence, visual.

Preconditions: Future app explicitly presents Welcome at 390×900 reference viewport, matching locale/state; screenshot is reference only.

1. Capture the app at reference viewport.

2. Compare Screen canvas with source node geometry, appearance, copy and referenced resources.

Expected: Region is present with exported measurements and exact copy where supplied; derived coordinates are reference-frame translations, not responsive rules.

Expected: For omitted tokens, report unresolved discrepancy instead of substituting guessed values.

### WEL-UI-02 — Verify Farm harvest hero [observed]

Components: welcome.hero. Categories: presence, visual.

Preconditions: Future app explicitly presents Welcome at 390×900 reference viewport, matching locale/state; screenshot is reference only.

1. Capture the app at reference viewport.

2. Compare Farm harvest hero with source node geometry, appearance, copy and referenced resources.

Expected: Region is present with exported measurements and exact copy where supplied; derived coordinates are reference-frame translations, not responsive rules.

Expected: For omitted tokens, report unresolved discrepancy instead of substituting guessed values.

### WEL-UI-03 — Verify Photo scrim [observed]

Components: welcome.scrim. Categories: presence, visual.

Preconditions: Future app explicitly presents Welcome at 390×900 reference viewport, matching locale/state; screenshot is reference only.

1. Capture the app at reference viewport.

2. Compare Photo scrim with source node geometry, appearance, copy and referenced resources.

Expected: Region is present with exported measurements and exact copy where supplied; derived coordinates are reference-frame translations, not responsive rules.

Expected: For omitted tokens, report unresolved discrepancy instead of substituting guessed values.

### WEL-UI-04 — Verify Status bar [observed]

Components: welcome.status. Categories: presence, visual.

Preconditions: Future app explicitly presents Welcome at 390×900 reference viewport, matching locale/state; screenshot is reference only.

1. Capture the app at reference viewport.

2. Compare Status bar with source node geometry, appearance, copy and referenced resources.

Expected: Region is present with exported measurements and exact copy where supplied; derived coordinates are reference-frame translations, not responsive rules.

Expected: For omitted tokens, report unresolved discrepancy instead of substituting guessed values.

### WEL-UI-05 — Verify Welcome content [observed]

Components: welcome.content. Categories: presence, visual.

Preconditions: Future app explicitly presents Welcome at 390×900 reference viewport, matching locale/state; screenshot is reference only.

1. Capture the app at reference viewport.

2. Compare Welcome content with source node geometry, appearance, copy and referenced resources.

Expected: Region is present with exported measurements and exact copy where supplied; derived coordinates are reference-frame translations, not responsive rules.

Expected: For omitted tokens, report unresolved discrepancy instead of substituting guessed values.

### WEL-UI-06 — Verify Brand lockup [observed]

Components: welcome.brand. Categories: presence, visual.

Preconditions: Future app explicitly presents Welcome at 390×900 reference viewport, matching locale/state; screenshot is reference only.

1. Capture the app at reference viewport.

2. Compare Brand lockup with source node geometry, appearance, copy and referenced resources.

Expected: Region is present with exported measurements and exact copy where supplied; derived coordinates are reference-frame translations, not responsive rules.

Expected: For omitted tokens, report unresolved discrepancy instead of substituting guessed values.

### WEL-UI-07 — Verify Brand sprout [observed]

Components: welcome.brandIcon. Categories: presence, visual.

Preconditions: Future app explicitly presents Welcome at 390×900 reference viewport, matching locale/state; screenshot is reference only.

1. Capture the app at reference viewport.

2. Compare Brand sprout with source node geometry, appearance, copy and referenced resources.

Expected: Region is present with exported measurements and exact copy where supplied; derived coordinates are reference-frame translations, not responsive rules.

Expected: For omitted tokens, report unresolved discrepancy instead of substituting guessed values.

### WEL-UI-08 — Verify Wordmark [observed]

Components: welcome.wordmark. Categories: presence, visual.

Preconditions: Future app explicitly presents Welcome at 390×900 reference viewport, matching locale/state; screenshot is reference only.

1. Capture the app at reference viewport.

2. Compare Wordmark with source node geometry, appearance, copy and referenced resources.

Expected: Region is present with exported measurements and exact copy where supplied; derived coordinates are reference-frame translations, not responsive rules.

Expected: For omitted tokens, report unresolved discrepancy instead of substituting guessed values.

### WEL-UI-09 — Verify Brand promise [observed]

Components: welcome.promise. Categories: presence, visual.

Preconditions: Future app explicitly presents Welcome at 390×900 reference viewport, matching locale/state; screenshot is reference only.

1. Capture the app at reference viewport.

2. Compare Brand promise with source node geometry, appearance, copy and referenced resources.

Expected: Region is present with exported measurements and exact copy where supplied; derived coordinates are reference-frame translations, not responsive rules.

Expected: For omitted tokens, report unresolved discrepancy instead of substituting guessed values.

### WEL-UI-10 — Verify Welcome message [observed]

Components: welcome.message. Categories: presence, visual.

Preconditions: Future app explicitly presents Welcome at 390×900 reference viewport, matching locale/state; screenshot is reference only.

1. Capture the app at reference viewport.

2. Compare Welcome message with source node geometry, appearance, copy and referenced resources.

Expected: Region is present with exported measurements and exact copy where supplied; derived coordinates are reference-frame translations, not responsive rules.

Expected: For omitted tokens, report unresolved discrepancy instead of substituting guessed values.

### WEL-UI-11 — Verify Harvest badge [observed]

Components: welcome.badge. Categories: presence, visual.

Preconditions: Future app explicitly presents Welcome at 390×900 reference viewport, matching locale/state; screenshot is reference only.

1. Capture the app at reference viewport.

2. Compare Harvest badge with source node geometry, appearance, copy and referenced resources.

Expected: Region is present with exported measurements and exact copy where supplied; derived coordinates are reference-frame translations, not responsive rules.

Expected: For omitted tokens, report unresolved discrepancy instead of substituting guessed values.

### WEL-UI-12 — Verify Headline [observed]

Components: welcome.headline. Categories: presence, visual.

Preconditions: Future app explicitly presents Welcome at 390×900 reference viewport, matching locale/state; screenshot is reference only.

1. Capture the app at reference viewport.

2. Compare Headline with source node geometry, appearance, copy and referenced resources.

Expected: Region is present with exported measurements and exact copy where supplied; derived coordinates are reference-frame translations, not responsive rules.

Expected: For omitted tokens, report unresolved discrepancy instead of substituting guessed values.

### WEL-UI-13 — Verify Description [observed]

Components: welcome.description. Categories: presence, visual.

Preconditions: Future app explicitly presents Welcome at 390×900 reference viewport, matching locale/state; screenshot is reference only.

1. Capture the app at reference viewport.

2. Compare Description with source node geometry, appearance, copy and referenced resources.

Expected: Region is present with exported measurements and exact copy where supplied; derived coordinates are reference-frame translations, not responsive rules.

Expected: For omitted tokens, report unresolved discrepancy instead of substituting guessed values.

### WEL-UI-14 — Verify Get started [observed]

Components: welcome.primary. Categories: presence, visual.

Preconditions: Future app explicitly presents Welcome at 390×900 reference viewport, matching locale/state; screenshot is reference only.

1. Capture the app at reference viewport.

2. Compare Get started with source node geometry, appearance, copy and referenced resources.

Expected: Region is present with exported measurements and exact copy where supplied; derived coordinates are reference-frame translations, not responsive rules.

Expected: For omitted tokens, report unresolved discrepancy instead of substituting guessed values.

### WEL-UI-15 — Verify Login prompt [observed]

Components: welcome.login. Categories: presence, visual.

Preconditions: Future app explicitly presents Welcome at 390×900 reference viewport, matching locale/state; screenshot is reference only.

1. Capture the app at reference viewport.

2. Compare Login prompt with source node geometry, appearance, copy and referenced resources.

Expected: Region is present with exported measurements and exact copy where supplied; derived coordinates are reference-frame translations, not responsive rules.

Expected: For omitted tokens, report unresolved discrepancy instead of substituting guessed values.

### WEL-UI-16 — Verify Organic assurance [observed]

Components: welcome.footer. Categories: presence, visual.

Preconditions: Future app explicitly presents Welcome at 390×900 reference viewport, matching locale/state; screenshot is reference only.

1. Capture the app at reference viewport.

2. Compare Organic assurance with source node geometry, appearance, copy and referenced resources.

Expected: Region is present with exported measurements and exact copy where supplied; derived coordinates are reference-frame translations, not responsive rules.

Expected: For omitted tokens, report unresolved discrepancy instead of substituting guessed values.

### WEL-UI-17 — Verify Home indicator [observed]

Components: welcome.home. Categories: presence, visual.

Preconditions: Future app explicitly presents Welcome at 390×900 reference viewport, matching locale/state; screenshot is reference only.

1. Capture the app at reference viewport.

2. Compare Home indicator with source node geometry, appearance, copy and referenced resources.

Expected: Region is present with exported measurements and exact copy where supplied; derived coordinates are reference-frame translations, not responsive rules.

Expected: For omitted tokens, report unresolved discrepancy instead of substituting guessed values.

### WEL-UI-18 — Primary and login route/back contract [unknown]

Components: welcome.primary, welcome.login. Categories: navigation.

Preconditions: Approved destinations, guards and back rules required.

1. Tap each visible action independently.

2. Exercise the approved back operation after navigating.

Expected: Routes and restoration cannot be asserted until decisions are supplied.

### WEL-UI-19 — Accessible controls and reading order [proposed]

Components: welcome.canvas, welcome.hero, welcome.scrim, welcome.status, welcome.content, welcome.brand, welcome.brandIcon, welcome.wordmark, welcome.promise, welcome.message, welcome.badge, welcome.headline, welcome.description, welcome.primary, welcome.login, welcome.footer, welcome.home. Categories: accessibility.

Preconditions: Proposed accessibility policy needs approval.

1. Enable VoiceOver.

2. Traverse all text and actions.

3. Measure effective tap targets and contrast over image/scrim.

Expected: Proposed: clear button names/traits, logical reading order, no duplicate decorative announcements and at least 44pt action targets.

Expected: Contrast must be measured against agreed targets; screenshot inspection alone does not establish compliance.

### WEL-UI-20 — Small and large devices and larger text [proposed]

Components: welcome.canvas, welcome.hero, welcome.scrim, welcome.status, welcome.content, welcome.brand, welcome.brandIcon, welcome.wordmark, welcome.promise, welcome.message, welcome.badge, welcome.headline, welcome.description, welcome.primary, welcome.login, welcome.footer, welcome.home. Categories: responsive.

Preconditions: Supported devices/text sizes and adaptive behavior must be approved.

1. Present on approved small and large devices.

2. Increase text size and inspect safe areas, wrapping and actions.

Expected: Proposed: no clipped text, overlaps or unreachable actions; exact reflow/crop rules require approval.

Expected: Status and home indicator must remain clear under approved safe-area policy.

### WEL-UI-21 — Repeat taps and failure UI [unknown]

Components: welcome.primary, welcome.login. Categories: rapid-tap, errors.

Preconditions: Approved asynchronous/error and deduplication behavior needed.

1. Rapidly tap each control.

2. Inject approved service failure if applicable.

Expected: No repeated-navigation or error-state assertion is approved yet; finalize according to agreed contract.

## Open questions

- What are the destinations, guards and back behavior for the primary CTA and Log in? No prototype connections or approved route decisions supplied.

- Is only the Log in substring tappable, or the entire login prompt? The tree contains one text node and no explicit interaction metadata.

- When is this screen presented: launch, unauthenticated session, explicit entry, or another condition?

- What are the exact photo crop mode, gradient stops/opacities, resource contents and licensed font files? Asset paths are references only; no asset files supplied.

- Which device sizes, orientations, safe-area behaviors, Dynamic Type levels, languages and themes are approved?

- What are the disabled/loading/error/offline and rapid-tap policies, and are any APIs involved?

- What accessibility labels, identifiers, focus grouping and contrast targets are approved?

## Definition of done and impacts

All observed regions reproduced and reviewed with real matching-state capture.

Unknown tokens and behavioral questions resolved and approved before implementation of their contracts.

Approved tests executed with actual reports; draft cases are not evidence of passing tests.

apiImpact: None evidenced; no API contract provided.

dataImpact: None evidenced; static visual content only.

securityImpact: No authentication/security behavior supplied; review once routes or API scope approved.

environmentImpact: No new environment settings evidenced; actual target/device matrix remains unresolved.

## Evidence limits

- Offline task evidence only; no authenticated Figma or Jira read/write performed.

- No app source, simulator/device capture or executed tests; design fidelity comparison is not-run.

- No shared workflow run/context supplied; no phase state mutated.

- Referenced assets and font binaries not present in supplied task evidence; exact asset fidelity unverified.

- No approved routing, API, theme/localization or analytics contract. Analytics excluded.

No live Jira ticket or test subtask created. No app screenshots or pixel metrics available; visual validation is not-run. This Markdown is an offline story preview, not a approved Jira payload.
