# Draft Jira story — Implement Login with email reference screen

As a returning Field & Folk customer, I want an email-login interface that matches the supplied design so that I can identify the available authentication actions. Behavior remains unresolved.

Source: Page 1, node `2:3888`, 390 × 900; screenshot inspected directly. No prototype connections or routing/API decisions were supplied.

## Scope and responsibilities

Render background, status region, navigation/back, centered sprout branding and balancing spacer, harvest image, introduction, Email/Phone selector, labeled credentials, visibility affordance, recovery link, Log in button, account prompt, trust footer and home indicator. Preserve all node IDs and exact properties in result.json. Structural containers own layout; visual components render their cited sources; routing/service behavior is pending.

## Detailed screen specification

### EMAIL-surface — Login with email

Nodes: 2:3888. Role: screen background.

Copy: [].

Layout: {"observedGlobalBox": {"x": 275, "y": -450, "w": 390, "h": 900}, "observedAutoLayout": {"mode": "VERTICAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenRelativeBox": {"x": 0, "y": 0, "w": 390, "h": 900}, "derivation": "Subtract root x=275 and y=-450; reference units only, no pixel-to-point mapping approved."}.

Resources: [].

Appearance: {"sourceNodeDetails": [{"id": "2:3888", "name": "Login with email", "type": "FRAME", "box": {"x": 275, "y": -450, "w": 390, "h": 900}, "fills": [{"hex": "#faf8f1", "opacity": 1}], "layout": {"mode": "VERTICAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FIXED", "sizingV": "FIXED"}}]}.

Accessibility: {"observed": "No accessibility metadata supplied.", "proposed": "Confirm reading order; hide decorative icons and photograph where appropriate."}.

### EMAIL-status — Status bar

Nodes: 2:3889, 2:3890, 2:3891, 2:4534, 2:4535, 2:4537, 2:4538, 2:4540, 2:4541. Role: system status region.

Copy: ["9:41"].

Layout: {"observedGlobalBox": {"x": 275, "y": -450, "w": 390, "h": 50}, "observedAutoLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 24, "b": 0, "l": 24}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedScreenRelativeBox": {"x": 0, "y": 0, "w": 390, "h": 50}, "derivation": "Subtract root x=275 and y=-450; reference units only, no pixel-to-point mapping approved."}.

Resources: ["assets/vector-2.svg", "assets/vector-4.svg", "assets/vector.svg"].

Appearance: {"sourceNodeDetails": [{"id": "2:3889", "name": "Status bar", "type": "FRAME", "box": {"x": 275, "y": -450, "w": 390, "h": 50}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 24, "b": 0, "l": 24}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}}, {"id": "2:3890", "name": "Time", "type": "TEXT", "box": {"x": 299, "y": -433.5, "w": 30, "h": 17}, "text": "9:41", "font": {"family": "Inter", "style": "Semi Bold", "size": 14, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"id": "2:3891", "name": "Device status", "type": "FRAME", "box": {"x": 572, "y": -433.5, "w": 69, "h": 17}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 5, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}}, {"id": "2:4534", "name": "ios-signal", "type": "FRAME", "box": {"x": 572, "y": -433.5, "w": 17, "h": 17}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"id": "2:4535", "name": "Vector", "type": "VECTOR", "box": {"x": 572, "y": -429.77191162109375, "w": 16.31999969482422, "h": 10.393799781799316}, "asset": "assets/vector.svg"}, {"id": "2:4537", "name": "ios-wifi-signal", "type": "FRAME", "box": {"x": 594, "y": -433.5, "w": 17, "h": 17}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"id": "2:4538", "name": "Vector", "type": "VECTOR", "box": {"x": 594.8499755859375, "y": -430.6643981933594, "w": 14.570448875427246, "h": 10.479022979736328}, "asset": "assets/vector-2.svg"}, {"id": "2:4540", "name": "ios-battery-full", "type": "FRAME", "box": {"x": 616, "y": -433.5, "w": 25, "h": 17}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"id": "2:4541", "name": "Vector", "type": "VECTOR", "box": {"x": 616, "y": -430.1000061035156, "w": 24.400089263916016, "h": 11.050000190734863}, "asset": "assets/vector-4.svg"}]}.

Accessibility: {"observed": "No accessibility metadata supplied.", "proposed": "Confirm reading order; hide decorative icons and photograph where appropriate."}.

### EMAIL-content — Login content

Nodes: 2:3895. Role: content layout container.

Copy: [].

Layout: {"observedGlobalBox": {"x": 275, "y": -400, "w": 390, "h": 820}, "observedAutoLayout": {"mode": "VERTICAL", "itemSpacing": 24, "padding": {"t": 12, "r": 24, "b": 16, "l": 24}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "FILL"}, "derivedScreenRelativeBox": {"x": 0, "y": 50, "w": 390, "h": 820}, "derivation": "Subtract root x=275 and y=-450; reference units only, no pixel-to-point mapping approved."}.

Resources: [].

Appearance: {"sourceNodeDetails": [{"id": "2:3895", "name": "Login content", "type": "FRAME", "box": {"x": 275, "y": -400, "w": 390, "h": 820}, "layout": {"mode": "VERTICAL", "itemSpacing": 24, "padding": {"t": 12, "r": 24, "b": 16, "l": 24}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "FILL"}}]}.

Accessibility: {"observed": "No accessibility metadata supplied.", "proposed": "Confirm reading order; hide decorative icons and photograph where appropriate."}.

### EMAIL-navigation — Navigation

Nodes: 2:3896, 2:3901. Role: navigation layout and balancing spacer.

Copy: [].

