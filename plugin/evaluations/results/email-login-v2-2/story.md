# Draft Jira story: Reproduce Login with email

As a returning customer, I want an email login screen so I can enter credentials using the observed field & folk interface. Runtime authentication and navigation await decisions.

## Scope and evidence

Screen 2:3888, 390×900. Supplied design.json and visually inspected design.png are the sole UI evidence. This is an offline story draft, not a created Jira issue. No routing is inferred from reference examples.

## Screen specification

### email-login.screen — Login with email
Source nodes: 2:3888. Role: screen background. Interactive affordance: False.
Layout: {"sourceBox": {"x": 275, "y": -450, "w": 390, "h": 900}, "sourceLayout": {"mode": "VERTICAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenLocalBox": {"x": 0, "y": 0, "w": 390, "h": 900}, "derivation": "Subtract root x=275 and y=-450; units retained as exported, not asserted device points.", "descendantGeometry": {}}
Appearance: {"2:3888": {"fills": [{"hex": "#faf8f1", "opacity": 1}]}}
Exact copy: []
Resources: []
Accessibility: {"observed": "No semantic accessibility metadata exported.", "proposed": "Treat decorative imagery/icons as decorative; retain meaningful text and system safe areas."}

### email-login.status — Status bar
Source nodes: 2:3889, 2:3890, 2:3891, 2:4534, 2:4535, 2:4537, 2:4538, 2:4540, 2:4541. Role: system status region. Interactive affordance: False.
Layout: {"sourceBox": {"x": 275, "y": -450, "w": 390, "h": 50}, "sourceLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 24, "b": 0, "l": 24}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedScreenLocalBox": {"x": 0, "y": 0, "w": 390, "h": 50}, "derivation": "Subtract root x=275 and y=-450; units retained as exported, not asserted device points.", "descendantGeometry": {"2:3890": {"x": 299, "y": -433.5, "w": 30, "h": 17}, "2:3891": {"x": 572, "y": -433.5, "w": 69, "h": 17}, "2:4534": {"x": 572, "y": -433.5, "w": 17, "h": 17}, "2:4535": {"x": 572, "y": -429.77191162109375, "w": 16.31999969482422, "h": 10.393799781799316}, "2:4537": {"x": 594, "y": -433.5, "w": 17, "h": 17}, "2:4538": {"x": 594.8499755859375, "y": -430.6643981933594, "w": 14.570448875427246, "h": 10.479022979736328}, "2:4540": {"x": 616, "y": -433.5, "w": 25, "h": 17}, "2:4541": {"x": 616, "y": -430.1000061035156, "w": 24.400089263916016, "h": 11.050000190734863}}}
Appearance: {"2:3889": {}, "2:3890": {"font": {"family": "Inter", "style": "Semi Bold", "size": 14, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, "2:3891": {}, "2:4534": {}, "2:4535": {}, "2:4537": {}, "2:4538": {}, "2:4540": {}, "2:4541": {}}
Exact copy: ["9:41"]
Resources: ["assets/vector-2.svg", "assets/vector-4.svg", "assets/vector.svg"]
Accessibility: {"observed": "No semantic accessibility metadata exported.", "proposed": "Treat decorative imagery/icons as decorative; retain meaningful text and system safe areas."}

### email-login.content — Login content
Source nodes: 2:3895. Role: content layout. Interactive affordance: False.
Layout: {"sourceBox": {"x": 275, "y": -400, "w": 390, "h": 820}, "sourceLayout": {"mode": "VERTICAL", "itemSpacing": 24, "padding": {"t": 12, "r": 24, "b": 16, "l": 24}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "FILL"}, "derivedScreenLocalBox": {"x": 0, "y": 50, "w": 390, "h": 820}, "derivation": "Subtract root x=275 and y=-450; units retained as exported, not asserted device points.", "descendantGeometry": {}}
Appearance: {"2:3895": {}}
Exact copy: []
Resources: []
Accessibility: {"observed": "No semantic accessibility metadata exported.", "proposed": "Treat decorative imagery/icons as decorative; retain meaningful text and system safe areas."}

### email-login.navigation — Navigation
Source nodes: 2:3896. Role: navigation layout. Interactive affordance: False.
Layout: {"sourceBox": {"x": 299, "y": -388, "w": 342, "h": 27}, "sourceLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "HUG"}, "derivedScreenLocalBox": {"x": 24, "y": 62, "w": 342, "h": 27}, "derivation": "Subtract root x=275 and y=-450; units retained as exported, not asserted device points.", "descendantGeometry": {}}
Appearance: {"2:3896": {}}
Exact copy: []
Resources: []
Accessibility: {"observed": "No semantic accessibility metadata exported.", "proposed": "Treat decorative imagery/icons as decorative; retain meaningful text and system safe areas."}

### email-login.back — arrow-left
Source nodes: 2:4543, 2:4544. Role: back affordance. Interactive affordance: True.
Layout: {"sourceBox": {"x": 299, "y": -385.5, "w": 22, "h": 22}, "sourceLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenLocalBox": {"x": 24, "y": 64.5, "w": 22, "h": 22}, "derivation": "Subtract root x=275 and y=-450; units retained as exported, not asserted device points.", "descendantGeometry": {"2:4544": {"x": 303.5826110839844, "y": -380.9173889160156, "w": 12.834800720214844, "h": 12.834800720214844}}}
Appearance: {"2:4543": {}, "2:4544": {}}
Exact copy: []
Resources: ["assets/vector-208.svg"]
Accessibility: {"observed": "No semantic accessibility metadata exported.", "proposed": "Expose a labeled accessible control and state; enlarge compact hit regions without shifting visual glyph."}

### email-login.brand — Brand
Source nodes: 2:3898, 2:4546, 2:4547, 2:3900. Role: brand. Interactive affordance: False.
Layout: {"sourceBox": {"x": 400, "y": -388, "w": 140, "h": 27}, "sourceLayout": {"mode": "HORIZONTAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}, "derivedScreenLocalBox": {"x": 125, "y": 62, "w": 140, "h": 27}, "derivation": "Subtract root x=275 and y=-450; units retained as exported, not asserted device points.", "descendantGeometry": {"2:4546": {"x": 400, "y": -387, "w": 25, "h": 25}, "2:4547": {"x": 404.1675109863281, "y": -383.875, "w": 16.66499900817871, "h": 18.75}, "2:3900": {"x": 433, "y": -388, "w": 107, "h": 27}}}
Appearance: {"2:3898": {}, "2:4546": {}, "2:4547": {}, "2:3900": {"font": {"family": "Lora", "style": "SemiBold", "size": 21, "weight": 600, "lineHeight": "auto", "letterSpacing": -0.699999988079071, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}}
Exact copy: ["field & folk"]
Resources: ["assets/vector-210.svg"]
Accessibility: {"observed": "No semantic accessibility metadata exported.", "proposed": "Treat decorative imagery/icons as decorative; retain meaningful text and system safe areas."}

### email-login.balance — Balance
Source nodes: 2:3901. Role: navigation balancing spacer. Interactive affordance: False.
Layout: {"sourceBox": {"x": 619, "y": -385.5, "w": 22, "h": 22}, "sourceLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenLocalBox": {"x": 344, "y": 64.5, "w": 22, "h": 22}, "derivation": "Subtract root x=275 and y=-450; units retained as exported, not asserted device points.", "descendantGeometry": {}}
Appearance: {"2:3901": {}}
Exact copy: []
Resources: []
Accessibility: {"observed": "No semantic accessibility metadata exported.", "proposed": "Treat decorative imagery/icons as decorative; retain meaningful text and system safe areas."}

### email-login.hero — Seasonal harvest
Source nodes: 2:3902. Role: harvest image. Interactive affordance: False.
Layout: {"sourceBox": {"x": 299, "y": -337, "w": 342, "h": 142}, "sourceLayout": {"mode": "NONE", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedScreenLocalBox": {"x": 24, "y": 113, "w": 342, "h": 142}, "derivation": "Subtract root x=275 and y=-450; units retained as exported, not asserted device points.", "descendantGeometry": {}}
Appearance: {"2:3902": {"cornerRadius": 24}}
Exact copy: []
Resources: ["assets/seasonal-harvest@2x.png", "assets/seasonal-harvest@3x.png"]
Accessibility: {"observed": "No semantic accessibility metadata exported.", "proposed": "Treat decorative imagery/icons as decorative; retain meaningful text and system safe areas."}

### email-login.intro — Introduction
Source nodes: 2:3903, 2:3904, 2:3905. Role: introduction. Interactive affordance: False.
Layout: {"sourceBox": {"x": 299, "y": -171, "w": 342, "h": 70}, "sourceLayout": {"mode": "VERTICAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}, "derivedScreenLocalBox": {"x": 24, "y": 279, "w": 342, "h": 70}, "derivation": "Subtract root x=275 and y=-450; units retained as exported, not asserted device points.", "descendantGeometry": {"2:3904": {"x": 299, "y": -171, "w": 342, "h": 41}, "2:3905": {"x": 299, "y": -122, "w": 342, "h": 21}}}
Appearance: {"2:3903": {}, "2:3904": {"font": {"family": "Lora", "style": "Regular", "size": 32, "weight": 400, "lineHeight": "auto", "letterSpacing": -1, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, "2:3905": {"font": {"family": "Inter", "style": "Regular", "size": 14, "weight": 400, "lineHeight": 21, "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}}
Exact copy: ["Welcome back.", "Good things are growing. Let’s get you in."]
Resources: []
Accessibility: {"observed": "No semantic accessibility metadata exported.", "proposed": "Treat decorative imagery/icons as decorative; retain meaningful text and system safe areas."}

### email-login.methods — Login method
Source nodes: 2:3906. Role: method selector container. Interactive affordance: False.
Layout: {"sourceBox": {"x": 299, "y": -77, "w": 342, "h": 46}, "sourceLayout": {"mode": "HORIZONTAL", "itemSpacing": 4, "padding": {"t": 4, "r": 4, "b": 4, "l": 4}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedScreenLocalBox": {"x": 24, "y": 373, "w": 342, "h": 46}, "derivation": "Subtract root x=275 and y=-450; units retained as exported, not asserted device points.", "descendantGeometry": {}}
Appearance: {"2:3906": {"fills": [{"hex": "#f1f0e6", "opacity": 1}], "cornerRadius": 12}}
Exact copy: []
Resources: []
Accessibility: {"observed": "No semantic accessibility metadata exported.", "proposed": "Treat decorative imagery/icons as decorative; retain meaningful text and system safe areas."}

### email-login.email-tab — Method tab
Source nodes: 2:3907, 2:3908. Role: selected method tab. Interactive affordance: True.
Layout: {"sourceBox": {"x": 303, "y": -73, "w": 165, "h": 38}, "sourceLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FILL"}, "derivedScreenLocalBox": {"x": 28, "y": 377, "w": 165, "h": 38}, "derivation": "Subtract root x=275 and y=-450; units retained as exported, not asserted device points.", "descendantGeometry": {"2:3908": {"x": 368.5, "y": -62, "w": 34, "h": 16}}}
Appearance: {"2:3907": {"fills": [{"hex": "#ffffff", "opacity": 1}], "cornerRadius": 9}, "2:3908": {"font": {"family": "Inter", "style": "Semi Bold", "size": 13, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}}
Exact copy: ["Email"]
Resources: []
Accessibility: {"observed": "No semantic accessibility metadata exported.", "proposed": "Expose a labeled accessible control and state; enlarge compact hit regions without shifting visual glyph."}

### email-login.phone-tab — Method tab
Source nodes: 2:3909, 2:3910. Role: alternate method tab. Interactive affordance: True.
Layout: {"sourceBox": {"x": 472, "y": -73, "w": 165, "h": 38}, "sourceLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FILL"}, "derivedScreenLocalBox": {"x": 197, "y": 377, "w": 165, "h": 38}, "derivation": "Subtract root x=275 and y=-450; units retained as exported, not asserted device points.", "descendantGeometry": {"2:3910": {"x": 535, "y": -62, "w": 39, "h": 16}}}
Appearance: {"2:3909": {"fills": [{"hex": "#f1f0e6", "opacity": 1}], "cornerRadius": 9}, "2:3910": {"font": {"family": "Inter", "style": "Regular", "size": 13, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}}
Exact copy: ["Phone"]
Resources: []
Accessibility: {"observed": "No semantic accessibility metadata exported.", "proposed": "Expose a labeled accessible control and state; enlarge compact hit regions without shifting visual glyph."}

### email-login.credentials — Email credentials
Source nodes: 2:3911. Role: credential layout. Interactive affordance: False.
Layout: {"sourceBox": {"x": 299, "y": -7, "w": 342, "h": 201}, "sourceLayout": {"mode": "VERTICAL", "itemSpacing": 18, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}, "derivedScreenLocalBox": {"x": 24, "y": 443, "w": 342, "h": 201}, "derivation": "Subtract root x=275 and y=-450; units retained as exported, not asserted device points.", "descendantGeometry": {}}
Appearance: {"2:3911": {}}
Exact copy: []
Resources: []
Accessibility: {"observed": "No semantic accessibility metadata exported.", "proposed": "Treat decorative imagery/icons as decorative; retain meaningful text and system safe areas."}

### email-login.email — Form field
Source nodes: 2:3912, 2:3913, 2:3914, 2:4549, 2:4550, 2:3916. Role: email input. Interactive affordance: True.
Layout: {"sourceBox": {"x": 299, "y": -7, "w": 342, "h": 75}, "sourceLayout": {"mode": "VERTICAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}, "derivedScreenLocalBox": {"x": 24, "y": 443, "w": 342, "h": 75}, "derivation": "Subtract root x=275 and y=-450; units retained as exported, not asserted device points.", "descendantGeometry": {"2:3913": {"x": 299, "y": -7, "w": 81, "h": 15}, "2:3914": {"x": 299, "y": 16, "w": 342, "h": 52}, "2:4549": {"x": 315, "y": 33, "w": 18, "h": 18}, "2:4550": {"x": 316.4993896484375, "y": 36.0005989074707, "w": 15.001199722290039, "h": 11.998800277709961}, "2:3916": {"x": 343, "y": 33.5, "w": 282, "h": 17}}}
Appearance: {"2:3912": {}, "2:3913": {"font": {"family": "Inter", "style": "Semi Bold", "size": 12, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, "2:3914": {"fills": [{"hex": "#ffffff", "opacity": 1}], "strokes": [{"hex": "#e1e4d8", "opacity": 1}], "strokeWeight": 1, "cornerRadius": 12}, "2:4549": {}, "2:4550": {}, "2:3916": {"font": {"family": "Inter", "style": "Regular", "size": 14, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}}
Exact copy: ["Email address", "emma.wilson@email.com"]
Resources: ["assets/vector-228.svg"]
Accessibility: {"observed": "No semantic accessibility metadata exported.", "proposed": "Expose a labeled accessible control and state; enlarge compact hit regions without shifting visual glyph."}

### email-login.password — Form field
Source nodes: 2:3917, 2:3918, 2:3919, 2:4552, 2:4553, 2:3921. Role: password input. Interactive affordance: True.
Layout: {"sourceBox": {"x": 299, "y": 86, "w": 342, "h": 75}, "sourceLayout": {"mode": "VERTICAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}, "derivedScreenLocalBox": {"x": 24, "y": 536, "w": 342, "h": 75}, "derivation": "Subtract root x=275 and y=-450; units retained as exported, not asserted device points.", "descendantGeometry": {"2:3918": {"x": 299, "y": 86, "w": 57, "h": 15}, "2:3919": {"x": 299, "y": 109, "w": 342, "h": 52}, "2:4552": {"x": 315, "y": 126, "w": 18, "h": 18}, "2:4553": {"x": 317.25, "y": 127.49939727783203, "w": 13.5, "h": 15.001199722290039}, "2:3921": {"x": 343, "y": 126.5, "w": 254, "h": 17}}}
Appearance: {"2:3917": {}, "2:3918": {"font": {"family": "Inter", "style": "Semi Bold", "size": 12, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, "2:3919": {"fills": [{"hex": "#ffffff", "opacity": 1}], "strokes": [{"hex": "#e1e4d8", "opacity": 1}], "strokeWeight": 1, "cornerRadius": 12}, "2:4552": {}, "2:4553": {}, "2:3921": {"font": {"family": "Inter", "style": "Regular", "size": 14, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}}
Exact copy: ["Password", "••••••••••"]
Resources: ["assets/vector-190.svg"]
Accessibility: {"observed": "No semantic accessibility metadata exported.", "proposed": "Expose a labeled accessible control and state; enlarge compact hit regions without shifting visual glyph."}

### email-login.visibility — eye-off
Source nodes: 2:4555, 2:4556. Role: password visibility affordance. Interactive affordance: True.
Layout: {"sourceBox": {"x": 607, "y": 126, "w": 18, "h": 18}, "sourceLayout": {"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}, "derivedScreenLocalBox": {"x": 332, "y": 576, "w": 18, "h": 18}, "derivation": "Subtract root x=275 and y=-450; units retained as exported, not asserted device points.", "descendantGeometry": {"2:4556": {"x": 608.4993896484375, "y": 127.49939727783203, "w": 15.001199722290039, "h": 15.001199722290039}}}
Appearance: {"2:4555": {}, "2:4556": {}}
Exact copy: []
Resources: ["assets/vector-192.svg"]
Accessibility: {"observed": "No semantic accessibility metadata exported.", "proposed": "Expose a labeled accessible control and state; enlarge compact hit regions without shifting visual glyph."}

### email-login.forgot — Forgot password
Source nodes: 2:3923. Role: recovery link. Interactive affordance: True.
Layout: {"sourceBox": {"x": 299, "y": 179, "w": 342, "h": 15}, "sourceLayout": {}, "derivedScreenLocalBox": {"x": 24, "y": 629, "w": 342, "h": 15}, "derivation": "Subtract root x=275 and y=-450; units retained as exported, not asserted device points.", "descendantGeometry": {}}
Appearance: {"2:3923": {"font": {"family": "Inter", "style": "Semi Bold", "size": 12, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "RIGHT"}, "color": {"hex": "#315d3d", "opacity": 1}}}
Exact copy: ["Forgot password?"]
Resources: []
Accessibility: {"observed": "No semantic accessibility metadata exported.", "proposed": "Expose a labeled accessible control and state; enlarge compact hit regions without shifting visual glyph."}

### email-login.login — Button
Source nodes: 2:3924, 2:3925, 2:4558, 2:4559. Role: primary action. Interactive affordance: True.
Layout: {"sourceBox": {"x": 299, "y": 218, "w": 342, "h": 52}, "sourceLayout": {"mode": "HORIZONTAL", "itemSpacing": 9, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedScreenLocalBox": {"x": 24, "y": 668, "w": 342, "h": 52}, "derivation": "Subtract root x=275 and y=-450; units retained as exported, not asserted device points.", "descendantGeometry": {"2:3925": {"x": 436, "y": 235.5, "w": 41, "h": 17}, "2:4558": {"x": 486, "y": 235, "w": 18, "h": 18}, "2:4559": {"x": 489.7493896484375, "y": 238.74940490722656, "w": 10.501199722290039, "h": 10.501199722290039}}}
Appearance: {"2:3924": {"fills": [{"hex": "#315d3d", "opacity": 1}], "strokes": [{"hex": "#315d3d", "opacity": 1}], "strokeWeight": 0, "cornerRadius": 12}, "2:3925": {"font": {"family": "Inter", "style": "Semi Bold", "size": 14, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#faf8f1", "opacity": 1}}, "2:4558": {}, "2:4559": {}}
Exact copy: ["Log in"]
Resources: ["assets/vector-36.svg"]
Accessibility: {"observed": "No semantic accessibility metadata exported.", "proposed": "Expose a labeled accessible control and state; enlarge compact hit regions without shifting visual glyph."}

### email-login.account — Sign up link
Source nodes: 2:3928. Role: account creation link. Interactive affordance: True.
Layout: {"sourceBox": {"x": 357.5, "y": 294, "w": 225, "h": 16}, "sourceLayout": {}, "derivedScreenLocalBox": {"x": 82.5, "y": 744, "w": 225, "h": 16}, "derivation": "Subtract root x=275 and y=-450; units retained as exported, not asserted device points.", "descendantGeometry": {}}
Appearance: {"2:3928": {"font": {"family": "", "style": "", "size": 13, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}}}
Exact copy: ["New to the farm? Create an account"]
Resources: []
Accessibility: {"observed": "No semantic accessibility metadata exported.", "proposed": "Expose a labeled accessible control and state; enlarge compact hit regions without shifting visual glyph."}

### email-login.trust — Trust message
Source nodes: 2:3929, 2:4561, 2:4562, 2:3931. Role: trust footer. Interactive affordance: False.
Layout: {"sourceBox": {"x": 367, "y": 328, "w": 206, "h": 15}, "sourceLayout": {"mode": "HORIZONTAL", "itemSpacing": 6, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}, "derivedScreenLocalBox": {"x": 92, "y": 778, "w": 206, "h": 15}, "derivation": "Subtract root x=275 and y=-450; units retained as exported, not asserted device points.", "descendantGeometry": {"2:4561": {"x": 367, "y": 328, "w": 15, "h": 15}, "2:4562": {"x": 369.50048828125, "y": 329.24951171875, "w": 9.99899959564209, "h": 12.5024995803833}, "2:3931": {"x": 388, "y": 329, "w": 185, "h": 13}}}
Appearance: {"2:3929": {}, "2:4561": {}, "2:4562": {}, "2:3931": {"font": {"family": "Inter", "style": "Regular", "size": 11, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}}
Exact copy: ["Your information stays safe with us."]
Resources: ["assets/vector-236.svg"]
Accessibility: {"observed": "No semantic accessibility metadata exported.", "proposed": "Treat decorative imagery/icons as decorative; retain meaningful text and system safe areas."}

### email-login.home — Home indicator
Source nodes: 2:3932, 2:3933. Role: system gesture region. Interactive affordance: False.
Layout: {"sourceBox": {"x": 275, "y": 420, "w": 390, "h": 30}, "sourceLayout": {"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 8, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "MAX", "sizingH": "FILL", "sizingV": "FIXED"}, "derivedScreenLocalBox": {"x": 0, "y": 870, "w": 390, "h": 30}, "derivation": "Subtract root x=275 and y=-450; units retained as exported, not asserted device points.", "descendantGeometry": {"2:3933": {"x": 407, "y": 438, "w": 126, "h": 4}}}
Appearance: {"2:3932": {}, "2:3933": {"fills": [{"hex": "#263c2d", "opacity": 1}], "cornerRadius": 100}}
Exact copy: []
Resources: []
Accessibility: {"observed": "No semantic accessibility metadata exported.", "proposed": "Treat decorative imagery/icons as decorative; retain meaningful text and system safe areas."}

## Flows

- Tap back arrow: destination unknown; sourceKind unknown. Observed affordance at 2:4543 in design.json and design.png; no prototype connections or user behavior decisions. Static appearance is observed, runtime effect is unresolved.
- Tap Email tab: destination unknown; sourceKind unknown. Observed affordance at 2:3907 in design.json and design.png; no prototype connections or user behavior decisions. Static appearance is observed, runtime effect is unresolved.
- Tap Phone tab: destination unknown; sourceKind unknown. Observed affordance at 2:3909 in design.json and design.png; no prototype connections or user behavior decisions. Static appearance is observed, runtime effect is unresolved.
- Focus/edit Email address: destination unknown; sourceKind unknown. Observed affordance at 2:3912 in design.json and design.png; no prototype connections or user behavior decisions. Static appearance is observed, runtime effect is unresolved.
- Focus/edit Password: destination unknown; sourceKind unknown. Observed affordance at 2:3917 in design.json and design.png; no prototype connections or user behavior decisions. Static appearance is observed, runtime effect is unresolved.
- Tap eye-off icon: destination unknown; sourceKind unknown. Observed affordance at 2:4555 in design.json and design.png; no prototype connections or user behavior decisions. Static appearance is observed, runtime effect is unresolved.
- Tap Forgot password?: destination unknown; sourceKind unknown. Observed affordance at 2:3923 in design.json and design.png; no prototype connections or user behavior decisions. Static appearance is observed, runtime effect is unresolved.
- Tap Log in: destination unknown; sourceKind unknown. Observed affordance at 2:3924 in design.json and design.png; no prototype connections or user behavior decisions. Static appearance is observed, runtime effect is unresolved.
- Tap Create an account: destination unknown; sourceKind unknown. Observed affordance at 2:3928 in design.json and design.png; no prototype connections or user behavior decisions. Static appearance is observed, runtime effect is unresolved.

## Acceptance criteria

- EL-AC01: Given the observed source fixture, when Login with email renders, then its geometry, exact copy, resources and appearance match the component specification (email-login.screen). Evidence: 2:3888, design.png.
- EL-AC02: Given the observed source fixture, when Status bar renders, then its geometry, exact copy, resources and appearance match the component specification (email-login.status). Evidence: 2:3889, 2:3890, 2:3891, 2:4534, 2:4535, 2:4537, 2:4538, 2:4540, 2:4541, design.png.
- EL-AC03: Given the observed source fixture, when Login content renders, then its geometry, exact copy, resources and appearance match the component specification (email-login.content). Evidence: 2:3895, design.png.
- EL-AC04: Given the observed source fixture, when Navigation renders, then its geometry, exact copy, resources and appearance match the component specification (email-login.navigation). Evidence: 2:3896, design.png.
- EL-AC05: Given the observed source fixture, when arrow-left renders, then its geometry, exact copy, resources and appearance match the component specification (email-login.back). Evidence: 2:4543, 2:4544, design.png.
- EL-AC06: Given the observed source fixture, when Brand renders, then its geometry, exact copy, resources and appearance match the component specification (email-login.brand). Evidence: 2:3898, 2:4546, 2:4547, 2:3900, design.png.
- EL-AC07: Given the observed source fixture, when Balance renders, then its geometry, exact copy, resources and appearance match the component specification (email-login.balance). Evidence: 2:3901, design.png.
- EL-AC08: Given the observed source fixture, when Seasonal harvest renders, then its geometry, exact copy, resources and appearance match the component specification (email-login.hero). Evidence: 2:3902, design.png.
- EL-AC09: Given the observed source fixture, when Introduction renders, then its geometry, exact copy, resources and appearance match the component specification (email-login.intro). Evidence: 2:3903, 2:3904, 2:3905, design.png.
- EL-AC10: Given the observed source fixture, when Login method renders, then its geometry, exact copy, resources and appearance match the component specification (email-login.methods). Evidence: 2:3906, design.png.
- EL-AC11: Given the observed source fixture, when Method tab renders, then its geometry, exact copy, resources and appearance match the component specification (email-login.email-tab). Evidence: 2:3907, 2:3908, design.png.
- EL-AC12: Given the observed source fixture, when Method tab renders, then its geometry, exact copy, resources and appearance match the component specification (email-login.phone-tab). Evidence: 2:3909, 2:3910, design.png.
- EL-AC13: Given the observed source fixture, when Email credentials renders, then its geometry, exact copy, resources and appearance match the component specification (email-login.credentials). Evidence: 2:3911, design.png.
- EL-AC14: Given the observed source fixture, when Form field renders, then its geometry, exact copy, resources and appearance match the component specification (email-login.email). Evidence: 2:3912, 2:3913, 2:3914, 2:4549, 2:4550, 2:3916, design.png.
- EL-AC15: Given the observed source fixture, when Form field renders, then its geometry, exact copy, resources and appearance match the component specification (email-login.password). Evidence: 2:3917, 2:3918, 2:3919, 2:4552, 2:4553, 2:3921, design.png.
- EL-AC16: Given the observed source fixture, when eye-off renders, then its geometry, exact copy, resources and appearance match the component specification (email-login.visibility). Evidence: 2:4555, 2:4556, design.png.
- EL-AC17: Given the observed source fixture, when Forgot password renders, then its geometry, exact copy, resources and appearance match the component specification (email-login.forgot). Evidence: 2:3923, design.png.
- EL-AC18: Given the observed source fixture, when Button renders, then its geometry, exact copy, resources and appearance match the component specification (email-login.login). Evidence: 2:3924, 2:3925, 2:4558, 2:4559, design.png.
- EL-AC19: Given the observed source fixture, when Sign up link renders, then its geometry, exact copy, resources and appearance match the component specification (email-login.account). Evidence: 2:3928, design.png.
- EL-AC20: Given the observed source fixture, when Trust message renders, then its geometry, exact copy, resources and appearance match the component specification (email-login.trust). Evidence: 2:3929, 2:4561, 2:4562, 2:3931, design.png.
- EL-AC21: Given the observed source fixture, when Home indicator renders, then its geometry, exact copy, resources and appearance match the component specification (email-login.home). Evidence: 2:3932, 2:3933, design.png.

## Dependencies and impact

Requirement EL-R01 covers all observed visual components; EL-R02 covers interaction contracts and is unresolved. One parent story is proposed with unit/UI subtasks listed below. Branch mapping and story points are unassigned pending project context. API impact: unknown authentication contract. Data impact: unknown credential/session retention. Security impact: credential privacy and session handling need agreement; trust copy is not proof of security. Environment impact: no approved backend/endpoints or platform execution environment provided. No code or configuration changes made.

Out of scope: inventing destinations, backend behavior, analytics, additional themes/locales, or production password defaults. Implementation notes: isolate view presentation from injected authentication/navigation dependencies; use source assets and typography only once supplied/licensed. This is a recommendation, not an approved architecture.

Definition of done: resolve product questions; approve source-traceable screen/story package; implement agreed behaviors; execute linked tests; compare actual matching-state app screenshot against original reference; reconcile differences; verify any authorized Jira content by read-back. None of these runtime/integration outcomes is claimed here.

## Open questions

- What are the back, Phone, recovery, account-creation and successful-login destinations, guards and return behavior?
- Is the Email tab idempotent, and are credentials retained when changing method or leaving this screen?
- Is emma.wilson@email.com illustrative content, a placeholder or runtime prefill? Password dots do not reveal a password or approved length policy.
- What email normalization, validity, maximum lengths and password boundaries are approved?
- What authentication API, response/error contract, cancellation, offline handling and session storage apply?
- What are loading/disabled/retry behavior and duplicate-submission rules?
- Does the eye-off affordance toggle visibility, and how do accessibility and focus behave?
- Which substring of account prompt is tappable, and what are expanded hit regions?
- Confirm account prompt font runs/colors: export has empty font family/style and no color; screenshot shows muted prefix and green emphasized suffix.
- Confirm hero crop/scaling and provide referenced asset binaries/font licensing; screenshot alone cannot validate asset resolution.
- What keyboard, autofill, focus order, scrolling, supported sizes, Dynamic Type, locales and themes are required?
- Should status/home regions be supplied by the OS? Only static 50px top and 30px bottom regions are observed.

## Unit test specifications

### EL-U01: Observed presentation fixture [observed]
Components: email-login.email-tab, email-login.phone-tab, email-login.email, email-login.password. Categories: initial-state.
Preconditions: Draft specification; run only after implementation and indicated product decisions are approved.
Steps:
1. Build a presentation fixture from source node values.
2. Read selected styling and displayed copy.
Expected results:
- Email has white selected appearance, Phone muted appearance.
- Fixture retains emma.wilson@email.com and exactly ten bullet glyphs; it does not turn them into production defaults.

### EL-U02: Unknown route provenance [unknown]
Components: email-login.back, email-login.email-tab, email-login.phone-tab, email-login.forgot, email-login.account, email-login.login. Categories: navigation.
Preconditions: Draft specification; run only after implementation and indicated product decisions are approved.
Steps:
1. Read each documented flow.
2. Inspect any navigation mapping.
Expected results:
- All six tap-flow destinations remain unknown until a sourced decision exists.
- No route is asserted from welcome examples or screenshot labels.

### EL-U03: Proposed validation boundaries [proposed]
Components: email-login.email, email-login.password, email-login.login. Categories: validation.
Preconditions: Draft specification; run only after implementation and indicated product decisions are approved.
Steps:
1. Pending validation decision: submit empty email and password, then a@, then whitespace-only password.
2. Submit approved valid fixture user@example.test with TestPassword123!.
3. Submit strings at approved max length N and N+1.
Expected results:
- Recommendation pending approval: invalid/empty values produce zero authentication calls and a field error.
- Approved valid fixture makes one call; max N accepted and N+1 rejected rather than silently truncated.
- Exact validation, error copy and N remain unknown.

### EL-U04: Proposed duplicate submission guard [proposed]
Components: email-login.login. Categories: rapid-tap, initial-state.
Preconditions: Draft specification; run only after implementation and indicated product decisions are approved.
Steps:
1. Inject deferred authentication stub.
2. Tap submit ten times within 200ms with valid approved fixture.
3. Resolve once.
Expected results:
- Recommended oracle pending approval: exactly one request while pending, one completion and at most one route event.
- State returns from loading once; repeated completion produces no second route.

### EL-U05: Proposed visibility state [proposed]
Components: email-login.password, email-login.visibility. Categories: initial-state.
Preconditions: Draft specification; run only after implementation and indicated product decisions are approved.
Steps:
1. Set test-only password Abc123!.
2. Toggle twice.
Expected results:
- Recommended pending approval: first toggle exposes Abc123!, second masks it.
- Stored value is unchanged, request count zero, and focus/caret preserved.

### EL-U06: Proposed failures and retry [proposed]
Components: email-login.login, email-login.email, email-login.password. Categories: errors.
Preconditions: Draft specification; run only after implementation and indicated product decisions are approved.
Steps:
1. Stub invalid-credential response, network timeout and offline failure separately.
2. After each failure retry once using a successful stub.
Expected results:
- Recommended pending contract: error visible, loading false, zero success route events after failure.
- Retry makes one new request and one success event; exact error strings/status mapping unknown.

### EL-U07: Proposed cancellation lifecycle [proposed]
Components: email-login.back, email-login.login. Categories: lifecycle, navigation.
Preconditions: Draft specification; run only after implementation and indicated product decisions are approved.
Steps:
1. Begin deferred login.
2. Leave screen using selected back contract.
3. Deliver late response.
Expected results:
- Recommended pending approval: request cancelled or response ignored after screen disposal.
- No late UI mutation or navigation; exact back destination unknown.

### EL-U08: Proposed method repeat taps [proposed]
Components: email-login.email-tab, email-login.phone-tab. Categories: rapid-tap, navigation.
Preconditions: Draft specification; run only after implementation and indicated product decisions are approved.
Steps:
1. Tap selected Email twice.
2. Tap Phone twice rapidly.
Expected results:
- Recommended pending approval: Email produces zero duplicate transitions; Phone produces at most one transition.
- Credential retention and Phone destination require decisions.


## UI test specifications

### EL-UI-screen: Render Login with email [observed]
Components: email-login.screen. Categories: presence, visual.
Preconditions: Design-rendering specification only; implementation screenshot not supplied.
Steps:
1. Render source fixture at 390×900, English, supplied light appearance, keyboard hidden.
2. Compare region to screenshot and exported geometry.
Expected results:
- Region matches derived local box {'x': 0, 'y': 0, 'w': 390, 'h': 900}; exact source measurements are retained.
- Copy equals []; styles/resources match component specification.
- No clipping or unintended overlap; system status time is fixture data rather than a runtime clock requirement.

### EL-UI-status: Render Status bar [observed]
Components: email-login.status. Categories: presence, visual.
Preconditions: Design-rendering specification only; implementation screenshot not supplied.
Steps:
1. Render source fixture at 390×900, English, supplied light appearance, keyboard hidden.
2. Compare region to screenshot and exported geometry.
Expected results:
- Region matches derived local box {'x': 0, 'y': 0, 'w': 390, 'h': 50}; exact source measurements are retained.
- Copy equals ["9:41"]; styles/resources match component specification.
- No clipping or unintended overlap; system status time is fixture data rather than a runtime clock requirement.

### EL-UI-content: Render Login content [observed]
Components: email-login.content. Categories: presence, visual.
Preconditions: Design-rendering specification only; implementation screenshot not supplied.
Steps:
1. Render source fixture at 390×900, English, supplied light appearance, keyboard hidden.
2. Compare region to screenshot and exported geometry.
Expected results:
- Region matches derived local box {'x': 0, 'y': 50, 'w': 390, 'h': 820}; exact source measurements are retained.
- Copy equals []; styles/resources match component specification.
- No clipping or unintended overlap; system status time is fixture data rather than a runtime clock requirement.

### EL-UI-navigation: Render Navigation [observed]
Components: email-login.navigation. Categories: presence, visual.
Preconditions: Design-rendering specification only; implementation screenshot not supplied.
Steps:
1. Render source fixture at 390×900, English, supplied light appearance, keyboard hidden.
2. Compare region to screenshot and exported geometry.
Expected results:
- Region matches derived local box {'x': 24, 'y': 62, 'w': 342, 'h': 27}; exact source measurements are retained.
- Copy equals []; styles/resources match component specification.
- No clipping or unintended overlap; system status time is fixture data rather than a runtime clock requirement.

### EL-UI-back: Render arrow-left [observed]
Components: email-login.back. Categories: presence, visual.
Preconditions: Design-rendering specification only; implementation screenshot not supplied.
Steps:
1. Render source fixture at 390×900, English, supplied light appearance, keyboard hidden.
2. Compare region to screenshot and exported geometry.
Expected results:
- Region matches derived local box {'x': 24, 'y': 64.5, 'w': 22, 'h': 22}; exact source measurements are retained.
- Copy equals []; styles/resources match component specification.
- No clipping or unintended overlap; system status time is fixture data rather than a runtime clock requirement.

### EL-UI-brand: Render Brand [observed]
Components: email-login.brand. Categories: presence, visual.
Preconditions: Design-rendering specification only; implementation screenshot not supplied.
Steps:
1. Render source fixture at 390×900, English, supplied light appearance, keyboard hidden.
2. Compare region to screenshot and exported geometry.
Expected results:
- Region matches derived local box {'x': 125, 'y': 62, 'w': 140, 'h': 27}; exact source measurements are retained.
- Copy equals ["field & folk"]; styles/resources match component specification.
- No clipping or unintended overlap; system status time is fixture data rather than a runtime clock requirement.

### EL-UI-balance: Render Balance [observed]
Components: email-login.balance. Categories: presence, visual.
Preconditions: Design-rendering specification only; implementation screenshot not supplied.
Steps:
1. Render source fixture at 390×900, English, supplied light appearance, keyboard hidden.
2. Compare region to screenshot and exported geometry.
Expected results:
- Region matches derived local box {'x': 344, 'y': 64.5, 'w': 22, 'h': 22}; exact source measurements are retained.
- Copy equals []; styles/resources match component specification.
- No clipping or unintended overlap; system status time is fixture data rather than a runtime clock requirement.

### EL-UI-hero: Render Seasonal harvest [observed]
Components: email-login.hero. Categories: presence, visual.
Preconditions: Design-rendering specification only; implementation screenshot not supplied.
Steps:
1. Render source fixture at 390×900, English, supplied light appearance, keyboard hidden.
2. Compare region to screenshot and exported geometry.
Expected results:
- Region matches derived local box {'x': 24, 'y': 113, 'w': 342, 'h': 142}; exact source measurements are retained.
- Copy equals []; styles/resources match component specification.
- No clipping or unintended overlap; system status time is fixture data rather than a runtime clock requirement.

### EL-UI-intro: Render Introduction [observed]
Components: email-login.intro. Categories: presence, visual.
Preconditions: Design-rendering specification only; implementation screenshot not supplied.
Steps:
1. Render source fixture at 390×900, English, supplied light appearance, keyboard hidden.
2. Compare region to screenshot and exported geometry.
Expected results:
- Region matches derived local box {'x': 24, 'y': 279, 'w': 342, 'h': 70}; exact source measurements are retained.
- Copy equals ["Welcome back.", "Good things are growing. Let’s get you in."]; styles/resources match component specification.
- No clipping or unintended overlap; system status time is fixture data rather than a runtime clock requirement.

### EL-UI-methods: Render Login method [observed]
Components: email-login.methods. Categories: presence, visual.
Preconditions: Design-rendering specification only; implementation screenshot not supplied.
Steps:
1. Render source fixture at 390×900, English, supplied light appearance, keyboard hidden.
2. Compare region to screenshot and exported geometry.
Expected results:
- Region matches derived local box {'x': 24, 'y': 373, 'w': 342, 'h': 46}; exact source measurements are retained.
- Copy equals []; styles/resources match component specification.
- No clipping or unintended overlap; system status time is fixture data rather than a runtime clock requirement.

### EL-UI-email-tab: Render Method tab [observed]
Components: email-login.email-tab. Categories: presence, visual.
Preconditions: Design-rendering specification only; implementation screenshot not supplied.
Steps:
1. Render source fixture at 390×900, English, supplied light appearance, keyboard hidden.
2. Compare region to screenshot and exported geometry.
Expected results:
- Region matches derived local box {'x': 28, 'y': 377, 'w': 165, 'h': 38}; exact source measurements are retained.
- Copy equals ["Email"]; styles/resources match component specification.
- No clipping or unintended overlap; system status time is fixture data rather than a runtime clock requirement.

### EL-UI-phone-tab: Render Method tab [observed]
Components: email-login.phone-tab. Categories: presence, visual.
Preconditions: Design-rendering specification only; implementation screenshot not supplied.
Steps:
1. Render source fixture at 390×900, English, supplied light appearance, keyboard hidden.
2. Compare region to screenshot and exported geometry.
Expected results:
- Region matches derived local box {'x': 197, 'y': 377, 'w': 165, 'h': 38}; exact source measurements are retained.
- Copy equals ["Phone"]; styles/resources match component specification.
- No clipping or unintended overlap; system status time is fixture data rather than a runtime clock requirement.

### EL-UI-credentials: Render Email credentials [observed]
Components: email-login.credentials. Categories: presence, visual.
Preconditions: Design-rendering specification only; implementation screenshot not supplied.
Steps:
1. Render source fixture at 390×900, English, supplied light appearance, keyboard hidden.
2. Compare region to screenshot and exported geometry.
Expected results:
- Region matches derived local box {'x': 24, 'y': 443, 'w': 342, 'h': 201}; exact source measurements are retained.
- Copy equals []; styles/resources match component specification.
- No clipping or unintended overlap; system status time is fixture data rather than a runtime clock requirement.

### EL-UI-email: Render Form field [observed]
Components: email-login.email. Categories: presence, visual.
Preconditions: Design-rendering specification only; implementation screenshot not supplied.
Steps:
1. Render source fixture at 390×900, English, supplied light appearance, keyboard hidden.
2. Compare region to screenshot and exported geometry.
Expected results:
- Region matches derived local box {'x': 24, 'y': 443, 'w': 342, 'h': 75}; exact source measurements are retained.
- Copy equals ["Email address", "emma.wilson@email.com"]; styles/resources match component specification.
- No clipping or unintended overlap; system status time is fixture data rather than a runtime clock requirement.

### EL-UI-password: Render Form field [observed]
Components: email-login.password. Categories: presence, visual.
Preconditions: Design-rendering specification only; implementation screenshot not supplied.
Steps:
1. Render source fixture at 390×900, English, supplied light appearance, keyboard hidden.
2. Compare region to screenshot and exported geometry.
Expected results:
- Region matches derived local box {'x': 24, 'y': 536, 'w': 342, 'h': 75}; exact source measurements are retained.
- Copy equals ["Password", "••••••••••"]; styles/resources match component specification.
- No clipping or unintended overlap; system status time is fixture data rather than a runtime clock requirement.

### EL-UI-visibility: Render eye-off [observed]
Components: email-login.visibility. Categories: presence, visual.
Preconditions: Design-rendering specification only; implementation screenshot not supplied.
Steps:
1. Render source fixture at 390×900, English, supplied light appearance, keyboard hidden.
2. Compare region to screenshot and exported geometry.
Expected results:
- Region matches derived local box {'x': 332, 'y': 576, 'w': 18, 'h': 18}; exact source measurements are retained.
- Copy equals []; styles/resources match component specification.
- No clipping or unintended overlap; system status time is fixture data rather than a runtime clock requirement.

### EL-UI-forgot: Render Forgot password [observed]
Components: email-login.forgot. Categories: presence, visual.
Preconditions: Design-rendering specification only; implementation screenshot not supplied.
Steps:
1. Render source fixture at 390×900, English, supplied light appearance, keyboard hidden.
2. Compare region to screenshot and exported geometry.
Expected results:
- Region matches derived local box {'x': 24, 'y': 629, 'w': 342, 'h': 15}; exact source measurements are retained.
- Copy equals ["Forgot password?"]; styles/resources match component specification.
- No clipping or unintended overlap; system status time is fixture data rather than a runtime clock requirement.

### EL-UI-login: Render Button [observed]
Components: email-login.login. Categories: presence, visual.
Preconditions: Design-rendering specification only; implementation screenshot not supplied.
Steps:
1. Render source fixture at 390×900, English, supplied light appearance, keyboard hidden.
2. Compare region to screenshot and exported geometry.
Expected results:
- Region matches derived local box {'x': 24, 'y': 668, 'w': 342, 'h': 52}; exact source measurements are retained.
- Copy equals ["Log in"]; styles/resources match component specification.
- No clipping or unintended overlap; system status time is fixture data rather than a runtime clock requirement.

### EL-UI-account: Render Sign up link [observed]
Components: email-login.account. Categories: presence, visual.
Preconditions: Design-rendering specification only; implementation screenshot not supplied.
Steps:
1. Render source fixture at 390×900, English, supplied light appearance, keyboard hidden.
2. Compare region to screenshot and exported geometry.
Expected results:
- Region matches derived local box {'x': 82.5, 'y': 744, 'w': 225, 'h': 16}; exact source measurements are retained.
- Copy equals ["New to the farm? Create an account"]; styles/resources match component specification.
- No clipping or unintended overlap; system status time is fixture data rather than a runtime clock requirement.

### EL-UI-trust: Render Trust message [observed]
Components: email-login.trust. Categories: presence, visual.
Preconditions: Design-rendering specification only; implementation screenshot not supplied.
Steps:
1. Render source fixture at 390×900, English, supplied light appearance, keyboard hidden.
2. Compare region to screenshot and exported geometry.
Expected results:
- Region matches derived local box {'x': 92, 'y': 778, 'w': 206, 'h': 15}; exact source measurements are retained.
- Copy equals ["Your information stays safe with us."]; styles/resources match component specification.
- No clipping or unintended overlap; system status time is fixture data rather than a runtime clock requirement.

### EL-UI-home: Render Home indicator [observed]
Components: email-login.home. Categories: presence, visual.
Preconditions: Design-rendering specification only; implementation screenshot not supplied.
Steps:
1. Render source fixture at 390×900, English, supplied light appearance, keyboard hidden.
2. Compare region to screenshot and exported geometry.
Expected results:
- Region matches derived local box {'x': 0, 'y': 870, 'w': 390, 'h': 30}; exact source measurements are retained.
- Copy equals []; styles/resources match component specification.
- No clipping or unintended overlap; system status time is fixture data rather than a runtime clock requirement.

### EL-UI-interaction: Unknown affordance outcomes [unknown]
Components: email-login.back, email-login.email-tab, email-login.phone-tab, email-login.email, email-login.password, email-login.visibility, email-login.forgot, email-login.login, email-login.account. Categories: navigation.
Preconditions: Draft specification; run only after implementation and indicated product decisions are approved.
Steps:
1. Identify and activate each of nine interactive affordances independently in a future instrumented build.
2. Record focus/state/navigation effects and decision references.
Expected results:
- Static controls match source; every effect is compared to its eventual sourced contract.
- Current evidence establishes no destination, API result or keyboard behavior; unresolved runtime expectations are not passed.

### EL-UI-negative: Proposed negative hit regions [proposed]
Components: email-login.hero, email-login.brand, email-login.trust, email-login.balance, email-login.account, email-login.login. Categories: navigation.
Preconditions: Draft specification; run only after implementation and indicated product decisions are approved.
Steps:
1. Tap hero center, brand, trust text, balancing spacer and 2px outside primary button.
2. Tap muted New to the farm? prefix separately from Create an account.
Expected results:
- Recommended pending hit-region approval: decorative regions and button exterior produce zero actions.
- Prefix hit behavior remains unknown until approved; suffix produces one approved action, never two.

### EL-UI-a11y: Proposed accessibility [proposed]
Components: email-login.back, email-login.email-tab, email-login.phone-tab, email-login.email, email-login.password, email-login.visibility, email-login.forgot, email-login.login, email-login.account, email-login.hero, email-login.trust. Categories: accessibility.
Preconditions: Draft specification; run only after implementation and indicated product decisions are approved.
Steps:
1. Enable VoiceOver and traverse controls in visual order.
2. Focus and activate each control once.
3. Inspect compact back/eye/tab/link hit frames.
Expected results:
- Recommended pending approval: meaningful labels, selected Email state, secure Password state and visibility action/state are announced.
- Decorative icons are not separate stops; secure value is never spoken.
- Each activation causes one approved action; proposed minimum 44×44pt targets do not overlap.

### EL-UI-responsive: Proposed keyboard and text-size layout [proposed]
Components: email-login.content, email-login.email, email-login.password, email-login.login, email-login.account, email-login.home. Categories: responsive, accessibility.
Preconditions: Draft specification; run only after implementation and indicated product decisions are approved.
Steps:
1. At 320×568 and 430×932 viewports enable largest supported text size.
2. Focus each field to show keyboard and scroll to login/account actions.
Expected results:
- Recommended pending device policy: fields and actions remain reachable, copy does not clip and focus is visible.
- No content intersects OS gesture area; source alone approves only 390×900 layout.

### EL-UI-submit: Proposed loading/error/retry UI [proposed]
Components: email-login.email, email-login.password, email-login.login. Categories: errors, rapid-tap, navigation.
Preconditions: Draft specification; run only after implementation and indicated product decisions are approved.
Steps:
1. With approved valid fixtures submit against deferred stub and tap login ten times.
2. Return error then retry against success stub.
Expected results:
- Recommended pending contract: loading indicated and one request during initial pending state.
- Failure retains editable values and visible error, no success navigation; retry adds one request and one chosen route.
- Error/loading visuals and success destination remain unresolved.

## Access and execution limits

- Offline supplied node tree and screenshot inspected via view_image; no live Figma/prototype connection read.
- Assets are references only; binaries not supplied in task directory.
- No app capture, simulator/Xcode execution, visual comparison metrics or Jira access/write performed. All cases are unexecuted specifications.
- No workflow run/context provided; blind task scope prevents inspecting unrelated workflow state or prior evaluation results.
- Draft only; no documentation approval, API or route decisions supplied.
