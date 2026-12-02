# Draft Jira story — Field & Folk welcome screen

**Status:** Reviewable offline draft; unresolved routes block strict approval/Jira gate. No tickets created.

**Story:** As a visitor viewing the welcome screen, I can read the Field & Folk message and identify the two entry actions. Their destinations require product approval.

**Scope:** Reproduce supplied node 2:3859 (Splash) and screenshot at 390×900. Each stable component below owns the named region; layout containers explain grouping. No app-launch rule, authentication/API behavior, analytics, theme/locale expansion or navigation route is approved.

## Screen specification

Coordinates below are derived screen-local coordinates by subtracting exported frame origin (-195,-450). Original boxes and all grouped descendant nodes, resources and appearance tokens are retained in result.json.

### WELCOME-canvas — Screen canvas
Source nodes: 2:3859. Role: screen.
Layout: {"source": "observed node tree", "nodes": [{"nodeId": "2:3859", "absoluteBox": {"x": -195, "y": -450, "w": 390, "h": 900}, "layout": {"mode": "VERTICAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 0, "y": 0, "w": 390, "h": 900}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}]}
Appearance: {"exported": [{"nodeId": "2:3859", "fills": [{"hex": "#203b2a", "opacity": 1}]}], "visualObservation": "See observed node properties and supplied screenshot."}
Copy: []
Resources: []
Accessibility: {"sourceKind": "unknown", "observed": "No accessibility metadata exported.", "proposal": "Decorative images/icons should be excluded from focus; content should follow logical visual reading order.", "approval": "Not approved; verify contrast, Dynamic Type and system-safe-area behavior."}

### WELCOME-hero — Farm harvest
Source nodes: 2:3860. Role: image.
Layout: {"source": "observed node tree", "nodes": [{"nodeId": "2:3860", "absoluteBox": {"x": -195, "y": -450, "w": 390, "h": 900}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 0, "y": 0, "w": 390, "h": 900}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}]}
Appearance: {"exported": [{"nodeId": "2:3860"}], "visualObservation": "Full-viewport photograph of smiling grower holding vegetables; garden and house behind. Crop/fit transform unknown."}
Copy: []
Resources: [{"nodeId": "2:3860", "path": "assets/farm-harvest@2x.png", "variants": {"2x": "assets/farm-harvest@2x.png", "3x": "assets/farm-harvest@3x.png"}, "availability": "Referenced by supplied export; original asset bytes not supplied in task evidence."}]
Accessibility: {"sourceKind": "unknown", "observed": "No accessibility metadata exported.", "proposal": "Decorative images/icons should be excluded from focus; content should follow logical visual reading order.", "approval": "Not approved; verify contrast, Dynamic Type and system-safe-area behavior."}

### WELCOME-scrim — Photo scrim
Source nodes: 2:3861. Role: overlay.
Layout: {"source": "observed node tree", "nodes": [{"nodeId": "2:3861", "absoluteBox": {"x": -195, "y": -450, "w": 390, "h": 900}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 0, "y": 0, "w": 390, "h": 900}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}]}
Appearance: {"exported": [{"nodeId": "2:3861"}], "visualObservation": "Screenshot shows translucent dark green shading increasing toward bottom; export has no fill/gradient stops. Exact stops, opacity and blend mode unknown."}
Copy: []
Resources: []
Accessibility: {"sourceKind": "unknown", "observed": "No accessibility metadata exported.", "proposal": "Decorative images/icons should be excluded from focus; content should follow logical visual reading order.", "approval": "Not approved; verify contrast, Dynamic Type and system-safe-area behavior."}

### WELCOME-status — Status bar
Source nodes: 2:3862, 2:3863, 2:3864, 2:4516, 2:4517, 2:4519, 2:4520, 2:4522, 2:4523. Role: system-region.
Layout: {"source": "observed node tree", "nodes": [{"nodeId": "2:3862", "absoluteBox": {"x": -195, "y": -450, "w": 390, "h": 50}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 24, "b": 0, "l": 24}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 0, "y": 0, "w": 390, "h": 50}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}, {"nodeId": "2:3863", "absoluteBox": {"x": -171, "y": -433.5, "w": 30, "h": 17}, "layout": null, "derivedScreenBox": {"x": 24, "y": 16.5, "w": 30, "h": 17}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}, {"nodeId": "2:3864", "absoluteBox": {"x": 102, "y": -433.5, "w": 69, "h": 17}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 5, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}, "derivedScreenBox": {"x": 297, "y": 16.5, "w": 69, "h": 17}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}, {"nodeId": "2:4516", "absoluteBox": {"x": 102, "y": -433.5, "w": 17, "h": 17}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 297, "y": 16.5, "w": 17, "h": 17}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}, {"nodeId": "2:4517", "absoluteBox": {"x": 102, "y": -429.77191162109375, "w": 16.31999969482422, "h": 10.393799781799316}, "layout": null, "derivedScreenBox": {"x": 297, "y": 20.22808837890625, "w": 16.31999969482422, "h": 10.393799781799316}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}, {"nodeId": "2:4519", "absoluteBox": {"x": 124, "y": -433.5, "w": 17, "h": 17}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 319, "y": 16.5, "w": 17, "h": 17}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}, {"nodeId": "2:4520", "absoluteBox": {"x": 124.8499984741211, "y": -430.6643981933594, "w": 14.570448875427246, "h": 10.479022979736328}, "layout": null, "derivedScreenBox": {"x": 319.8499984741211, "y": 19.335601806640625, "w": 14.570448875427246, "h": 10.479022979736328}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}, {"nodeId": "2:4522", "absoluteBox": {"x": 146, "y": -433.5, "w": 25, "h": 17}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 341, "y": 16.5, "w": 25, "h": 17}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}, {"nodeId": "2:4523", "absoluteBox": {"x": 146, "y": -430.1000061035156, "w": 24.400089263916016, "h": 11.050000190734863}, "layout": null, "derivedScreenBox": {"x": 341, "y": 19.899993896484375, "w": 24.400089263916016, "h": 11.050000190734863}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}]}
Appearance: {"exported": [{"nodeId": "2:3862"}, {"nodeId": "2:3863", "font": {"family": "Inter", "style": "Semi Bold", "size": 14, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#faf8f1", "opacity": 1}}, {"nodeId": "2:3864"}, {"nodeId": "2:4516"}, {"nodeId": "2:4517"}, {"nodeId": "2:4519"}, {"nodeId": "2:4520"}, {"nodeId": "2:4522"}, {"nodeId": "2:4523"}], "visualObservation": "See observed node properties and supplied screenshot."}
Copy: [{"nodeId": "2:3863", "text": "9:41"}]
Resources: [{"nodeId": "2:4517", "path": "assets/vector-238.svg", "variants": {}, "availability": "Referenced by supplied export; original asset bytes not supplied in task evidence."}, {"nodeId": "2:4520", "path": "assets/vector-240.svg", "variants": {}, "availability": "Referenced by supplied export; original asset bytes not supplied in task evidence."}, {"nodeId": "2:4523", "path": "assets/vector-242.svg", "variants": {}, "availability": "Referenced by supplied export; original asset bytes not supplied in task evidence."}]
Accessibility: {"sourceKind": "unknown", "observed": "No accessibility metadata exported.", "proposal": "Decorative images/icons should be excluded from focus; content should follow logical visual reading order.", "approval": "Not approved; verify contrast, Dynamic Type and system-safe-area behavior."}

### WELCOME-welcome-layout — Welcome layout
Source nodes: 2:3868. Role: layout.
Layout: {"source": "observed node tree", "nodes": [{"nodeId": "2:3868", "absoluteBox": {"x": -195, "y": -400, "w": 390, "h": 820}, "layout": {"mode": "VERTICAL", "itemSpacing": 0, "padding": {"t": 26, "r": 28, "b": 14, "l": 28}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "FILL"}, "derivedScreenBox": {"x": 0, "y": 50, "w": 390, "h": 820}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}]}
Appearance: {"exported": [{"nodeId": "2:3868"}], "visualObservation": "See observed node properties and supplied screenshot."}
Copy: []
Resources: []
Accessibility: {"sourceKind": "unknown", "observed": "No accessibility metadata exported.", "proposal": "Decorative images/icons should be excluded from focus; content should follow logical visual reading order.", "approval": "Not approved; verify contrast, Dynamic Type and system-safe-area behavior."}

### WELCOME-brand-layout — Brand lockup layout
Source nodes: 2:3869, 2:3870. Role: layout.
Layout: {"source": "observed node tree", "nodes": [{"nodeId": "2:3869", "absoluteBox": {"x": -167, "y": -374, "w": 334, "h": 57}, "layout": {"mode": "VERTICAL", "itemSpacing": 10, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "HUG"}, "derivedScreenBox": {"x": 28, "y": 76, "w": 334, "h": 57}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}, {"nodeId": "2:3870", "absoluteBox": {"x": -90, "y": -374, "w": 180, "h": 35}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}, "derivedScreenBox": {"x": 105, "y": 76, "w": 180, "h": 35}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}]}
Appearance: {"exported": [{"nodeId": "2:3869"}, {"nodeId": "2:3870"}], "visualObservation": "See observed node properties and supplied screenshot."}
Copy: []
Resources: []
Accessibility: {"sourceKind": "unknown", "observed": "No accessibility metadata exported.", "proposal": "Decorative images/icons should be excluded from focus; content should follow logical visual reading order.", "approval": "Not approved; verify contrast, Dynamic Type and system-safe-area behavior."}

### WELCOME-brand-icon — Brand sprout
Source nodes: 2:4525, 2:4526. Role: decorative-icon.
Layout: {"source": "observed node tree", "nodes": [{"nodeId": "2:4525", "absoluteBox": {"x": -90, "y": -373.5, "w": 34, "h": 34}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 105, "y": 76.5, "w": 34, "h": 34}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}, {"nodeId": "2:4526", "absoluteBox": {"x": -84.33219909667969, "y": -369.25, "w": 22.664400100708008, "h": 25.5}, "layout": null, "derivedScreenBox": {"x": 110.66780090332031, "y": 80.75, "w": 22.664400100708008, "h": 25.5}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}]}
Appearance: {"exported": [{"nodeId": "2:4525"}, {"nodeId": "2:4526"}], "visualObservation": "See observed node properties and supplied screenshot."}
Copy: []
Resources: [{"nodeId": "2:4526", "path": "assets/vector-244.svg", "variants": {}, "availability": "Referenced by supplied export; original asset bytes not supplied in task evidence."}]
Accessibility: {"sourceKind": "unknown", "observed": "No accessibility metadata exported.", "proposal": "Decorative images/icons should be excluded from focus; content should follow logical visual reading order.", "approval": "Not approved; verify contrast, Dynamic Type and system-safe-area behavior."}

### WELCOME-wordmark — Brand wordmark
Source nodes: 2:3872. Role: text.
Layout: {"source": "observed node tree", "nodes": [{"nodeId": "2:3872", "absoluteBox": {"x": -48, "y": -374, "w": 138, "h": 35}, "layout": null, "derivedScreenBox": {"x": 147, "y": 76, "w": 138, "h": 35}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}]}
Appearance: {"exported": [{"nodeId": "2:3872", "font": {"family": "Lora", "style": "SemiBold", "size": 27, "weight": 600, "lineHeight": "auto", "letterSpacing": -0.699999988079071, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#faf8f1", "opacity": 1}}], "visualObservation": "See observed node properties and supplied screenshot."}
Copy: [{"nodeId": "2:3872", "text": "field & folk"}]
Resources: []
Accessibility: {"sourceKind": "unknown", "observed": "No accessibility metadata exported.", "proposal": "Decorative images/icons should be excluded from focus; content should follow logical visual reading order.", "approval": "Not approved; verify contrast, Dynamic Type and system-safe-area behavior."}

### WELCOME-promise — Brand promise
Source nodes: 2:3873. Role: text.
Layout: {"source": "observed node tree", "nodes": [{"nodeId": "2:3873", "absoluteBox": {"x": -83, "y": -329, "w": 166, "h": 12}, "layout": null, "derivedScreenBox": {"x": 112, "y": 121, "w": 166, "h": 12}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}]}
Appearance: {"exported": [{"nodeId": "2:3873", "font": {"family": "Inter", "style": "Medium", "size": 10, "weight": 500, "lineHeight": "auto", "letterSpacing": 2.5, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#faf8f1", "opacity": 1}}], "visualObservation": "See observed node properties and supplied screenshot."}
Copy: [{"nodeId": "2:3873", "text": "GOOD FOOD. ROOTED IN NATURE."}]
Resources: []
Accessibility: {"sourceKind": "unknown", "observed": "No accessibility metadata exported.", "proposal": "Decorative images/icons should be excluded from focus; content should follow logical visual reading order.", "approval": "Not approved; verify contrast, Dynamic Type and system-safe-area behavior."}

### WELCOME-message-layout — Welcome message layout
Source nodes: 2:3874. Role: layout.
Layout: {"source": "observed node tree", "nodes": [{"nodeId": "2:3874", "absoluteBox": {"x": -167, "y": 61, "w": 334, "h": 345}, "layout": {"mode": "VERTICAL", "itemSpacing": 22, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}, "derivedScreenBox": {"x": 28, "y": 511, "w": 334, "h": 345}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}]}
Appearance: {"exported": [{"nodeId": "2:3874"}], "visualObservation": "See observed node properties and supplied screenshot."}
Copy: []
Resources: []
Accessibility: {"sourceKind": "unknown", "observed": "No accessibility metadata exported.", "proposal": "Decorative images/icons should be excluded from focus; content should follow logical visual reading order.", "approval": "Not approved; verify contrast, Dynamic Type and system-safe-area behavior."}

### WELCOME-badge-layout — Harvest badge layout
Source nodes: 2:3875. Role: layout.
Layout: {"source": "observed node tree", "nodes": [{"nodeId": "2:3875", "absoluteBox": {"x": -167, "y": 61, "w": 211, "h": 16}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 7, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}, "derivedScreenBox": {"x": 28, "y": 511, "w": 211, "h": 16}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}]}
Appearance: {"exported": [{"nodeId": "2:3875"}], "visualObservation": "See observed node properties and supplied screenshot."}
Copy: []
Resources: []
Accessibility: {"sourceKind": "unknown", "observed": "No accessibility metadata exported.", "proposal": "Decorative images/icons should be excluded from focus; content should follow logical visual reading order.", "approval": "Not approved; verify contrast, Dynamic Type and system-safe-area behavior."}

### WELCOME-badge-icon — Harvest sprout
Source nodes: 2:4528, 2:4529. Role: decorative-icon.
Layout: {"source": "observed node tree", "nodes": [{"nodeId": "2:4528", "absoluteBox": {"x": -167, "y": 61, "w": 16, "h": 16}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 28, "y": 511, "w": 16, "h": 16}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}, {"nodeId": "2:4529", "absoluteBox": {"x": -164.33279418945312, "y": 63, "w": 10.665599822998047, "h": 12}, "layout": null, "derivedScreenBox": {"x": 30.667205810546875, "y": 513, "w": 10.665599822998047, "h": 12}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}]}
Appearance: {"exported": [{"nodeId": "2:4528"}, {"nodeId": "2:4529"}], "visualObservation": "See observed node properties and supplied screenshot."}
Copy: []
Resources: [{"nodeId": "2:4529", "path": "assets/vector-246.svg", "variants": {}, "availability": "Referenced by supplied export; original asset bytes not supplied in task evidence."}]
Accessibility: {"sourceKind": "unknown", "observed": "No accessibility metadata exported.", "proposal": "Decorative images/icons should be excluded from focus; content should follow logical visual reading order.", "approval": "Not approved; verify contrast, Dynamic Type and system-safe-area behavior."}

### WELCOME-overline — Farm-to-table overline
Source nodes: 2:3877. Role: text.
Layout: {"source": "observed node tree", "nodes": [{"nodeId": "2:3877", "absoluteBox": {"x": -144, "y": 62.5, "w": 188, "h": 13}, "layout": null, "derivedScreenBox": {"x": 51, "y": 512.5, "w": 188, "h": 13}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}]}
Appearance: {"exported": [{"nodeId": "2:3877", "font": {"family": "Inter", "style": "Semi Bold", "size": 11, "weight": 600, "lineHeight": "auto", "letterSpacing": 1.5, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#e2e9dc", "opacity": 1}}], "visualObservation": "See observed node properties and supplied screenshot."}
Copy: [{"nodeId": "2:3877", "text": "FROM OUR FARMS TO YOUR TABLE"}]
Resources: []
Accessibility: {"sourceKind": "unknown", "observed": "No accessibility metadata exported.", "proposal": "Decorative images/icons should be excluded from focus; content should follow logical visual reading order.", "approval": "Not approved; verify contrast, Dynamic Type and system-safe-area behavior."}

### WELCOME-headline — Headline
Source nodes: 2:3878. Role: heading.
Layout: {"source": "observed node tree", "nodes": [{"nodeId": "2:3878", "absoluteBox": {"x": -167, "y": 99, "w": 334, "h": 94}, "layout": null, "derivedScreenBox": {"x": 28, "y": 549, "w": 334, "h": 94}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}]}
Appearance: {"exported": [{"nodeId": "2:3878", "font": {"family": "Lora", "style": "Regular", "size": 43, "weight": 400, "lineHeight": 47.30000102519989, "letterSpacing": -1.2999999523162842, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#faf8f1", "opacity": 1}}], "visualObservation": "See observed node properties and supplied screenshot."}
Copy: [{"nodeId": "2:3878", "text": "A little closer\nto the earth."}]
Resources: []
Accessibility: {"sourceKind": "unknown", "observed": "No accessibility metadata exported.", "proposal": "Decorative images/icons should be excluded from focus; content should follow logical visual reading order.", "approval": "Not approved; verify contrast, Dynamic Type and system-safe-area behavior."}

### WELCOME-description — Description
Source nodes: 2:3879. Role: text.
Layout: {"source": "observed node tree", "nodes": [{"nodeId": "2:3879", "absoluteBox": {"x": -167, "y": 215, "w": 334, "h": 44}, "layout": null, "derivedScreenBox": {"x": 28, "y": 665, "w": 334, "h": 44}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}]}
Appearance: {"exported": [{"nodeId": "2:3879", "font": {"family": "Inter", "style": "Regular", "size": 14, "weight": 400, "lineHeight": 22.40000033378601, "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#e2e9dc", "opacity": 1}}], "visualObservation": "See observed node properties and supplied screenshot."}
Copy: [{"nodeId": "2:3879", "text": "Seasonal produce, honest growers, and a fresh start for your everyday."}]
Resources: []
Accessibility: {"sourceKind": "unknown", "observed": "No accessibility metadata exported.", "proposal": "Decorative images/icons should be excluded from focus; content should follow logical visual reading order.", "approval": "Not approved; verify contrast, Dynamic Type and system-safe-area behavior."}

### WELCOME-primary — Get started
Source nodes: 2:3880, 2:3881, 2:4531, 2:4532. Role: button.
Layout: {"source": "observed node tree", "nodes": [{"nodeId": "2:3880", "absoluteBox": {"x": -167, "y": 281, "w": 334, "h": 54}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 14, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 28, "y": 731, "w": 334, "h": 54}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}, {"nodeId": "2:3881", "absoluteBox": {"x": -108, "y": 299.5, "w": 183, "h": 17}, "layout": null, "derivedScreenBox": {"x": 87, "y": 749.5, "w": 183, "h": 17}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}, {"nodeId": "2:4531", "absoluteBox": {"x": 89, "y": 298.5, "w": 19, "h": 19}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 284, "y": 748.5, "w": 19, "h": 19}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}, {"nodeId": "2:4532", "absoluteBox": {"x": 92.95770263671875, "y": 302.45770263671875, "w": 11.084600448608398, "h": 11.084600448608398}, "layout": null, "derivedScreenBox": {"x": 287.95770263671875, "y": 752.4577026367188, "w": 11.084600448608398, "h": 11.084600448608398}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}]}
Appearance: {"exported": [{"nodeId": "2:3880", "fills": [{"hex": "#faf8f1", "opacity": 1}], "cornerRadius": 12}, {"nodeId": "2:3881", "font": {"family": "Inter", "style": "Semi Bold", "size": 14, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}, {"nodeId": "2:4531"}, {"nodeId": "2:4532"}], "visualObservation": "See observed node properties and supplied screenshot."}
Copy: [{"nodeId": "2:3881", "text": "Let’s grow something good"}]
Resources: [{"nodeId": "2:4532", "path": "assets/vector-248.svg", "variants": {}, "availability": "Referenced by supplied export; original asset bytes not supplied in task evidence."}]
Accessibility: {"sourceKind": "unknown", "observed": "No accessibility metadata exported.", "proposal": "Expose an actionable accessible label matching visible action; login hit region requires decision.", "approval": "Not approved; verify contrast, Dynamic Type and system-safe-area behavior."}

### WELCOME-login — Login prompt
Source nodes: 2:3883. Role: text-action-affordance.
Layout: {"source": "observed node tree", "nodes": [{"nodeId": "2:3883", "absoluteBox": {"x": -167, "y": 357, "w": 334, "h": 15}, "layout": null, "derivedScreenBox": {"x": 28, "y": 807, "w": 334, "h": 15}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}]}
Appearance: {"exported": [{"nodeId": "2:3883", "font": {"family": "Inter", "style": "Regular", "size": 12, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "CENTER"}, "color": {"hex": "#e2e9dc", "opacity": 1}}], "visualObservation": "Centered sentence; screenshot has no independently exported link bounds or text-run styles."}
Copy: [{"nodeId": "2:3883", "text": "Already part of the family?  Log in"}]
Resources: []
Accessibility: {"sourceKind": "unknown", "observed": "No accessibility metadata exported.", "proposal": "Expose an actionable accessible label matching visible action; login hit region requires decision.", "approval": "Not approved; verify contrast, Dynamic Type and system-safe-area behavior."}

### WELCOME-footer — Organic assurance
Source nodes: 2:3884. Role: text.
Layout: {"source": "observed node tree", "nodes": [{"nodeId": "2:3884", "absoluteBox": {"x": -167, "y": 394, "w": 334, "h": 12}, "layout": null, "derivedScreenBox": {"x": 28, "y": 844, "w": 334, "h": 12}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}]}
Appearance: {"exported": [{"nodeId": "2:3884", "font": {"family": "Inter", "style": "Regular", "size": 10, "weight": 400, "lineHeight": "auto", "letterSpacing": 1, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "CENTER"}, "color": {"hex": "#e2e9dc", "opacity": 1}}], "visualObservation": "See observed node properties and supplied screenshot."}
Copy: [{"nodeId": "2:3884", "text": "100% ORGANIC  ·  ALWAYS SEASONAL"}]
Resources: []
Accessibility: {"sourceKind": "unknown", "observed": "No accessibility metadata exported.", "proposal": "Decorative images/icons should be excluded from focus; content should follow logical visual reading order.", "approval": "Not approved; verify contrast, Dynamic Type and system-safe-area behavior."}

### WELCOME-home — Home indicator
Source nodes: 2:3885, 2:3886. Role: system-region.
Layout: {"source": "observed node tree", "nodes": [{"nodeId": "2:3885", "absoluteBox": {"x": -195, "y": 420, "w": 390, "h": 30}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 8, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "MAX", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 0, "y": 870, "w": 390, "h": 30}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}, {"nodeId": "2:3886", "absoluteBox": {"x": -63, "y": 438, "w": 126, "h": 4}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenBox": {"x": 132, "y": 888, "w": 126, "h": 4}, "derivation": "Subtract frame origin (-195,-450); derived, not exported screen-local coordinates."}]}
Appearance: {"exported": [{"nodeId": "2:3885"}, {"nodeId": "2:3886", "fills": [{"hex": "#faf8f1", "opacity": 1}], "cornerRadius": 100}], "visualObservation": "See observed node properties and supplied screenshot."}
Copy: []
Resources: []
Accessibility: {"sourceKind": "unknown", "observed": "No accessibility metadata exported.", "proposal": "Decorative images/icons should be excluded from focus; content should follow logical visual reading order.", "approval": "Not approved; verify contrast, Dynamic Type and system-safe-area behavior."}

## Flows

{"trigger": "Tap “Let’s grow something good” (2:3880)", "destination": "unknown", "sourceKind": "unknown", "sourceEvidence": ["design.json nodes 2:3880, 2:3881, 2:4531, 2:4532; screenshot button affordance; no prototype connection"], "guard": "unknown", "backBehavior": "unknown"}
{"trigger": "Activate “Log in” in 2:3883", "destination": "unknown", "sourceKind": "unknown", "sourceEvidence": ["design.json node 2:3883; screenshot login affordance; no prototype connection or separate link region"], "guard": "unknown", "backBehavior": "unknown"}

## Acceptance criteria

- AC-WEL-01: Given the welcome screen is directly presented at the reference viewport, when Screen canvas renders, then its observed copy, source geometry, exported appearance and referenced resources match node(s) 2:3859. Component: WELCOME-canvas. Screenshot-only scrim details remain unresolved.
- AC-WEL-02: Given the welcome screen is directly presented at the reference viewport, when Farm harvest renders, then its observed copy, source geometry, exported appearance and referenced resources match node(s) 2:3860. Component: WELCOME-hero. Screenshot-only scrim details remain unresolved.
- AC-WEL-03: Given the welcome screen is directly presented at the reference viewport, when Photo scrim renders, then its observed copy, source geometry, exported appearance and referenced resources match node(s) 2:3861. Component: WELCOME-scrim. Screenshot-only scrim details remain unresolved.
- AC-WEL-04: Given the welcome screen is directly presented at the reference viewport, when Status bar renders, then its observed copy, source geometry, exported appearance and referenced resources match node(s) 2:3862, 2:3863, 2:3864, 2:4516, 2:4517, 2:4519, 2:4520, 2:4522, 2:4523. Component: WELCOME-status. Screenshot-only scrim details remain unresolved.
- AC-WEL-05: Given the welcome screen is directly presented at the reference viewport, when Welcome layout renders, then its observed copy, source geometry, exported appearance and referenced resources match node(s) 2:3868. Component: WELCOME-welcome-layout. Screenshot-only scrim details remain unresolved.
- AC-WEL-06: Given the welcome screen is directly presented at the reference viewport, when Brand lockup layout renders, then its observed copy, source geometry, exported appearance and referenced resources match node(s) 2:3869, 2:3870. Component: WELCOME-brand-layout. Screenshot-only scrim details remain unresolved.
- AC-WEL-07: Given the welcome screen is directly presented at the reference viewport, when Brand sprout renders, then its observed copy, source geometry, exported appearance and referenced resources match node(s) 2:4525, 2:4526. Component: WELCOME-brand-icon. Screenshot-only scrim details remain unresolved.
- AC-WEL-08: Given the welcome screen is directly presented at the reference viewport, when Brand wordmark renders, then its observed copy, source geometry, exported appearance and referenced resources match node(s) 2:3872. Component: WELCOME-wordmark. Screenshot-only scrim details remain unresolved.
- AC-WEL-09: Given the welcome screen is directly presented at the reference viewport, when Brand promise renders, then its observed copy, source geometry, exported appearance and referenced resources match node(s) 2:3873. Component: WELCOME-promise. Screenshot-only scrim details remain unresolved.
- AC-WEL-10: Given the welcome screen is directly presented at the reference viewport, when Welcome message layout renders, then its observed copy, source geometry, exported appearance and referenced resources match node(s) 2:3874. Component: WELCOME-message-layout. Screenshot-only scrim details remain unresolved.
- AC-WEL-11: Given the welcome screen is directly presented at the reference viewport, when Harvest badge layout renders, then its observed copy, source geometry, exported appearance and referenced resources match node(s) 2:3875. Component: WELCOME-badge-layout. Screenshot-only scrim details remain unresolved.
- AC-WEL-12: Given the welcome screen is directly presented at the reference viewport, when Harvest sprout renders, then its observed copy, source geometry, exported appearance and referenced resources match node(s) 2:4528, 2:4529. Component: WELCOME-badge-icon. Screenshot-only scrim details remain unresolved.
- AC-WEL-13: Given the welcome screen is directly presented at the reference viewport, when Farm-to-table overline renders, then its observed copy, source geometry, exported appearance and referenced resources match node(s) 2:3877. Component: WELCOME-overline. Screenshot-only scrim details remain unresolved.
- AC-WEL-14: Given the welcome screen is directly presented at the reference viewport, when Headline renders, then its observed copy, source geometry, exported appearance and referenced resources match node(s) 2:3878. Component: WELCOME-headline. Screenshot-only scrim details remain unresolved.
- AC-WEL-15: Given the welcome screen is directly presented at the reference viewport, when Description renders, then its observed copy, source geometry, exported appearance and referenced resources match node(s) 2:3879. Component: WELCOME-description. Screenshot-only scrim details remain unresolved.
- AC-WEL-16: Given the welcome screen is directly presented at the reference viewport, when Get started renders, then its observed copy, source geometry, exported appearance and referenced resources match node(s) 2:3880, 2:3881, 2:4531, 2:4532. Component: WELCOME-primary. Screenshot-only scrim details remain unresolved.
- AC-WEL-17: Given the welcome screen is directly presented at the reference viewport, when Login prompt renders, then its observed copy, source geometry, exported appearance and referenced resources match node(s) 2:3883. Component: WELCOME-login. Screenshot-only scrim details remain unresolved.
- AC-WEL-18: Given the welcome screen is directly presented at the reference viewport, when Organic assurance renders, then its observed copy, source geometry, exported appearance and referenced resources match node(s) 2:3884. Component: WELCOME-footer. Screenshot-only scrim details remain unresolved.
- AC-WEL-19: Given the welcome screen is directly presented at the reference viewport, when Home indicator renders, then its observed copy, source geometry, exported appearance and referenced resources match node(s) 2:3885, 2:3886. Component: WELCOME-home. Screenshot-only scrim details remain unresolved.

## Dependencies and implementation notes

Obtain original image/vector/font resources and scrim settings. Resolve routes, launch/auth precedence, interaction bounds and adaptive/accessibility policy before coding behavior. Suggested MVVM/injected routing and reusable presentation components are implementation proposals. No branch/repository/provider issue type is supplied. No fixed ticket count or story-point estimate is asserted.

## Impacts

API/data/security impacts are unknown: no backend, persistence or authentication contracts are provided. This visual draft introduces no evidenced API, data or secret handling. Environment impact: asset/font availability and real iOS capture/test runner are prerequisites; no deployment target or environment contract supplied.

## Definition of done

All components and acceptance criteria are linked to tests; approved behavior decisions replace unknowns with sourced decisions; resource bytes are verified; actual unit/UI execution receipts and matching-state captures are attached; visual comparison uses approved thresholds and unresolved differences are cleared; Jira creation/read-back happens only under authorized integration scope. Draft documents and test definitions do not establish completion.

## Questions

- What are the approved destinations, guards and back behavior for both entry actions?
- Is only “Log in” interactive, or the entire login sentence? What is its hit region?
- When should this screen appear, including authenticated users and restoration?
- Provide hero and vector source files, crop/fit settings, font licensing/registration and scrim stops/colors/opacities.
- Are the status bar/home indicator native system regions or custom content? Which safe-area rules apply?
- Which device sizes, orientation, Dynamic Type, Display Zoom, locales and themes are supported?
- What are the approved accessibility labels, reading order, contrast criteria and accessible hit targets?
- What is the policy for repeat taps, pending navigation, cancellation, errors, offline operation and lifecycle reentry?
- Does this screen need any API/storage/auth integration? None is supplied. Analytics is not approved.

## Unit and UI test subtasks (not executed)

### UT-WEL-001 — Preserve observed content/resource configuration
Behavior source: observed; categories: initial-state. Components: WELCOME-canvas, WELCOME-hero, WELCOME-scrim, WELCOME-status, WELCOME-welcome-layout, WELCOME-brand-layout, WELCOME-brand-icon, WELCOME-wordmark, WELCOME-promise, WELCOME-message-layout, WELCOME-badge-layout, WELCOME-badge-icon, WELCOME-overline, WELCOME-headline, WELCOME-description, WELCOME-primary, WELCOME-login, WELCOME-footer, WELCOME-home.
Preconditions: Future implementation exposes presentation model; tests not executed.
Steps:
1. Initialize welcome presentation data.
2. Compare strings, font/color tokens and asset references with supplied node tree.
Expected results:
- Every observed string preserves punctuation, spacing and headline newline.
- Resource references and exported appearance tokens match; missing original assets remain recorded.

### UT-WEL-002 — Entry action contract pending approval: primary
Behavior source: unknown; categories: navigation. Components: WELCOME-primary.
Preconditions: Destination/guard/back behavior must first be approved.
Steps:
1. Inject spy navigation interface after approved contract exists.
2. Activate action once; compare emitted request against approved decision.
Expected results:
- No particular route is asserted by this draft.
- The future request must match the approved route and guard; unresolved decision blocks execution.

### UT-WEL-003 — Entry action contract pending approval: login
Behavior source: unknown; categories: navigation. Components: WELCOME-login.
Preconditions: Destination/guard/back behavior must first be approved.
Steps:
1. Inject spy navigation interface after approved contract exists.
2. Activate action once; compare emitted request against approved decision.
Expected results:
- No particular route is asserted by this draft.
- The future request must match the approved route and guard; unresolved decision blocks execution.

### UT-WEL-004 — Proposed rapid-tap handling
Behavior source: proposed; categories: rapid-tap. Components: WELCOME-primary, WELCOME-login.
Preconditions: Repeat-tap policy requires approval.
Steps:
1. After approval, activate each action repeatedly while navigation is pending.
Expected results:
- Compare event count and pending state to approved repeat-tap policy; deduplication is a proposal, not an approved assertion.

### UT-WEL-005 — Pending/error/offline and lifecycle contracts
Behavior source: unknown; categories: errors, lifecycle. Components: WELCOME-primary, WELCOME-login.
Preconditions: No such state or API contract supplied.
Steps:
1. Obtain approved state/error/offline/restoration policy.
2. Then simulate failure, offline state and reentry using injected dependencies.
Expected results:
- Unknown states are not invented.
- Future state transitions, recovery affordances and restoration must match approved policy.

### UI-WEL-001 — All regions and exact text present at reference viewport
Behavior source: observed; categories: presence. Components: WELCOME-canvas, WELCOME-hero, WELCOME-scrim, WELCOME-status, WELCOME-welcome-layout, WELCOME-brand-layout, WELCOME-brand-icon, WELCOME-wordmark, WELCOME-promise, WELCOME-message-layout, WELCOME-badge-layout, WELCOME-badge-icon, WELCOME-overline, WELCOME-headline, WELCOME-description, WELCOME-primary, WELCOME-login, WELCOME-footer, WELCOME-home.
Preconditions: Actual implementation capture at 390×900, matching locale/theme/text scale is required.
Steps:
1. Present screen directly in a test harness; launch routing is unresolved.
2. Inspect every component and compare copy with export.
Expected results:
- Hero, scrim, status bar, branding, badge, message, primary CTA, login, assurance and home indicator are present.
- Exact strings and headline newline match; exported layout hierarchy is preserved.

### UI-WEL-002 — Reference visual geometry and resources
Behavior source: observed; categories: visual. Components: WELCOME-canvas, WELCOME-hero, WELCOME-scrim, WELCOME-status, WELCOME-welcome-layout, WELCOME-brand-layout, WELCOME-brand-icon, WELCOME-wordmark, WELCOME-promise, WELCOME-message-layout, WELCOME-badge-layout, WELCOME-badge-icon, WELCOME-overline, WELCOME-headline, WELCOME-description, WELCOME-primary, WELCOME-login, WELCOME-footer, WELCOME-home.
Preconditions: Actual app capture plus supplied reference; original assets/font files still required.
Steps:
1. Capture real app at matching viewport and state.
2. Compare side by side and run visual comparison only after thresholds are approved.
Expected results:
- 390×900 reference geometry, colors, font weights/spacing, rounded 334×54 CTA and supplied node coordinates are compared.
- Hero crop, scrim, icon shapes and wrapping are reviewed; no metric or pass is claimed without capture and thresholds.

### UI-WEL-003 — Proposed accessible screen
Behavior source: proposed; categories: accessibility. Components: WELCOME-canvas, WELCOME-hero, WELCOME-scrim, WELCOME-status, WELCOME-welcome-layout, WELCOME-brand-layout, WELCOME-brand-icon, WELCOME-wordmark, WELCOME-promise, WELCOME-message-layout, WELCOME-badge-layout, WELCOME-badge-icon, WELCOME-overline, WELCOME-headline, WELCOME-description, WELCOME-primary, WELCOME-login, WELCOME-footer, WELCOME-home.
Preconditions: Approved accessibility contract required; no accessibility metadata supplied.
Steps:
1. Use VoiceOver and inspect reading order, labels, traits and hit regions.
2. Check text contrast over varying photo regions and largest approved text size.
Expected results:
- Compare labels, reading order, focus exclusion, button traits, contrast and hit regions to approved accessibility contract.
- No exported accessibility conformance is claimed.

### UI-WEL-004 — Proposed device-size and safe-area adaptation
Behavior source: proposed; categories: responsive. Components: WELCOME-canvas, WELCOME-hero, WELCOME-scrim, WELCOME-status, WELCOME-welcome-layout, WELCOME-brand-layout, WELCOME-brand-icon, WELCOME-wordmark, WELCOME-promise, WELCOME-message-layout, WELCOME-badge-layout, WELCOME-badge-icon, WELCOME-overline, WELCOME-headline, WELCOME-description, WELCOME-primary, WELCOME-login, WELCOME-footer, WELCOME-home.
Preconditions: Supported viewport/text-size matrix and system-region policy require approval.
Steps:
1. Render at smallest and largest approved device sizes and text scales.
2. Inspect top/bottom insets, content wrapping and both controls.
Expected results:
- Approved adaptation keeps text/controls visible and usable without overlap or clipping.
- System regions obey approved native/custom treatment; fixed exported geometry alone does not establish responsiveness.

### UI-WEL-005 — Entry navigation and return: primary
Behavior source: unknown; categories: navigation. Components: WELCOME-primary.
Preconditions: Approved route/guard/back policy and destination implementation required.
Steps:
1. Activate action.
2. Inspect actual destination and exercise approved return gesture/action.
Expected results:
- Destination is currently unknown; do not assert onboarding, login or home.
- After approval, destination, guard and restoration must match approved contract.

### UI-WEL-006 — Entry navigation and return: login
Behavior source: unknown; categories: navigation. Components: WELCOME-login.
Preconditions: Approved route/guard/back policy and destination implementation required.
Steps:
1. Activate action.
2. Inspect actual destination and exercise approved return gesture/action.
Expected results:
- Destination is currently unknown; do not assert onboarding, login or home.
- After approval, destination, guard and restoration must match approved contract.

### UI-WEL-007 — Proposed repeat-tap UI policy
Behavior source: proposed; categories: rapid-tap. Components: WELCOME-primary, WELCOME-login.
Preconditions: Repeat-tap/pending policy requires approval.
Steps:
1. Rapidly tap each entry action during transition.
Expected results:
- Observe resulting screen stack and control state; assert only approved policy after resolution.

## Evidence and access limits

- Offline analysis only; supplied screenshot inspected with view_image.
- No authenticated Figma/Jira calls, prototype links, routing/API approvals, app source or simulator/device capture supplied.
- No workflow run/context manifest supplied; no phase transactions or shared-state writes performed.
- Test cases are specifications, not executed tests. Visual fidelity comparison not run; no actual capture or approved thresholds.
- Referenced assets are not original bytes supplied in task evidence. WELCOME_REFERENCE recommendations are not behavioral evidence.

Source SHA-256: {"design.json": "d6b4c5789ce0d151e332e13a2b6a059d3ba5d3e91e9997fecc92e99b5c62ba4e", "design.png": "028781d140910aec89b417c7f619950c9910b9f5209ffe21f09568085be7a0f3"}