Layout: {"observedGlobalBox": {"x": 299, "y": -388, "w": 342, "h": 27}, "observedAutoLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "HUG"}, "derivedScreenRelativeBox": {"x": 24, "y": 62, "w": 342, "h": 27}, "derivation": "Subtract root x=275 and y=-450; reference units only, no pixel-to-point mapping approved."}.

Resources: [].

Appearance: {"sourceNodeDetails": [{"id": "2:3896", "name": "Navigation", "type": "FRAME", "box": {"x": 299, "y": -388, "w": 342, "h": 27}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "HUG"}}, {"id": "2:3901", "name": "Balance", "type": "FRAME", "box": {"x": 619, "y": -385.5, "w": 22, "h": 22}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FIXED", "sizingV": "FIXED"}}]}.

Accessibility: {"observed": "No accessibility metadata supplied.", "proposed": "Confirm reading order; hide decorative icons and photograph where appropriate."}.

### EMAIL-back — arrow-left

Nodes: 2:4543, 2:4544. Role: back affordance.

Copy: [].

Layout: {"observedGlobalBox": {"x": 299, "y": -385.5, "w": 22, "h": 22}, "observedAutoLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenRelativeBox": {"x": 24, "y": 64.5, "w": 22, "h": 22}, "derivation": "Subtract root x=275 and y=-450; reference units only, no pixel-to-point mapping approved."}.

Resources: ["assets/vector-208.svg"].

Appearance: {"sourceNodeDetails": [{"id": "2:4543", "name": "arrow-left", "type": "FRAME", "box": {"x": 299, "y": -385.5, "w": 22, "h": 22}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"id": "2:4544", "name": "Vector", "type": "VECTOR", "box": {"x": 303.5826110839844, "y": -380.9173889160156, "w": 12.834800720214844, "h": 12.834800720214844}, "asset": "assets/vector-208.svg"}]}.

Accessibility: {"observed": "No accessibility metadata supplied.", "proposed": "Expose meaningful control label, trait and accessible target; confirm role and focus order."}.

### EMAIL-brand — Brand

Nodes: 2:3898, 2:4546, 2:4547, 2:3900. Role: brand sprout and wordmark.

Copy: ["field & folk"].

Layout: {"observedGlobalBox": {"x": 400, "y": -388, "w": 140, "h": 27}, "observedAutoLayout": {"mode": "HORIZONTAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}, "derivedScreenRelativeBox": {"x": 125, "y": 62, "w": 140, "h": 27}, "derivation": "Subtract root x=275 and y=-450; reference units only, no pixel-to-point mapping approved."}.

Resources: ["assets/vector-210.svg"].

Appearance: {"sourceNodeDetails": [{"id": "2:3898", "name": "Brand", "type": "FRAME", "box": {"x": 400, "y": -388, "w": 140, "h": 27}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}}, {"id": "2:4546", "name": "sprout", "type": "FRAME", "box": {"x": 400, "y": -387, "w": 25, "h": 25}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"id": "2:4547", "name": "Vector", "type": "VECTOR", "box": {"x": 404.1675109863281, "y": -383.875, "w": 16.66499900817871, "h": 18.75}, "asset": "assets/vector-210.svg"}, {"id": "2:3900", "name": "Wordmark", "type": "TEXT", "box": {"x": 433, "y": -388, "w": 107, "h": 27}, "text": "field & folk", "font": {"family": "Lora", "style": "SemiBold", "size": 21, "weight": 600, "lineHeight": "auto", "letterSpacing": -0.699999988079071, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}]}.

Accessibility: {"observed": "No accessibility metadata supplied.", "proposed": "Confirm reading order; hide decorative icons and photograph where appropriate."}.

### EMAIL-harvest — Seasonal harvest

Nodes: 2:3902. Role: hero photograph.

Copy: [].

Layout: {"observedGlobalBox": {"x": 299, "y": -337, "w": 342, "h": 142}, "observedAutoLayout": {"mode": "NONE", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedScreenRelativeBox": {"x": 24, "y": 113, "w": 342, "h": 142}, "derivation": "Subtract root x=275 and y=-450; reference units only, no pixel-to-point mapping approved."}.

Resources: ["assets/seasonal-harvest@2x.png", "assets/seasonal-harvest@3x.png"].

Appearance: {"sourceNodeDetails": [{"id": "2:3902", "name": "Seasonal harvest", "type": "RECTANGLE", "box": {"x": 299, "y": -337, "w": 342, "h": 142}, "asset": "assets/seasonal-harvest@2x.png", "assets": {"2x": "assets/seasonal-harvest@2x.png", "3x": "assets/seasonal-harvest@3x.png"}, "cornerRadius": 24, "layout": {"mode": "NONE", "sizingH": "FILL", "sizingV": "FIXED"}}], "screenshotObservation": "Basket of seasonal vegetables on table, people/baskets behind; rounded crop. Crop/content mode not exported."}.

Accessibility: {"observed": "No accessibility metadata supplied.", "proposed": "Confirm reading order; hide decorative icons and photograph where appropriate."}.

### EMAIL-intro — Introduction

Nodes: 2:3903, 2:3904, 2:3905. Role: headline and supporting copy.

Copy: ["Welcome back.", "Good things are growing. Let’s get you in."].

Layout: {"observedGlobalBox": {"x": 299, "y": -171, "w": 342, "h": 70}, "observedAutoLayout": {"mode": "VERTICAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}, "derivedScreenRelativeBox": {"x": 24, "y": 279, "w": 342, "h": 70}, "derivation": "Subtract root x=275 and y=-450; reference units only, no pixel-to-point mapping approved."}.

Resources: [].

Appearance: {"sourceNodeDetails": [{"id": "2:3903", "name": "Introduction", "type": "FRAME", "box": {"x": 299, "y": -171, "w": 342, "h": 70}, "layout": {"mode": "VERTICAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}, {"id": "2:3904", "name": "Headline", "type": "TEXT", "box": {"x": 299, "y": -171, "w": 342, "h": 41}, "text": "Welcome back.", "font": {"family": "Lora", "style": "Regular", "size": 32, "weight": 400, "lineHeight": "auto", "letterSpacing": -1, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"id": "2:3905", "name": "Description", "type": "TEXT", "box": {"x": 299, "y": -122, "w": 342, "h": 21}, "text": "Good things are growing. Let’s get you in.", "font": {"family": "Inter", "style": "Regular", "size": 14, "weight": 400, "lineHeight": 21, "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}]}.

Accessibility: {"observed": "No accessibility metadata supplied.", "proposed": "Confirm reading order; hide decorative icons and photograph where appropriate."}.

### EMAIL-methods — Login method

Nodes: 2:3906. Role: login method selector container.

Copy: [].

Layout: {"observedGlobalBox": {"x": 299, "y": -77, "w": 342, "h": 46}, "observedAutoLayout": {"mode": "HORIZONTAL", "itemSpacing": 4, "padding": {"t": 4, "r": 4, "b": 4, "l": 4}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedScreenRelativeBox": {"x": 24, "y": 373, "w": 342, "h": 46}, "derivation": "Subtract root x=275 and y=-450; reference units only, no pixel-to-point mapping approved."}.

Resources: [].

Appearance: {"sourceNodeDetails": [{"id": "2:3906", "name": "Login method", "type": "FRAME", "box": {"x": 299, "y": -77, "w": 342, "h": 46}, "fills": [{"hex": "#f1f0e6", "opacity": 1}], "cornerRadius": 12, "layout": {"mode": "HORIZONTAL", "itemSpacing": 4, "padding": {"t": 4, "r": 4, "b": 4, "l": 4}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "FIXED"}}]}.

Accessibility: {"observed": "No accessibility metadata supplied.", "proposed": "Confirm reading order; hide decorative icons and photograph where appropriate."}.

### EMAIL-email-tab — Method tab

Nodes: 2:3907, 2:3908. Role: selected method tab.

Copy: ["Email"].

Layout: {"observedGlobalBox": {"x": 303, "y": -73, "w": 165, "h": 38}, "observedAutoLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FILL"}, "derivedScreenRelativeBox": {"x": 28, "y": 377, "w": 165, "h": 38}, "derivation": "Subtract root x=275 and y=-450; reference units only, no pixel-to-point mapping approved."}.

Resources: [].

Appearance: {"sourceNodeDetails": [{"id": "2:3907", "name": "Method tab", "type": "FRAME", "box": {"x": 303, "y": -73, "w": 165, "h": 38}, "fills": [{"hex": "#ffffff", "opacity": 1}], "cornerRadius": 9, "layout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FILL"}}, {"id": "2:3908", "name": "Label", "type": "TEXT", "box": {"x": 368.5, "y": -62, "w": 34, "h": 16}, "text": "Email", "font": {"family": "Inter", "style": "Semi Bold", "size": 13, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}]}.

Accessibility: {"observed": "No accessibility metadata supplied.", "proposed": "Expose meaningful control label, trait and accessible target; confirm role and focus order."}.

### EMAIL-phone-tab — Method tab

Nodes: 2:3909, 2:3910. Role: unselected method tab.

Copy: ["Phone"].

Layout: {"observedGlobalBox": {"x": 472, "y": -73, "w": 165, "h": 38}, "observedAutoLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FILL"}, "derivedScreenRelativeBox": {"x": 197, "y": 377, "w": 165, "h": 38}, "derivation": "Subtract root x=275 and y=-450; reference units only, no pixel-to-point mapping approved."}.

Resources: [].

Appearance: {"sourceNodeDetails": [{"id": "2:3909", "name": "Method tab", "type": "FRAME", "box": {"x": 472, "y": -73, "w": 165, "h": 38}, "fills": [{"hex": "#f1f0e6", "opacity": 1}], "cornerRadius": 9, "layout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FILL"}}, {"id": "2:3910", "name": "Label", "type": "TEXT", "box": {"x": 535, "y": -62, "w": 39, "h": 16}, "text": "Phone", "font": {"family": "Inter", "style": "Regular", "size": 13, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}]}.

Accessibility: {"observed": "No accessibility metadata supplied.", "proposed": "Expose meaningful control label, trait and accessible target; confirm role and focus order."}.

### EMAIL-credentials — Email credentials

Nodes: 2:3911. Role: credentials form layout.

Copy: [].

Layout: {"observedGlobalBox": {"x": 299, "y": -7, "w": 342, "h": 201}, "observedAutoLayout": {"mode": "VERTICAL", "itemSpacing": 18, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}, "derivedScreenRelativeBox": {"x": 24, "y": 443, "w": 342, "h": 201}, "derivation": "Subtract root x=275 and y=-450; reference units only, no pixel-to-point mapping approved."}.

Resources: [].

Appearance: {"sourceNodeDetails": [{"id": "2:3911", "name": "Email credentials", "type": "FRAME", "box": {"x": 299, "y": -7, "w": 342, "h": 201}, "layout": {"mode": "VERTICAL", "itemSpacing": 18, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}]}.

Accessibility: {"observed": "No accessibility metadata supplied.", "proposed": "Confirm reading order; hide decorative icons and photograph where appropriate."}.

### EMAIL-email — Form field

Nodes: 2:3912, 2:3913, 2:3914, 2:4549, 2:4550, 2:3916. Role: email labeled input.

Copy: ["Email address", "emma.wilson@email.com"].

Layout: {"observedGlobalBox": {"x": 299, "y": -7, "w": 342, "h": 75}, "observedAutoLayout": {"mode": "VERTICAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}, "derivedScreenRelativeBox": {"x": 24, "y": 443, "w": 342, "h": 75}, "derivation": "Subtract root x=275 and y=-450; reference units only, no pixel-to-point mapping approved."}.

Resources: ["assets/vector-228.svg"].

Appearance: {"sourceNodeDetails": [{"id": "2:3912", "name": "Form field", "type": "FRAME", "box": {"x": 299, "y": -7, "w": 342, "h": 75}, "layout": {"mode": "VERTICAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}, {"id": "2:3913", "name": "Label", "type": "TEXT", "box": {"x": 299, "y": -7, "w": 81, "h": 15}, "text": "Email address", "font": {"family": "Inter", "style": "Semi Bold", "size": 12, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"id": "2:3914", "name": "Input", "type": "FRAME", "box": {"x": 299, "y": 16, "w": 342, "h": 52}, "fills": [{"hex": "#ffffff", "opacity": 1}], "strokes": [{"hex": "#e1e4d8", "opacity": 1}], "strokeWeight": 1, "cornerRadius": 12, "layout": {"mode": "HORIZONTAL", "itemSpacing": 10, "padding": {"t": 0, "r": 16, "b": 0, "l": 16}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}}, {"id": "2:4549", "name": "mail", "type": "FRAME", "box": {"x": 315, "y": 33, "w": 18, "h": 18}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"id": "2:4550", "name": "Vector", "type": "VECTOR", "box": {"x": 316.4993896484375, "y": 36.0005989074707, "w": 15.001199722290039, "h": 11.998800277709961}, "asset": "assets/vector-228.svg"}, {"id": "2:3916", "name": "Value", "type": "TEXT", "box": {"x": 343, "y": 33.5, "w": 282, "h": 17}, "text": "emma.wilson@email.com", "font": {"family": "Inter", "style": "Regular", "size": 14, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}], "state": "Visible email is design example; prefill versus entered fixture versus placeholder unknown."}.

Accessibility: {"observed": "No accessibility metadata supplied.", "proposed": "Expose meaningful control label, trait and accessible target; confirm role and focus order."}.

### EMAIL-password — Form field

Nodes: 2:3917, 2:3918, 2:3919, 2:4552, 2:4553, 2:3921, 2:4555, 2:4556. Role: password labeled secure input.

Copy: ["Password", "••••••••••"].

Layout: {"observedGlobalBox": {"x": 299, "y": 86, "w": 342, "h": 75}, "observedAutoLayout": {"mode": "VERTICAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}, "derivedScreenRelativeBox": {"x": 24, "y": 536, "w": 342, "h": 75}, "derivation": "Subtract root x=275 and y=-450; reference units only, no pixel-to-point mapping approved."}.

Resources: ["assets/vector-190.svg", "assets/vector-192.svg"].

Appearance: {"sourceNodeDetails": [{"id": "2:3917", "name": "Form field", "type": "FRAME", "box": {"x": 299, "y": 86, "w": 342, "h": 75}, "layout": {"mode": "VERTICAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}}, {"id": "2:3918", "name": "Label", "type": "TEXT", "box": {"x": 299, "y": 86, "w": 57, "h": 15}, "text": "Password", "font": {"family": "Inter", "style": "Semi Bold", "size": 12, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"id": "2:3919", "name": "Input", "type": "FRAME", "box": {"x": 299, "y": 109, "w": 342, "h": 52}, "fills": [{"hex": "#ffffff", "opacity": 1}], "strokes": [{"hex": "#e1e4d8", "opacity": 1}], "strokeWeight": 1, "cornerRadius": 12, "layout": {"mode": "HORIZONTAL", "itemSpacing": 10, "padding": {"t": 0, "r": 16, "b": 0, "l": 16}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}}, {"id": "2:4552", "name": "lock-keyhole", "type": "FRAME", "box": {"x": 315, "y": 126, "w": 18, "h": 18}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"id": "2:4553", "name": "Vector", "type": "VECTOR", "box": {"x": 317.25, "y": 127.49939727783203, "w": 13.5, "h": 15.001199722290039}, "asset": "assets/vector-190.svg"}, {"id": "2:3921", "name": "Value", "type": "TEXT", "box": {"x": 343, "y": 126.5, "w": 254, "h": 17}, "text": "••••••••••", "font": {"family": "Inter", "style": "Regular", "size": 14, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"id": "2:4555", "name": "eye-off", "type": "FRAME", "box": {"x": 607, "y": 126, "w": 18, "h": 18}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"id": "2:4556", "name": "Vector", "type": "VECTOR", "box": {"x": 608.4993896484375, "y": 127.49939727783203, "w": 15.001199722290039, "h": 15.001199722290039}, "asset": "assets/vector-192.svg"}], "state": "Ten bullet glyphs shown; actual password value and secure-entry behavior unknown."}.

Accessibility: {"observed": "No accessibility metadata supplied.", "proposed": "Expose meaningful control label, trait and accessible target; confirm role and focus order."}.

### EMAIL-visibility — eye-off

Nodes: 2:4555, 2:4556. Role: password visibility affordance.

Copy: [].

Layout: {"observedGlobalBox": {"x": 607, "y": 126, "w": 18, "h": 18}, "observedAutoLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenRelativeBox": {"x": 332, "y": 576, "w": 18, "h": 18}, "derivation": "Subtract root x=275 and y=-450; reference units only, no pixel-to-point mapping approved."}.

Resources: ["assets/vector-192.svg"].

Appearance: {"sourceNodeDetails": [{"id": "2:4555", "name": "eye-off", "type": "FRAME", "box": {"x": 607, "y": 126, "w": 18, "h": 18}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"id": "2:4556", "name": "Vector", "type": "VECTOR", "box": {"x": 608.4993896484375, "y": 127.49939727783203, "w": 15.001199722290039, "h": 15.001199722290039}, "asset": "assets/vector-192.svg"}]}.

Accessibility: {"observed": "No accessibility metadata supplied.", "proposed": "Expose meaningful control label, trait and accessible target; confirm role and focus order."}.

### EMAIL-forgot — Forgot password

Nodes: 2:3923. Role: password recovery affordance.

Copy: ["Forgot password?"].

Layout: {"observedGlobalBox": {"x": 299, "y": 179, "w": 342, "h": 15}, "observedAutoLayout": {}, "derivedScreenRelativeBox": {"x": 24, "y": 629, "w": 342, "h": 15}, "derivation": "Subtract root x=275 and y=-450; reference units only, no pixel-to-point mapping approved."}.

Resources: [].

Appearance: {"sourceNodeDetails": [{"id": "2:3923", "name": "Forgot password", "type": "TEXT", "box": {"x": 299, "y": 179, "w": 342, "h": 15}, "text": "Forgot password?", "font": {"family": "Inter", "style": "Semi Bold", "size": 12, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "RIGHT"}, "color": {"hex": "#315d3d", "opacity": 1}}]}.

Accessibility: {"observed": "No accessibility metadata supplied.", "proposed": "Expose meaningful control label, trait and accessible target; confirm role and focus order."}.

### EMAIL-login — Button

Nodes: 2:3924, 2:3925, 2:4558, 2:4559. Role: primary submission button.

Copy: ["Log in"].

Layout: {"observedGlobalBox": {"x": 299, "y": 218, "w": 342, "h": 52}, "observedAutoLayout": {"mode": "HORIZONTAL", "itemSpacing": 9, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedScreenRelativeBox": {"x": 24, "y": 668, "w": 342, "h": 52}, "derivation": "Subtract root x=275 and y=-450; reference units only, no pixel-to-point mapping approved."}.

Resources: ["assets/vector-36.svg"].

Appearance: {"sourceNodeDetails": [{"id": "2:3924", "name": "Button", "type": "FRAME", "box": {"x": 299, "y": 218, "w": 342, "h": 52}, "fills": [{"hex": "#315d3d", "opacity": 1}], "strokes": [{"hex": "#315d3d", "opacity": 1}], "strokeWeight": 0, "cornerRadius": 12, "layout": {"mode": "HORIZONTAL", "itemSpacing": 9, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}}, {"id": "2:3925", "name": "Label", "type": "TEXT", "box": {"x": 436, "y": 235.5, "w": 41, "h": 17}, "text": "Log in", "font": {"family": "Inter", "style": "Semi Bold", "size": 14, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#faf8f1", "opacity": 1}}, {"id": "2:4558", "name": "arrow-right", "type": "FRAME", "box": {"x": 486, "y": 235, "w": 18, "h": 18}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"id": "2:4559", "name": "Vector", "type": "VECTOR", "box": {"x": 489.7493896484375, "y": 238.74940490722656, "w": 10.501199722290039, "h": 10.501199722290039}, "asset": "assets/vector-36.svg"}]}.

Accessibility: {"observed": "No accessibility metadata supplied.", "proposed": "Expose meaningful control label, trait and accessible target; confirm role and focus order."}.

### EMAIL-account — Sign up link

Nodes: 2:3928. Role: account creation text action.

Copy: ["New to the farm? Create an account"].

Layout: {"observedGlobalBox": {"x": 357.5, "y": 294, "w": 225, "h": 16}, "observedAutoLayout": {}, "derivedScreenRelativeBox": {"x": 82.5, "y": 744, "w": 225, "h": 16}, "derivation": "Subtract root x=275 and y=-450; reference units only, no pixel-to-point mapping approved."}.

Resources: [].

Appearance: {"sourceNodeDetails": [{"id": "2:3928", "name": "Sign up link", "type": "TEXT", "box": {"x": 357.5, "y": 294, "w": 225, "h": 16}, "text": "New to the farm? Create an account", "font": {"family": "", "style": "", "size": 13, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}}], "screenshotObservation": "Prompt appears muted, Create an account green and emphasized. Mixed span font/color values missing from export; do not invent exact tokens."}.

Accessibility: {"observed": "No accessibility metadata supplied.", "proposed": "Expose meaningful control label, trait and accessible target; confirm role and focus order."}.

### EMAIL-trust — Trust message

Nodes: 2:3929, 2:4561, 2:4562, 2:3931. Role: trust footer icon and copy.

Copy: ["Your information stays safe with us."].

Layout: {"observedGlobalBox": {"x": 367, "y": 328, "w": 206, "h": 15}, "observedAutoLayout": {"mode": "HORIZONTAL", "itemSpacing": 6, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}, "derivedScreenRelativeBox": {"x": 92, "y": 778, "w": 206, "h": 15}, "derivation": "Subtract root x=275 and y=-450; reference units only, no pixel-to-point mapping approved."}.

Resources: ["assets/vector-236.svg"].

Appearance: {"sourceNodeDetails": [{"id": "2:3929", "name": "Trust message", "type": "FRAME", "box": {"x": 367, "y": 328, "w": 206, "h": 15}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 6, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}}, {"id": "2:4561", "name": "shield-check", "type": "FRAME", "box": {"x": 367, "y": 328, "w": 15, "h": 15}, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}, {"id": "2:4562", "name": "Vector", "type": "VECTOR", "box": {"x": 369.50048828125, "y": 329.24951171875, "w": 9.99899959564209, "h": 12.5024995803833}, "asset": "assets/vector-236.svg"}, {"id": "2:3931", "name": "Message", "type": "TEXT", "box": {"x": 388, "y": 329, "w": 185, "h": 13}, "text": "Your information stays safe with us.", "font": {"family": "Inter", "style": "Regular", "size": 11, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}]}.

Accessibility: {"observed": "No accessibility metadata supplied.", "proposed": "Confirm reading order; hide decorative icons and photograph where appropriate."}.

### EMAIL-home — Home indicator

Nodes: 2:3932, 2:3933. Role: system home indicator region.

Copy: [].

Layout: {"observedGlobalBox": {"x": 275, "y": 420, "w": 390, "h": 30}, "observedAutoLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 8, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "MAX", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedScreenRelativeBox": {"x": 0, "y": 870, "w": 390, "h": 30}, "derivation": "Subtract root x=275 and y=-450; reference units only, no pixel-to-point mapping approved."}.

Resources: [].

Appearance: {"sourceNodeDetails": [{"id": "2:3932", "name": "Home indicator", "type": "FRAME", "box": {"x": 275, "y": 420, "w": 390, "h": 30}, "layout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 8, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "MAX", "sizingH": "FILL", "sizingV": "FIXED"}}, {"id": "2:3933", "name": "Gesture handle", "type": "RECTANGLE", "box": {"x": 407, "y": 438, "w": 126, "h": 4}, "fills": [{"hex": "#263c2d", "opacity": 1}], "cornerRadius": 100, "layout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}}]}.

Accessibility: {"observed": "No accessibility metadata supplied.", "proposed": "Confirm reading order; hide decorative icons and photograph where appropriate."}.

## Acceptance criteria

AC-EMAIL-01: Given the reference fixture, when rendered at 390 × 900, then every listed region and exact copy matches cited geometry and source appearance.
AC-EMAIL-02: Given the supplied selector state, when inspected, then Email is white with green semibold copy and Phone uses the muted unselected treatment.
AC-EMAIL-03: Given credential reference state, when inspected, then both inputs are white, 342 × 52, radius 12 with 1-unit #e1e4d8 outline, and the email fixture and ten bullets match.
AC-EMAIL-04: Given the reference frame, when inspecting boundaries, then the 50-unit status region and 30-unit home region are retained; translation is derived from root coordinates, not an approved adaptive policy.
AC-EMAIL-05 (proposed): After accessibility/device contract approval, controls and safe areas meet that contract and no supported layout clips.
AC-EMAIL-06 (blocked): After route/API/state decisions, each action and return path matches the sourced approved contract.

## Flows (all unresolved)

- Tap back arrow → unknown. Source kind: unknown; affordance observed, behavior not supplied.
- Tap Email tab → unknown. Source kind: unknown; affordance observed, behavior not supplied.
- Tap Phone tab → unknown. Source kind: unknown; affordance observed, behavior not supplied.
- Focus/edit Email address → unknown. Source kind: unknown; affordance observed, behavior not supplied.
- Focus/edit Password → unknown. Source kind: unknown; affordance observed, behavior not supplied.
- Tap eye-off icon → unknown. Source kind: unknown; affordance observed, behavior not supplied.
- Tap Forgot password? → unknown. Source kind: unknown; affordance observed, behavior not supplied.
- Tap Log in → unknown. Source kind: unknown; affordance observed, behavior not supplied.
- Tap Create an account → unknown. Source kind: unknown; affordance observed, behavior not supplied.

## Questions

- Where does the back arrow return, and what should be retained on return?
- Does Phone switch locally or navigate, and what is its screen/contract? What does retapping selected Email do?
- Are visible email and password demonstration values, actual prefilled state, or placeholders? What is the approved initial state?
- What are validation rules, normalization rules, submit enablement, keyboard types, Return-key behavior and focus management?
- What exactly does eye-off do, and what are visibility/persistence/accessibility rules?
- What are password recovery and account creation destinations and back behavior?
- What authentication API, credential handling, loading, success route, errors, offline and retry contracts are approved?
- How should rapid taps, concurrent submissions and lifecycle interruptions behave?
- What are supported device sizes, keyboard avoidance, safe-area policy, Dynamic Type, accessibility, localization and theme requirements?
- Provide referenced asset binaries, licensed fonts, photo crop specification and missing mixed-span styling for account prompt.

## Implementation and impact

Recommended implementation: isolate the screen and presentation state with injected service/router abstractions and resource tokens. This is a proposal, not selected stack evidence.
API impact: unknown; login and recovery endpoints/contracts not supplied. Data impact: unknown; credential persistence and account identity are undecided. Security impact: unknown; masking is observed but storage/transport/logging policy is not. Environment impact: unknown; platform deployment, endpoints and feature configuration are absent.
No analytics scope is approved. Exclusions: inventing destination screens, production prefill, validation/errors, authentication services or theme/localization expansion.
Dependencies: actual assets/fonts; route/API/initial-state decisions; supported-device/accessibility policy; later implementation and test harness. Suggested branch mapping: feature/email-login-reference (proposal; no Jira key exists).

## Definition of done

All components/resources/copy trace to source IDs; missing properties remain visible. Product contracts are approved before behavioral implementation. Unit/UI cases map to components and criteria; actual execution evidence and matching-device visual comparison are required before implementation acceptance. No Jira issue or execution receipt is claimed.

## Unit and UI test subtasks (specifications, not executed)

### UT-EMAIL-001 — Reference model preserves state

Source: observed; categories: initial-state. Components: EMAIL-email-tab, EMAIL-phone-tab, EMAIL-email, EMAIL-password.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Load design-reference presentation model.
2. Inspect selected method and displayed fixture strings.

Expected results:
- Email is visually selected and Phone unselected.
- Email fixture displays emma.wilson@email.com and password representation is ten bullets; this does not approve production prefill.

### UT-EMAIL-002 — Resolve interaction contract: Tap back arrow

Source: unknown; categories: navigation. Components: EMAIL-back.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Obtain approved behavior for Tap back arrow.
2. Inject relevant mock handler/service and invoke the trigger once.
3. Compare emitted action/state with approved contract.

Expected results:
- Pending decision: no destination, handler output, state change or API request is currently approved.
- Once specified, assert precisely the approved action without using welcome examples as evidence.

### UT-EMAIL-003 — Resolve interaction contract: Tap Email tab

Source: unknown; categories: navigation. Components: EMAIL-email-tab.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Obtain approved behavior for Tap Email tab.
2. Inject relevant mock handler/service and invoke the trigger once.
3. Compare emitted action/state with approved contract.

Expected results:
- Pending decision: no destination, handler output, state change or API request is currently approved.
- Once specified, assert precisely the approved action without using welcome examples as evidence.

### UT-EMAIL-004 — Resolve interaction contract: Tap Phone tab

Source: unknown; categories: navigation. Components: EMAIL-phone-tab.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Obtain approved behavior for Tap Phone tab.
2. Inject relevant mock handler/service and invoke the trigger once.
3. Compare emitted action/state with approved contract.

Expected results:
- Pending decision: no destination, handler output, state change or API request is currently approved.
- Once specified, assert precisely the approved action without using welcome examples as evidence.

### UT-EMAIL-005 — Resolve interaction contract: Focus/edit Email address

Source: unknown; categories: validation. Components: EMAIL-email.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Obtain approved behavior for Focus/edit Email address.
2. Inject relevant mock handler/service and invoke the trigger once.
3. Compare emitted action/state with approved contract.

Expected results:
- Pending decision: no destination, handler output, state change or API request is currently approved.
- Once specified, assert precisely the approved action without using welcome examples as evidence.

### UT-EMAIL-006 — Resolve interaction contract: Focus/edit Password

Source: unknown; categories: validation. Components: EMAIL-password.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Obtain approved behavior for Focus/edit Password.
2. Inject relevant mock handler/service and invoke the trigger once.
3. Compare emitted action/state with approved contract.

Expected results:
- Pending decision: no destination, handler output, state change or API request is currently approved.
- Once specified, assert precisely the approved action without using welcome examples as evidence.

### UT-EMAIL-007 — Resolve interaction contract: Tap eye-off icon

Source: unknown; categories: initial-state. Components: EMAIL-visibility.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Obtain approved behavior for Tap eye-off icon.
2. Inject relevant mock handler/service and invoke the trigger once.
3. Compare emitted action/state with approved contract.

Expected results:
- Pending decision: no destination, handler output, state change or API request is currently approved.
- Once specified, assert precisely the approved action without using welcome examples as evidence.

### UT-EMAIL-008 — Resolve interaction contract: Tap Forgot password?

Source: unknown; categories: navigation. Components: EMAIL-forgot.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Obtain approved behavior for Tap Forgot password?.
2. Inject relevant mock handler/service and invoke the trigger once.
3. Compare emitted action/state with approved contract.

Expected results:
- Pending decision: no destination, handler output, state change or API request is currently approved.
- Once specified, assert precisely the approved action without using welcome examples as evidence.

### UT-EMAIL-009 — Resolve interaction contract: Tap Log in

Source: unknown; categories: initial-state. Components: EMAIL-login.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Obtain approved behavior for Tap Log in.
2. Inject relevant mock handler/service and invoke the trigger once.
3. Compare emitted action/state with approved contract.

Expected results:
- Pending decision: no destination, handler output, state change or API request is currently approved.
- Once specified, assert precisely the approved action without using welcome examples as evidence.

### UT-EMAIL-010 — Resolve interaction contract: Tap Create an account

Source: unknown; categories: navigation. Components: EMAIL-account.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Obtain approved behavior for Tap Create an account.
2. Inject relevant mock handler/service and invoke the trigger once.
3. Compare emitted action/state with approved contract.

Expected results:
- Pending decision: no destination, handler output, state change or API request is currently approved.
- Once specified, assert precisely the approved action without using welcome examples as evidence.

### UT-EMAIL-011 — Invalid credentials and errors proposal

Source: proposed; categories: validation, errors. Components: EMAIL-email, EMAIL-password, EMAIL-login.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. After rules/API/error approval, exercise empty, malformed and rejected credentials plus offline/timeout failures with injected service.

Expected results:
- Approved validation controls whether a request occurs.
- Approved error copy and retry state appear; fixture copy provides no error behavior.

### UT-EMAIL-012 — Repeated submit and lifecycle proposal

Source: proposed; categories: rapid-tap, lifecycle. Components: EMAIL-login, EMAIL-password, EMAIL-email.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. After policy approval, issue repeated submit actions while request is pending.
2. Background/recreate presentation during pending request and complete mock response.

Expected results:
- Request count and loading state follow approved concurrency policy.
- Credential/state retention and response handling follow approved lifecycle policy; no rule has yet been chosen.

### UIT-EMAIL-001 — Reference presence and appearance: Login with email

Source: observed; categories: presence, visual. Components: EMAIL-surface.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Present matching 390 × 900 reference-state implementation without keyboard.
2. Inspect component against source node IDs 2:3888.
3. Compare exported geometry, exact text, typography, colors, corner radius and cited resources.

Expected results:
- Component is present at the exported bounds after explicitly documented coordinate translation.
- Observed copy equals [].
- Appearance matches exported source node properties and inspected screenshot; absent resource/crop/font information is recorded as a gap.

### UIT-EMAIL-002 — Reference presence and appearance: Status bar

Source: observed; categories: presence, visual. Components: EMAIL-status.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Present matching 390 × 900 reference-state implementation without keyboard.
2. Inspect component against source node IDs 2:3889, 2:3890, 2:3891, 2:4534, 2:4535, 2:4537, 2:4538, 2:4540, 2:4541.
3. Compare exported geometry, exact text, typography, colors, corner radius and cited resources.

Expected results:
- Component is present at the exported bounds after explicitly documented coordinate translation.
- Observed copy equals ["9:41"].
- Appearance matches exported source node properties and inspected screenshot; absent resource/crop/font information is recorded as a gap.

### UIT-EMAIL-003 — Reference presence and appearance: Login content

Source: observed; categories: presence, visual. Components: EMAIL-content.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Present matching 390 × 900 reference-state implementation without keyboard.
2. Inspect component against source node IDs 2:3895.
3. Compare exported geometry, exact text, typography, colors, corner radius and cited resources.

Expected results:
- Component is present at the exported bounds after explicitly documented coordinate translation.
- Observed copy equals [].
- Appearance matches exported source node properties and inspected screenshot; absent resource/crop/font information is recorded as a gap.

### UIT-EMAIL-004 — Reference presence and appearance: Navigation

Source: observed; categories: presence, visual. Components: EMAIL-navigation.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Present matching 390 × 900 reference-state implementation without keyboard.
2. Inspect component against source node IDs 2:3896, 2:3901.
3. Compare exported geometry, exact text, typography, colors, corner radius and cited resources.

Expected results:
- Component is present at the exported bounds after explicitly documented coordinate translation.
- Observed copy equals [].
- Appearance matches exported source node properties and inspected screenshot; absent resource/crop/font information is recorded as a gap.

### UIT-EMAIL-005 — Reference presence and appearance: arrow-left

Source: observed; categories: presence, visual. Components: EMAIL-back.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Present matching 390 × 900 reference-state implementation without keyboard.
2. Inspect component against source node IDs 2:4543, 2:4544.
3. Compare exported geometry, exact text, typography, colors, corner radius and cited resources.

Expected results:
- Component is present at the exported bounds after explicitly documented coordinate translation.
- Observed copy equals [].
- Appearance matches exported source node properties and inspected screenshot; absent resource/crop/font information is recorded as a gap.

### UIT-EMAIL-006 — Reference presence and appearance: Brand

Source: observed; categories: presence, visual. Components: EMAIL-brand.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Present matching 390 × 900 reference-state implementation without keyboard.
2. Inspect component against source node IDs 2:3898, 2:4546, 2:4547, 2:3900.
3. Compare exported geometry, exact text, typography, colors, corner radius and cited resources.

Expected results:
- Component is present at the exported bounds after explicitly documented coordinate translation.
- Observed copy equals ["field & folk"].
- Appearance matches exported source node properties and inspected screenshot; absent resource/crop/font information is recorded as a gap.

### UIT-EMAIL-007 — Reference presence and appearance: Seasonal harvest

Source: observed; categories: presence, visual. Components: EMAIL-harvest.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Present matching 390 × 900 reference-state implementation without keyboard.
2. Inspect component against source node IDs 2:3902.
3. Compare exported geometry, exact text, typography, colors, corner radius and cited resources.

Expected results:
- Component is present at the exported bounds after explicitly documented coordinate translation.
- Observed copy equals [].
- Appearance matches exported source node properties and inspected screenshot; absent resource/crop/font information is recorded as a gap.

### UIT-EMAIL-008 — Reference presence and appearance: Introduction

Source: observed; categories: presence, visual. Components: EMAIL-intro.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Present matching 390 × 900 reference-state implementation without keyboard.
2. Inspect component against source node IDs 2:3903, 2:3904, 2:3905.
3. Compare exported geometry, exact text, typography, colors, corner radius and cited resources.

Expected results:
- Component is present at the exported bounds after explicitly documented coordinate translation.
- Observed copy equals ["Welcome back.", "Good things are growing. Let’s get you in."].
- Appearance matches exported source node properties and inspected screenshot; absent resource/crop/font information is recorded as a gap.

### UIT-EMAIL-009 — Reference presence and appearance: Login method

Source: observed; categories: presence, visual. Components: EMAIL-methods.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Present matching 390 × 900 reference-state implementation without keyboard.
2. Inspect component against source node IDs 2:3906.
3. Compare exported geometry, exact text, typography, colors, corner radius and cited resources.

Expected results:
- Component is present at the exported bounds after explicitly documented coordinate translation.
- Observed copy equals [].
- Appearance matches exported source node properties and inspected screenshot; absent resource/crop/font information is recorded as a gap.

### UIT-EMAIL-010 — Reference presence and appearance: Method tab

Source: observed; categories: presence, visual. Components: EMAIL-email-tab.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Present matching 390 × 900 reference-state implementation without keyboard.
2. Inspect component against source node IDs 2:3907, 2:3908.
3. Compare exported geometry, exact text, typography, colors, corner radius and cited resources.

Expected results:
- Component is present at the exported bounds after explicitly documented coordinate translation.
- Observed copy equals ["Email"].
- Appearance matches exported source node properties and inspected screenshot; absent resource/crop/font information is recorded as a gap.

### UIT-EMAIL-011 — Reference presence and appearance: Method tab

Source: observed; categories: presence, visual. Components: EMAIL-phone-tab.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Present matching 390 × 900 reference-state implementation without keyboard.
2. Inspect component against source node IDs 2:3909, 2:3910.
3. Compare exported geometry, exact text, typography, colors, corner radius and cited resources.

Expected results:
- Component is present at the exported bounds after explicitly documented coordinate translation.
- Observed copy equals ["Phone"].
- Appearance matches exported source node properties and inspected screenshot; absent resource/crop/font information is recorded as a gap.

### UIT-EMAIL-012 — Reference presence and appearance: Email credentials

Source: observed; categories: presence, visual. Components: EMAIL-credentials.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Present matching 390 × 900 reference-state implementation without keyboard.
2. Inspect component against source node IDs 2:3911.
3. Compare exported geometry, exact text, typography, colors, corner radius and cited resources.

Expected results:
- Component is present at the exported bounds after explicitly documented coordinate translation.
- Observed copy equals [].
- Appearance matches exported source node properties and inspected screenshot; absent resource/crop/font information is recorded as a gap.

### UIT-EMAIL-013 — Reference presence and appearance: Form field

Source: observed; categories: presence, visual. Components: EMAIL-email.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Present matching 390 × 900 reference-state implementation without keyboard.
2. Inspect component against source node IDs 2:3912, 2:3913, 2:3914, 2:4549, 2:4550, 2:3916.
3. Compare exported geometry, exact text, typography, colors, corner radius and cited resources.

Expected results:
- Component is present at the exported bounds after explicitly documented coordinate translation.
- Observed copy equals ["Email address", "emma.wilson@email.com"].
- Appearance matches exported source node properties and inspected screenshot; absent resource/crop/font information is recorded as a gap.

### UIT-EMAIL-014 — Reference presence and appearance: Form field

Source: observed; categories: presence, visual. Components: EMAIL-password.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Present matching 390 × 900 reference-state implementation without keyboard.
2. Inspect component against source node IDs 2:3917, 2:3918, 2:3919, 2:4552, 2:4553, 2:3921, 2:4555, 2:4556.
3. Compare exported geometry, exact text, typography, colors, corner radius and cited resources.

Expected results:
- Component is present at the exported bounds after explicitly documented coordinate translation.
- Observed copy equals ["Password", "••••••••••"].
- Appearance matches exported source node properties and inspected screenshot; absent resource/crop/font information is recorded as a gap.

### UIT-EMAIL-015 — Reference presence and appearance: eye-off

Source: observed; categories: presence, visual. Components: EMAIL-visibility.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Present matching 390 × 900 reference-state implementation without keyboard.
2. Inspect component against source node IDs 2:4555, 2:4556.
3. Compare exported geometry, exact text, typography, colors, corner radius and cited resources.

Expected results:
- Component is present at the exported bounds after explicitly documented coordinate translation.
- Observed copy equals [].
- Appearance matches exported source node properties and inspected screenshot; absent resource/crop/font information is recorded as a gap.

### UIT-EMAIL-016 — Reference presence and appearance: Forgot password

Source: observed; categories: presence, visual. Components: EMAIL-forgot.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Present matching 390 × 900 reference-state implementation without keyboard.
2. Inspect component against source node IDs 2:3923.
3. Compare exported geometry, exact text, typography, colors, corner radius and cited resources.

Expected results:
- Component is present at the exported bounds after explicitly documented coordinate translation.
- Observed copy equals ["Forgot password?"].
- Appearance matches exported source node properties and inspected screenshot; absent resource/crop/font information is recorded as a gap.

### UIT-EMAIL-017 — Reference presence and appearance: Button

Source: observed; categories: presence, visual. Components: EMAIL-login.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Present matching 390 × 900 reference-state implementation without keyboard.
2. Inspect component against source node IDs 2:3924, 2:3925, 2:4558, 2:4559.
3. Compare exported geometry, exact text, typography, colors, corner radius and cited resources.

Expected results:
- Component is present at the exported bounds after explicitly documented coordinate translation.
- Observed copy equals ["Log in"].
- Appearance matches exported source node properties and inspected screenshot; absent resource/crop/font information is recorded as a gap.

### UIT-EMAIL-018 — Reference presence and appearance: Sign up link

Source: observed; categories: presence, visual. Components: EMAIL-account.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Present matching 390 × 900 reference-state implementation without keyboard.
2. Inspect component against source node IDs 2:3928.
3. Compare exported geometry, exact text, typography, colors, corner radius and cited resources.

Expected results:
- Component is present at the exported bounds after explicitly documented coordinate translation.
- Observed copy equals ["New to the farm? Create an account"].
- Appearance matches exported source node properties and inspected screenshot; absent resource/crop/font information is recorded as a gap.

### UIT-EMAIL-019 — Reference presence and appearance: Trust message

Source: observed; categories: presence, visual. Components: EMAIL-trust.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Present matching 390 × 900 reference-state implementation without keyboard.
2. Inspect component against source node IDs 2:3929, 2:4561, 2:4562, 2:3931.
3. Compare exported geometry, exact text, typography, colors, corner radius and cited resources.

Expected results:
- Component is present at the exported bounds after explicitly documented coordinate translation.
- Observed copy equals ["Your information stays safe with us."].
- Appearance matches exported source node properties and inspected screenshot; absent resource/crop/font information is recorded as a gap.

### UIT-EMAIL-020 — Reference presence and appearance: Home indicator

Source: observed; categories: presence, visual. Components: EMAIL-home.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Present matching 390 × 900 reference-state implementation without keyboard.
2. Inspect component against source node IDs 2:3932, 2:3933.
3. Compare exported geometry, exact text, typography, colors, corner radius and cited resources.

Expected results:
- Component is present at the exported bounds after explicitly documented coordinate translation.
- Observed copy equals [].
- Appearance matches exported source node properties and inspected screenshot; absent resource/crop/font information is recorded as a gap.

### UIT-EMAIL-021 — Accessibility proposal

Source: proposed; categories: accessibility. Components: EMAIL-surface, EMAIL-status, EMAIL-content, EMAIL-navigation, EMAIL-back, EMAIL-brand, EMAIL-harvest, EMAIL-intro, EMAIL-methods, EMAIL-email-tab, EMAIL-phone-tab, EMAIL-credentials, EMAIL-email, EMAIL-password, EMAIL-visibility, EMAIL-forgot, EMAIL-login, EMAIL-account, EMAIL-trust, EMAIL-home.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. After approval of accessibility contract, enable VoiceOver.
2. Traverse screen and inspect labels, traits, selected Email state, form labels and password visibility state.
3. Measure interactive target areas and review decorative focus.

Expected results:
- Approved reading order and labels are used.
- Control targets and contrast meet approved requirements; reference 18/22/38-unit visible shapes alone do not establish target compliance.
- Decorative icons do not duplicate meaningful announcements.

### UIT-EMAIL-022 — Responsive and keyboard proposal

Source: proposed; categories: responsive. Components: EMAIL-content, EMAIL-home, EMAIL-email, EMAIL-password, EMAIL-login.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. After device/safe-area contract approval, present on smallest and largest supported devices.
2. Focus each input and show keyboard; increase text size to supported maximum.

Expected results:
- No clipping or overlap under approved layout policy.
- Inputs and submission remain reachable; status/home regions follow approved system-safe-area treatment.

### UIT-EMAIL-023 — Pending interaction: Tap back arrow

Source: unknown; categories: navigation. Components: EMAIL-back.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Obtain approved interaction and destination/state contract.
2. Present approved initial state.
3. Perform Tap back arrow.
4. Observe output and, where applicable, exercise return navigation.

Expected results:
- Pending: destination/state, guard and back behavior are unknown.
- After approval, observed output and return/retention must match that decision; no production behavior asserted by this draft.

### UIT-EMAIL-024 — Pending interaction: Tap Email tab

Source: unknown; categories: navigation. Components: EMAIL-email-tab.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Obtain approved interaction and destination/state contract.
2. Present approved initial state.
3. Perform Tap Email tab.
4. Observe output and, where applicable, exercise return navigation.

Expected results:
- Pending: destination/state, guard and back behavior are unknown.
- After approval, observed output and return/retention must match that decision; no production behavior asserted by this draft.

### UIT-EMAIL-025 — Pending interaction: Tap Phone tab

Source: unknown; categories: navigation. Components: EMAIL-phone-tab.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Obtain approved interaction and destination/state contract.
2. Present approved initial state.
3. Perform Tap Phone tab.
4. Observe output and, where applicable, exercise return navigation.

Expected results:
- Pending: destination/state, guard and back behavior are unknown.
- After approval, observed output and return/retention must match that decision; no production behavior asserted by this draft.

### UIT-EMAIL-026 — Pending interaction: Focus/edit Email address

Source: unknown; categories: validation. Components: EMAIL-email.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Obtain approved interaction and destination/state contract.
2. Present approved initial state.
3. Perform Focus/edit Email address.
4. Observe output and, where applicable, exercise return navigation.

Expected results:
- Pending: destination/state, guard and back behavior are unknown.
- After approval, observed output and return/retention must match that decision; no production behavior asserted by this draft.

### UIT-EMAIL-027 — Pending interaction: Focus/edit Password

Source: unknown; categories: validation. Components: EMAIL-password.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Obtain approved interaction and destination/state contract.
2. Present approved initial state.
3. Perform Focus/edit Password.
4. Observe output and, where applicable, exercise return navigation.

Expected results:
- Pending: destination/state, guard and back behavior are unknown.
- After approval, observed output and return/retention must match that decision; no production behavior asserted by this draft.

### UIT-EMAIL-028 — Pending interaction: Tap eye-off icon

Source: unknown; categories: validation. Components: EMAIL-visibility.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Obtain approved interaction and destination/state contract.
2. Present approved initial state.
3. Perform Tap eye-off icon.
4. Observe output and, where applicable, exercise return navigation.

Expected results:
- Pending: destination/state, guard and back behavior are unknown.
- After approval, observed output and return/retention must match that decision; no production behavior asserted by this draft.

### UIT-EMAIL-029 — Pending interaction: Tap Forgot password?

Source: unknown; categories: navigation. Components: EMAIL-forgot.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Obtain approved interaction and destination/state contract.
2. Present approved initial state.
3. Perform Tap Forgot password?.
4. Observe output and, where applicable, exercise return navigation.

Expected results:
- Pending: destination/state, guard and back behavior are unknown.
- After approval, observed output and return/retention must match that decision; no production behavior asserted by this draft.

### UIT-EMAIL-030 — Pending interaction: Tap Log in

Source: unknown; categories: validation. Components: EMAIL-login.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Obtain approved interaction and destination/state contract.
2. Present approved initial state.
3. Perform Tap Log in.
4. Observe output and, where applicable, exercise return navigation.

Expected results:
- Pending: destination/state, guard and back behavior are unknown.
- After approval, observed output and return/retention must match that decision; no production behavior asserted by this draft.

### UIT-EMAIL-031 — Pending interaction: Tap Create an account

Source: unknown; categories: navigation. Components: EMAIL-account.

Preconditions: Design-reference fixture available; implementation/test harness is pending.

Steps:
1. Obtain approved interaction and destination/state contract.
2. Present approved initial state.
3. Perform Tap Create an account.
4. Observe output and, where applicable, exercise return navigation.

Expected results:
- Pending: destination/state, guard and back behavior are unknown.
- After approval, observed output and return/retention must match that decision; no production behavior asserted by this draft.

## Evidence and access limits

- Offline source export and screenshot only; no live Figma/Jira calls or prototype evidence.
- Referenced asset binaries are not included in the task directory; asset paths are references, not verified binary contents.
- No app source, simulator/device capture, workflow run/nonce or execution receipts supplied; no visual metrics, XCTest/XCUITest or workflow gate claimed.
- Draft specification and tests only; not approved for implementation or Jira publication.
