# Draft Jira story — Welcome screen

As a visitor, I want to see Field & Folk’s welcome content and entry affordances so I can choose how to continue once routing is defined.

Status: reviewable offline draft; no product approval, remote issue creation, application implementation or executed app tests.

Source: node `2:3859` (Splash), Welcome child `2:3868`; supplied 390×900 screenshot inspected directly. Screenshot shows grower/produce photography, cream branding and content, lower green scrim and two entry affordances. Root node absolute origin is (−195,−450); all local coordinates below are explicitly derived by subtracting that origin.

## Scope and responsibilities

One parent story covers faithful screen composition, resources and static content. Background owns photo/scrim; branding owns wordmark/sprout/promise; lower content owns badge/headline/description/CTA/login/footer; parent owns system-safe-area integration. Unit/UI cases below are candidate test subtasks. Provider issue types, issue keys and branch mapping remain unresolved; no fixed ticket count is assumed.

Out of scope: authentication implementation, launch policy, unapproved navigation destinations, backend/data writes, analytics, extra locale/theme variants and animation.

## Detailed component specification

### welcome.canvas — Screen canvas

Nodes: `2:3859`

```json
{
  "role": "screen",
  "layout": {
    "source": "observed node tree",
    "sourceBox": {
      "x": -195,
      "y": -450,
      "w": 390,
      "h": 900
    },
    "sourceLayout": {
      "mode": "VERTICAL",
      "itemSpacing": 0,
      "padding": {
        "t": 0,
        "r": 0,
        "b": 0,
        "l": 0
      },
      "primaryAxisAlign": "MIN",
      "counterAxisAlign": "MIN",
      "sizingH": "FIXED",
      "sizingV": "FIXED"
    },
    "derivedLocalBox": {
      "x": 0,
      "y": 0,
      "w": 390,
      "h": 900
    },
    "derivation": "Local coordinates derived by subtracting root origin (-195,-450); values are reference geometry, not approved adaptive constraints.",
    "nodeGeometry": [
      {
        "nodeId": "2:3859",
        "name": "Splash",
        "type": "FRAME",
        "sourceBox": {
          "x": -195,
          "y": -450,
          "w": 390,
          "h": 900
        },
        "derivedLocalBox": {
          "x": 0,
          "y": 0,
          "w": 390,
          "h": 900
        },
        "sourceLayout": {
          "mode": "VERTICAL",
          "itemSpacing": 0,
          "padding": {
            "t": 0,
            "r": 0,
            "b": 0,
            "l": 0
          },
          "primaryAxisAlign": "MIN",
          "counterAxisAlign": "MIN",
          "sizingH": "FIXED",
          "sizingV": "FIXED"
        },
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      }
    ]
  },
  "appearance": {
    "nodeStyles": [
      {
        "nodeId": "2:3859",
        "fills": [
          {
            "hex": "#203b2a",
            "opacity": 1
          }
        ]
      }
    ],
    "screenshotObservation": "Matches visible region in supplied screenshot; exact style fields only where exported."
  },
  "copy": [],
  "resourceRefs": [],
  "accessibility": {
    "observed": "No accessibility labels, traits, identifiers or focus order exported.",
    "proposed": "Use logical reading order; decorative imagery/icons should not add duplicate focus. System chrome should be native.",
    "approvalStatus": "unapproved recommendation"
  },
  "interactive": false
}
```

### welcome.hero — Farm harvest photograph

Nodes: `2:3860`

```json
{
  "role": "image",
  "layout": {
    "source": "observed node tree",
    "sourceBox": {
      "x": -195,
      "y": -450,
      "w": 390,
      "h": 900
    },
    "sourceLayout": {
      "mode": "NONE",
      "sizingH": "FIXED",
      "sizingV": "FIXED"
    },
    "derivedLocalBox": {
      "x": 0,
      "y": 0,
      "w": 390,
      "h": 900
    },
    "derivation": "Local coordinates derived by subtracting root origin (-195,-450); values are reference geometry, not approved adaptive constraints.",
    "nodeGeometry": [
      {
        "nodeId": "2:3860",
        "name": "Farm harvest",
        "type": "RECTANGLE",
        "sourceBox": {
          "x": -195,
          "y": -450,
          "w": 390,
          "h": 900
        },
        "derivedLocalBox": {
          "x": 0,
          "y": 0,
          "w": 390,
          "h": 900
        },
        "sourceLayout": {
          "mode": "NONE",
          "sizingH": "FIXED",
          "sizingV": "FIXED"
        },
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      }
    ]
  },
  "appearance": {
    "nodeStyles": [],
    "screenshotObservation": "Full bleed grower in apron holding produce; face near upper center, vegetables across lower middle. Crop and content-fill algorithm not exported."
  },
  "copy": [],
  "resourceRefs": [
    "assets/farm-harvest@2x.png",
    "assets/farm-harvest@3x.png"
  ],
  "accessibility": {
    "observed": "No accessibility labels, traits, identifiers or focus order exported.",
    "proposed": "Use logical reading order; decorative imagery/icons should not add duplicate focus. System chrome should be native.",
    "approvalStatus": "unapproved recommendation"
  },
  "interactive": false
}
```

### welcome.scrim — Photo scrim

Nodes: `2:3861`

```json
{
  "role": "overlay",
  "layout": {
    "source": "observed node tree",
    "sourceBox": {
      "x": -195,
      "y": -450,
      "w": 390,
      "h": 900
    },
    "sourceLayout": {
      "mode": "NONE",
      "sizingH": "FIXED",
      "sizingV": "FIXED"
    },
    "derivedLocalBox": {
      "x": 0,
      "y": 0,
      "w": 390,
      "h": 900
    },
    "derivation": "Local coordinates derived by subtracting root origin (-195,-450); values are reference geometry, not approved adaptive constraints.",
    "nodeGeometry": [
      {
        "nodeId": "2:3861",
        "name": "Photo scrim",
        "type": "RECTANGLE",
        "sourceBox": {
          "x": -195,
          "y": -450,
          "w": 390,
          "h": 900
        },
        "derivedLocalBox": {
          "x": 0,
          "y": 0,
          "w": 390,
          "h": 900
        },
        "sourceLayout": {
          "mode": "NONE",
          "sizingH": "FIXED",
          "sizingV": "FIXED"
        },
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      }
    ]
  },
  "appearance": {
    "nodeStyles": [],
    "screenshotObservation": "Photo visible at top; dark green treatment strengthens toward bottom. Gradient stops/opacity/blend mode not exported."
  },
  "copy": [],
  "resourceRefs": [],
  "accessibility": {
    "observed": "No accessibility labels, traits, identifiers or focus order exported.",
    "proposed": "Use logical reading order; decorative imagery/icons should not add duplicate focus. System chrome should be native.",
    "approvalStatus": "unapproved recommendation"
  },
  "interactive": false
}
```

### welcome.status — Status bar

Nodes: `2:3862`, `2:3863`, `2:3864`, `2:4516`, `2:4517`, `2:4519`, `2:4520`, `2:4522`, `2:4523`

```json
{
  "role": "system-chrome",
  "layout": {
    "source": "observed node tree",
    "sourceBox": {
      "x": -195,
      "y": -450,
      "w": 390,
      "h": 50
    },
    "sourceLayout": {
      "mode": "HORIZONTAL",
      "itemSpacing": 0,
      "padding": {
        "t": 0,
        "r": 24,
        "b": 0,
        "l": 24
      },
      "primaryAxisAlign": "SPACE_BETWEEN",
      "counterAxisAlign": "CENTER",
      "sizingH": "FILL",
      "sizingV": "FIXED"
    },
    "derivedLocalBox": {
      "x": 0,
      "y": 0,
      "w": 390,
      "h": 50
    },
    "derivation": "Local coordinates derived by subtracting root origin (-195,-450); values are reference geometry, not approved adaptive constraints.",
    "nodeGeometry": [
      {
        "nodeId": "2:3862",
        "name": "Status bar",
        "type": "FRAME",
        "sourceBox": {
          "x": -195,
          "y": -450,
          "w": 390,
          "h": 50
        },
        "derivedLocalBox": {
          "x": 0,
          "y": 0,
          "w": 390,
          "h": 50
        },
        "sourceLayout": {
          "mode": "HORIZONTAL",
          "itemSpacing": 0,
          "padding": {
            "t": 0,
            "r": 24,
            "b": 0,
            "l": 24
          },
          "primaryAxisAlign": "SPACE_BETWEEN",
          "counterAxisAlign": "CENTER",
          "sizingH": "FILL",
          "sizingV": "FIXED"
        },
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      },
      {
        "nodeId": "2:3863",
        "name": "Time",
        "type": "TEXT",
        "sourceBox": {
          "x": -171,
          "y": -433.5,
          "w": 30,
          "h": 17
        },
        "derivedLocalBox": {
          "x": 24,
          "y": 16.5,
          "w": 30,
          "h": 17
        },
        "sourceLayout": null,
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      },
      {
        "nodeId": "2:3864",
        "name": "Device status",
        "type": "FRAME",
        "sourceBox": {
          "x": 102,
          "y": -433.5,
          "w": 69,
          "h": 17
        },
        "derivedLocalBox": {
          "x": 297,
          "y": 16.5,
          "w": 69,
          "h": 17
        },
        "sourceLayout": {
          "mode": "HORIZONTAL",
          "itemSpacing": 5,
          "padding": {
            "t": 0,
            "r": 0,
            "b": 0,
            "l": 0
          },
          "primaryAxisAlign": "MIN",
          "counterAxisAlign": "CENTER",
          "sizingH": "HUG",
          "sizingV": "HUG"
        },
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      },
      {
        "nodeId": "2:4516",
        "name": "ios-signal",
        "type": "FRAME",
        "sourceBox": {
          "x": 102,
          "y": -433.5,
          "w": 17,
          "h": 17
        },
        "derivedLocalBox": {
          "x": 297,
          "y": 16.5,
          "w": 17,
          "h": 17
        },
        "sourceLayout": {
          "mode": "NONE",
          "sizingH": "FIXED",
          "sizingV": "FIXED"
        },
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      },
      {
        "nodeId": "2:4517",
        "name": "Vector",
        "type": "VECTOR",
        "sourceBox": {
          "x": 102,
          "y": -429.77191162109375,
          "w": 16.31999969482422,
          "h": 10.393799781799316
        },
        "derivedLocalBox": {
          "x": 297,
          "y": 20.22808837890625,
          "w": 16.31999969482422,
          "h": 10.393799781799316
        },
        "sourceLayout": null,
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      },
      {
        "nodeId": "2:4519",
        "name": "ios-wifi-signal",
        "type": "FRAME",
        "sourceBox": {
          "x": 124,
          "y": -433.5,
          "w": 17,
          "h": 17
        },
        "derivedLocalBox": {
          "x": 319,
          "y": 16.5,
          "w": 17,
          "h": 17
        },
        "sourceLayout": {
          "mode": "NONE",
          "sizingH": "FIXED",
          "sizingV": "FIXED"
        },
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      },
      {
        "nodeId": "2:4520",
        "name": "Vector",
        "type": "VECTOR",
        "sourceBox": {
          "x": 124.8499984741211,
          "y": -430.6643981933594,
          "w": 14.570448875427246,
          "h": 10.479022979736328
        },
        "derivedLocalBox": {
          "x": 319.8499984741211,
          "y": 19.335601806640625,
          "w": 14.570448875427246,
          "h": 10.479022979736328
        },
        "sourceLayout": null,
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      },
      {
        "nodeId": "2:4522",
        "name": "ios-battery-full",
        "type": "FRAME",
        "sourceBox": {
          "x": 146,
          "y": -433.5,
          "w": 25,
          "h": 17
        },
        "derivedLocalBox": {
          "x": 341,
          "y": 16.5,
          "w": 25,
          "h": 17
        },
        "sourceLayout": {
          "mode": "NONE",
          "sizingH": "FIXED",
          "sizingV": "FIXED"
        },
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      },
      {
        "nodeId": "2:4523",
        "name": "Vector",
        "type": "VECTOR",
        "sourceBox": {
          "x": 146,
          "y": -430.1000061035156,
          "w": 24.400089263916016,
          "h": 11.050000190734863
        },
        "derivedLocalBox": {
          "x": 341,
          "y": 19.899993896484375,
          "w": 24.400089263916016,
          "h": 11.050000190734863
        },
        "sourceLayout": null,
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      }
    ]
  },
  "appearance": {
    "nodeStyles": [
      {
        "nodeId": "2:3863",
        "font": {
          "family": "Inter",
          "style": "Semi Bold",
          "size": 14,
          "weight": 600,
          "lineHeight": "auto",
          "letterSpacing": 0,
          "textCase": "ORIGINAL",
          "textDecoration": "NONE",
          "align": "LEFT"
        },
        "color": {
          "hex": "#faf8f1",
          "opacity": 1
        }
      }
    ],
    "screenshotObservation": "White time, cellular, Wi-Fi and battery glyphs."
  },
  "copy": [
    {
      "nodeId": "2:3863",
      "text": "9:41"
    }
  ],
  "resourceRefs": [
    "assets/vector-238.svg",
    "assets/vector-240.svg",
    "assets/vector-242.svg"
  ],
  "accessibility": {
    "observed": "No accessibility labels, traits, identifiers or focus order exported.",
    "proposed": "Use logical reading order; decorative imagery/icons should not add duplicate focus. System chrome should be native.",
    "approvalStatus": "unapproved recommendation"
  },
  "interactive": false
}
```

### welcome.welcome-layout — Welcome layout

Nodes: `2:3868`

```json
{
  "role": "layout-container",
  "layout": {
    "source": "observed node tree",
    "sourceBox": {
      "x": -195,
      "y": -400,
      "w": 390,
      "h": 820
    },
    "sourceLayout": {
      "mode": "VERTICAL",
      "itemSpacing": 0,
      "padding": {
        "t": 26,
        "r": 28,
        "b": 14,
        "l": 28
      },
      "primaryAxisAlign": "SPACE_BETWEEN",
      "counterAxisAlign": "MIN",
      "sizingH": "FILL",
      "sizingV": "FILL"
    },
    "derivedLocalBox": {
      "x": 0,
      "y": 50,
      "w": 390,
      "h": 820
    },
    "derivation": "Local coordinates derived by subtracting root origin (-195,-450); values are reference geometry, not approved adaptive constraints.",
    "nodeGeometry": [
      {
        "nodeId": "2:3868",
        "name": "Welcome",
        "type": "FRAME",
        "sourceBox": {
          "x": -195,
          "y": -400,
          "w": 390,
          "h": 820
        },
        "derivedLocalBox": {
          "x": 0,
          "y": 50,
          "w": 390,
          "h": 820
        },
        "sourceLayout": {
          "mode": "VERTICAL",
          "itemSpacing": 0,
          "padding": {
            "t": 26,
            "r": 28,
            "b": 14,
            "l": 28
          },
          "primaryAxisAlign": "SPACE_BETWEEN",
          "counterAxisAlign": "MIN",
          "sizingH": "FILL",
          "sizingV": "FILL"
        },
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      }
    ]
  },
  "appearance": {
    "nodeStyles": [],
    "screenshotObservation": "Matches visible region in supplied screenshot; exact style fields only where exported."
  },
  "copy": [],
  "resourceRefs": [],
  "accessibility": {
    "observed": "No accessibility labels, traits, identifiers or focus order exported.",
    "proposed": "Use logical reading order; decorative imagery/icons should not add duplicate focus. System chrome should be native.",
    "approvalStatus": "unapproved recommendation"
  },
  "interactive": false
}
```

### welcome.brand — Brand lockup

Nodes: `2:3869`, `2:3870`, `2:4525`, `2:4526`, `2:3872`, `2:3873`

```json
{
  "role": "branding",
  "layout": {
    "source": "observed node tree",
    "sourceBox": {
      "x": -167,
      "y": -374,
      "w": 334,
      "h": 57
    },
    "sourceLayout": {
      "mode": "VERTICAL",
      "itemSpacing": 10,
      "padding": {
        "t": 0,
        "r": 0,
        "b": 0,
        "l": 0
      },
      "primaryAxisAlign": "MIN",
      "counterAxisAlign": "CENTER",
      "sizingH": "FILL",
      "sizingV": "HUG"
    },
    "derivedLocalBox": {
      "x": 28,
      "y": 76,
      "w": 334,
      "h": 57
    },
    "derivation": "Local coordinates derived by subtracting root origin (-195,-450); values are reference geometry, not approved adaptive constraints.",
    "nodeGeometry": [
      {
        "nodeId": "2:3869",
        "name": "Brand lockup",
        "type": "FRAME",
        "sourceBox": {
          "x": -167,
          "y": -374,
          "w": 334,
          "h": 57
        },
        "derivedLocalBox": {
          "x": 28,
          "y": 76,
          "w": 334,
          "h": 57
        },
        "sourceLayout": {
          "mode": "VERTICAL",
          "itemSpacing": 10,
          "padding": {
            "t": 0,
            "r": 0,
            "b": 0,
            "l": 0
          },
          "primaryAxisAlign": "MIN",
          "counterAxisAlign": "CENTER",
          "sizingH": "FILL",
          "sizingV": "HUG"
        },
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      },
      {
        "nodeId": "2:3870",
        "name": "Brand",
        "type": "FRAME",
        "sourceBox": {
          "x": -90,
          "y": -374,
          "w": 180,
          "h": 35
        },
        "derivedLocalBox": {
          "x": 105,
          "y": 76,
          "w": 180,
          "h": 35
        },
        "sourceLayout": {
          "mode": "HORIZONTAL",
          "itemSpacing": 8,
          "padding": {
            "t": 0,
            "r": 0,
            "b": 0,
            "l": 0
          },
          "primaryAxisAlign": "MIN",
          "counterAxisAlign": "CENTER",
          "sizingH": "HUG",
          "sizingV": "HUG"
        },
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      },
      {
        "nodeId": "2:4525",
        "name": "sprout",
        "type": "FRAME",
        "sourceBox": {
          "x": -90,
          "y": -373.5,
          "w": 34,
          "h": 34
        },
        "derivedLocalBox": {
          "x": 105,
          "y": 76.5,
          "w": 34,
          "h": 34
        },
        "sourceLayout": {
          "mode": "NONE",
          "sizingH": "FIXED",
          "sizingV": "FIXED"
        },
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      },
      {
        "nodeId": "2:4526",
        "name": "Vector",
        "type": "VECTOR",
        "sourceBox": {
          "x": -84.33219909667969,
          "y": -369.25,
          "w": 22.664400100708008,
          "h": 25.5
        },
        "derivedLocalBox": {
          "x": 110.66780090332031,
          "y": 80.75,
          "w": 22.664400100708008,
          "h": 25.5
        },
        "sourceLayout": null,
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      },
      {
        "nodeId": "2:3872",
        "name": "Wordmark",
        "type": "TEXT",
        "sourceBox": {
          "x": -48,
          "y": -374,
          "w": 138,
          "h": 35
        },
        "derivedLocalBox": {
          "x": 147,
          "y": 76,
          "w": 138,
          "h": 35
        },
        "sourceLayout": null,
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      },
      {
        "nodeId": "2:3873",
        "name": "Brand promise",
        "type": "TEXT",
        "sourceBox": {
          "x": -83,
          "y": -329,
          "w": 166,
          "h": 12
        },
        "derivedLocalBox": {
          "x": 112,
          "y": 121,
          "w": 166,
          "h": 12
        },
        "sourceLayout": null,
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      }
    ]
  },
  "appearance": {
    "nodeStyles": [
      {
        "nodeId": "2:3872",
        "font": {
          "family": "Lora",
          "style": "SemiBold",
          "size": 27,
          "weight": 600,
          "lineHeight": "auto",
          "letterSpacing": -0.699999988079071,
          "textCase": "ORIGINAL",
          "textDecoration": "NONE",
          "align": "LEFT"
        },
        "color": {
          "hex": "#faf8f1",
          "opacity": 1
        }
      },
      {
        "nodeId": "2:3873",
        "font": {
          "family": "Inter",
          "style": "Medium",
          "size": 10,
          "weight": 500,
          "lineHeight": "auto",
          "letterSpacing": 2.5,
          "textCase": "ORIGINAL",
          "textDecoration": "NONE",
          "align": "LEFT"
        },
        "color": {
          "hex": "#faf8f1",
          "opacity": 1
        }
      }
    ],
    "screenshotObservation": "Matches visible region in supplied screenshot; exact style fields only where exported."
  },
  "copy": [
    {
      "nodeId": "2:3872",
      "text": "field & folk"
    },
    {
      "nodeId": "2:3873",
      "text": "GOOD FOOD. ROOTED IN NATURE."
    }
  ],
  "resourceRefs": [
    "assets/vector-244.svg"
  ],
  "accessibility": {
    "observed": "No accessibility labels, traits, identifiers or focus order exported.",
    "proposed": "Use logical reading order; decorative imagery/icons should not add duplicate focus. System chrome should be native.",
    "approvalStatus": "unapproved recommendation"
  },
  "interactive": false
}
```

### welcome.message-layout — Welcome message layout

Nodes: `2:3874`

```json
{
  "role": "layout-container",
  "layout": {
    "source": "observed node tree",
    "sourceBox": {
      "x": -167,
      "y": 61,
      "w": 334,
      "h": 345
    },
    "sourceLayout": {
      "mode": "VERTICAL",
      "itemSpacing": 22,
      "padding": {
        "t": 0,
        "r": 0,
        "b": 0,
        "l": 0
      },
      "primaryAxisAlign": "MIN",
      "counterAxisAlign": "MIN",
      "sizingH": "FILL",
      "sizingV": "HUG"
    },
    "derivedLocalBox": {
      "x": 28,
      "y": 511,
      "w": 334,
      "h": 345
    },
    "derivation": "Local coordinates derived by subtracting root origin (-195,-450); values are reference geometry, not approved adaptive constraints.",
    "nodeGeometry": [
      {
        "nodeId": "2:3874",
        "name": "Welcome message",
        "type": "FRAME",
        "sourceBox": {
          "x": -167,
          "y": 61,
          "w": 334,
          "h": 345
        },
        "derivedLocalBox": {
          "x": 28,
          "y": 511,
          "w": 334,
          "h": 345
        },
        "sourceLayout": {
          "mode": "VERTICAL",
          "itemSpacing": 22,
          "padding": {
            "t": 0,
            "r": 0,
            "b": 0,
            "l": 0
          },
          "primaryAxisAlign": "MIN",
          "counterAxisAlign": "MIN",
          "sizingH": "FILL",
          "sizingV": "HUG"
        },
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      }
    ]
  },
  "appearance": {
    "nodeStyles": [],
    "screenshotObservation": "Matches visible region in supplied screenshot; exact style fields only where exported."
  },
  "copy": [],
  "resourceRefs": [],
  "accessibility": {
    "observed": "No accessibility labels, traits, identifiers or focus order exported.",
    "proposed": "Use logical reading order; decorative imagery/icons should not add duplicate focus. System chrome should be native.",
    "approvalStatus": "unapproved recommendation"
  },
  "interactive": false
}
```

### welcome.badge — Harvest badge

Nodes: `2:3875`, `2:4528`, `2:4529`, `2:3877`

```json
{
  "role": "label",
  "layout": {
    "source": "observed node tree",
    "sourceBox": {
      "x": -167,
      "y": 61,
      "w": 211,
      "h": 16
    },
    "sourceLayout": {
      "mode": "HORIZONTAL",
      "itemSpacing": 7,
      "padding": {
        "t": 0,
        "r": 0,
        "b": 0,
        "l": 0
      },
      "primaryAxisAlign": "MIN",
      "counterAxisAlign": "CENTER",
      "sizingH": "HUG",
      "sizingV": "HUG"
    },
    "derivedLocalBox": {
      "x": 28,
      "y": 511,
      "w": 211,
      "h": 16
    },
    "derivation": "Local coordinates derived by subtracting root origin (-195,-450); values are reference geometry, not approved adaptive constraints.",
    "nodeGeometry": [
      {
        "nodeId": "2:3875",
        "name": "Harvest badge",
        "type": "FRAME",
        "sourceBox": {
          "x": -167,
          "y": 61,
          "w": 211,
          "h": 16
        },
        "derivedLocalBox": {
          "x": 28,
          "y": 511,
          "w": 211,
          "h": 16
        },
        "sourceLayout": {
          "mode": "HORIZONTAL",
          "itemSpacing": 7,
          "padding": {
            "t": 0,
            "r": 0,
            "b": 0,
            "l": 0
          },
          "primaryAxisAlign": "MIN",
          "counterAxisAlign": "CENTER",
          "sizingH": "HUG",
          "sizingV": "HUG"
        },
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      },
      {
        "nodeId": "2:4528",
        "name": "sprout",
        "type": "FRAME",
        "sourceBox": {
          "x": -167,
          "y": 61,
          "w": 16,
          "h": 16
        },
        "derivedLocalBox": {
          "x": 28,
          "y": 511,
          "w": 16,
          "h": 16
        },
        "sourceLayout": {
          "mode": "NONE",
          "sizingH": "FIXED",
          "sizingV": "FIXED"
        },
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      },
      {
        "nodeId": "2:4529",
        "name": "Vector",
        "type": "VECTOR",
        "sourceBox": {
          "x": -164.33279418945312,
          "y": 63,
          "w": 10.665599822998047,
          "h": 12
        },
        "derivedLocalBox": {
          "x": 30.667205810546875,
          "y": 513,
          "w": 10.665599822998047,
          "h": 12
        },
        "sourceLayout": null,
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      },
      {
        "nodeId": "2:3877",
        "name": "Overline",
        "type": "TEXT",
        "sourceBox": {
          "x": -144,
          "y": 62.5,
          "w": 188,
          "h": 13
        },
        "derivedLocalBox": {
          "x": 51,
          "y": 512.5,
          "w": 188,
          "h": 13
        },
        "sourceLayout": null,
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      }
    ]
  },
  "appearance": {
    "nodeStyles": [
      {
        "nodeId": "2:3877",
        "font": {
          "family": "Inter",
          "style": "Semi Bold",
          "size": 11,
          "weight": 600,
          "lineHeight": "auto",
          "letterSpacing": 1.5,
          "textCase": "ORIGINAL",
          "textDecoration": "NONE",
          "align": "LEFT"
        },
        "color": {
          "hex": "#e2e9dc",
          "opacity": 1
        }
      }
    ],
    "screenshotObservation": "Matches visible region in supplied screenshot; exact style fields only where exported."
  },
  "copy": [
    {
      "nodeId": "2:3877",
      "text": "FROM OUR FARMS TO YOUR TABLE"
    }
  ],
  "resourceRefs": [
    "assets/vector-246.svg"
  ],
  "accessibility": {
    "observed": "No accessibility labels, traits, identifiers or focus order exported.",
    "proposed": "Use logical reading order; decorative imagery/icons should not add duplicate focus. System chrome should be native.",
    "approvalStatus": "unapproved recommendation"
  },
  "interactive": false
}
```

### welcome.headline — Headline

Nodes: `2:3878`

```json
{
  "role": "heading",
  "layout": {
    "source": "observed node tree",
    "sourceBox": {
      "x": -167,
      "y": 99,
      "w": 334,
      "h": 94
    },
    "sourceLayout": null,
    "derivedLocalBox": {
      "x": 28,
      "y": 549,
      "w": 334,
      "h": 94
    },
    "derivation": "Local coordinates derived by subtracting root origin (-195,-450); values are reference geometry, not approved adaptive constraints.",
    "nodeGeometry": [
      {
        "nodeId": "2:3878",
        "name": "Headline",
        "type": "TEXT",
        "sourceBox": {
          "x": -167,
          "y": 99,
          "w": 334,
          "h": 94
        },
        "derivedLocalBox": {
          "x": 28,
          "y": 549,
          "w": 334,
          "h": 94
        },
        "sourceLayout": null,
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      }
    ]
  },
  "appearance": {
    "nodeStyles": [
      {
        "nodeId": "2:3878",
        "font": {
          "family": "Lora",
          "style": "Regular",
          "size": 43,
          "weight": 400,
          "lineHeight": 47.30000102519989,
          "letterSpacing": -1.2999999523162842,
          "textCase": "ORIGINAL",
          "textDecoration": "NONE",
          "align": "LEFT"
        },
        "color": {
          "hex": "#faf8f1",
          "opacity": 1
        }
      }
    ],
    "screenshotObservation": "Matches visible region in supplied screenshot; exact style fields only where exported."
  },
  "copy": [
    {
      "nodeId": "2:3878",
      "text": "A little closer\nto the earth."
    }
  ],
  "resourceRefs": [],
  "accessibility": {
    "observed": "No accessibility labels, traits, identifiers or focus order exported.",
    "proposed": "Use logical reading order; decorative imagery/icons should not add duplicate focus. System chrome should be native.",
    "approvalStatus": "unapproved recommendation"
  },
  "interactive": false
}
```

### welcome.description — Description

Nodes: `2:3879`

```json
{
  "role": "text",
  "layout": {
    "source": "observed node tree",
    "sourceBox": {
      "x": -167,
      "y": 215,
      "w": 334,
      "h": 44
    },
    "sourceLayout": null,
    "derivedLocalBox": {
      "x": 28,
      "y": 665,
      "w": 334,
      "h": 44
    },
    "derivation": "Local coordinates derived by subtracting root origin (-195,-450); values are reference geometry, not approved adaptive constraints.",
    "nodeGeometry": [
      {
        "nodeId": "2:3879",
        "name": "Description",
        "type": "TEXT",
        "sourceBox": {
          "x": -167,
          "y": 215,
          "w": 334,
          "h": 44
        },
        "derivedLocalBox": {
          "x": 28,
          "y": 665,
          "w": 334,
          "h": 44
        },
        "sourceLayout": null,
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      }
    ]
  },
  "appearance": {
    "nodeStyles": [
      {
        "nodeId": "2:3879",
        "font": {
          "family": "Inter",
          "style": "Regular",
          "size": 14,
          "weight": 400,
          "lineHeight": 22.40000033378601,
          "letterSpacing": 0,
          "textCase": "ORIGINAL",
          "textDecoration": "NONE",
          "align": "LEFT"
        },
        "color": {
          "hex": "#e2e9dc",
          "opacity": 1
        }
      }
    ],
    "screenshotObservation": "Matches visible region in supplied screenshot; exact style fields only where exported."
  },
  "copy": [
    {
      "nodeId": "2:3879",
      "text": "Seasonal produce, honest growers, and a fresh start for your everyday."
    }
  ],
  "resourceRefs": [],
  "accessibility": {
    "observed": "No accessibility labels, traits, identifiers or focus order exported.",
    "proposed": "Use logical reading order; decorative imagery/icons should not add duplicate focus. System chrome should be native.",
    "approvalStatus": "unapproved recommendation"
  },
  "interactive": false
}
```

### welcome.primary — Get started

Nodes: `2:3880`, `2:3881`, `2:4531`, `2:4532`

```json
{
  "role": "button",
  "layout": {
    "source": "observed node tree",
    "sourceBox": {
      "x": -167,
      "y": 281,
      "w": 334,
      "h": 54
    },
    "sourceLayout": {
      "mode": "HORIZONTAL",
      "itemSpacing": 14,
      "padding": {
        "t": 0,
        "r": 0,
        "b": 0,
        "l": 0
      },
      "primaryAxisAlign": "CENTER",
      "counterAxisAlign": "CENTER",
      "sizingH": "FILL",
      "sizingV": "FIXED"
    },
    "derivedLocalBox": {
      "x": 28,
      "y": 731,
      "w": 334,
      "h": 54
    },
    "derivation": "Local coordinates derived by subtracting root origin (-195,-450); values are reference geometry, not approved adaptive constraints.",
    "nodeGeometry": [
      {
        "nodeId": "2:3880",
        "name": "Get started",
        "type": "FRAME",
        "sourceBox": {
          "x": -167,
          "y": 281,
          "w": 334,
          "h": 54
        },
        "derivedLocalBox": {
          "x": 28,
          "y": 731,
          "w": 334,
          "h": 54
        },
        "sourceLayout": {
          "mode": "HORIZONTAL",
          "itemSpacing": 14,
          "padding": {
            "t": 0,
            "r": 0,
            "b": 0,
            "l": 0
          },
          "primaryAxisAlign": "CENTER",
          "counterAxisAlign": "CENTER",
          "sizingH": "FILL",
          "sizingV": "FIXED"
        },
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      },
      {
        "nodeId": "2:3881",
        "name": "Label",
        "type": "TEXT",
        "sourceBox": {
          "x": -108,
          "y": 299.5,
          "w": 183,
          "h": 17
        },
        "derivedLocalBox": {
          "x": 87,
          "y": 749.5,
          "w": 183,
          "h": 17
        },
        "sourceLayout": null,
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      },
      {
        "nodeId": "2:4531",
        "name": "arrow-right",
        "type": "FRAME",
        "sourceBox": {
          "x": 89,
          "y": 298.5,
          "w": 19,
          "h": 19
        },
        "derivedLocalBox": {
          "x": 284,
          "y": 748.5,
          "w": 19,
          "h": 19
        },
        "sourceLayout": {
          "mode": "NONE",
          "sizingH": "FIXED",
          "sizingV": "FIXED"
        },
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      },
      {
        "nodeId": "2:4532",
        "name": "Vector",
        "type": "VECTOR",
        "sourceBox": {
          "x": 92.95770263671875,
          "y": 302.45770263671875,
          "w": 11.084600448608398,
          "h": 11.084600448608398
        },
        "derivedLocalBox": {
          "x": 287.95770263671875,
          "y": 752.4577026367188,
          "w": 11.084600448608398,
          "h": 11.084600448608398
        },
        "sourceLayout": null,
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      }
    ]
  },
  "appearance": {
    "nodeStyles": [
      {
        "nodeId": "2:3880",
        "fills": [
          {
            "hex": "#faf8f1",
            "opacity": 1
          }
        ],
        "cornerRadius": 12
      },
      {
        "nodeId": "2:3881",
        "font": {
          "family": "Inter",
          "style": "Semi Bold",
          "size": 14,
          "weight": 600,
          "lineHeight": "auto",
          "letterSpacing": 0,
          "textCase": "ORIGINAL",
          "textDecoration": "NONE",
          "align": "LEFT"
        },
        "color": {
          "hex": "#315d3d",
          "opacity": 1
        }
      }
    ],
    "screenshotObservation": "Matches visible region in supplied screenshot; exact style fields only where exported."
  },
  "copy": [
    {
      "nodeId": "2:3881",
      "text": "Let’s grow something good"
    }
  ],
  "resourceRefs": [
    "assets/vector-248.svg"
  ],
  "accessibility": {
    "observed": "No accessibility labels, traits, identifiers or focus order exported.",
    "proposed": "Expose one button with exact visible label; decorative arrow excluded from separate focus.",
    "approvalStatus": "unapproved recommendation"
  },
  "interactive": true
}
```

### welcome.login — Login prompt

Nodes: `2:3883`

```json
{
  "role": "text-action",
  "layout": {
    "source": "observed node tree",
    "sourceBox": {
      "x": -167,
      "y": 357,
      "w": 334,
      "h": 15
    },
    "sourceLayout": null,
    "derivedLocalBox": {
      "x": 28,
      "y": 807,
      "w": 334,
      "h": 15
    },
    "derivation": "Local coordinates derived by subtracting root origin (-195,-450); values are reference geometry, not approved adaptive constraints.",
    "nodeGeometry": [
      {
        "nodeId": "2:3883",
        "name": "Login prompt",
        "type": "TEXT",
        "sourceBox": {
          "x": -167,
          "y": 357,
          "w": 334,
          "h": 15
        },
        "derivedLocalBox": {
          "x": 28,
          "y": 807,
          "w": 334,
          "h": 15
        },
        "sourceLayout": null,
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      }
    ]
  },
  "appearance": {
    "nodeStyles": [
      {
        "nodeId": "2:3883",
        "font": {
          "family": "Inter",
          "style": "Regular",
          "size": 12,
          "weight": 400,
          "lineHeight": "auto",
          "letterSpacing": 0,
          "textCase": "ORIGINAL",
          "textDecoration": "NONE",
          "align": "CENTER"
        },
        "color": {
          "hex": "#e2e9dc",
          "opacity": 1
        }
      }
    ],
    "screenshotObservation": "Centered sentence with Log in at end; no separate action node or explicit hit bounds."
  },
  "copy": [
    {
      "nodeId": "2:3883",
      "text": "Already part of the family?  Log in"
    }
  ],
  "resourceRefs": [],
  "accessibility": {
    "observed": "No accessibility labels, traits, identifiers or focus order exported.",
    "proposed": "Expose Log in as one action; determine hit bounds and expanded target with design approval.",
    "approvalStatus": "unapproved recommendation"
  },
  "interactive": true
}
```

### welcome.footer — Organic assurance

Nodes: `2:3884`

```json
{
  "role": "footer",
  "layout": {
    "source": "observed node tree",
    "sourceBox": {
      "x": -167,
      "y": 394,
      "w": 334,
      "h": 12
    },
    "sourceLayout": null,
    "derivedLocalBox": {
      "x": 28,
      "y": 844,
      "w": 334,
      "h": 12
    },
    "derivation": "Local coordinates derived by subtracting root origin (-195,-450); values are reference geometry, not approved adaptive constraints.",
    "nodeGeometry": [
      {
        "nodeId": "2:3884",
        "name": "Organic assurance",
        "type": "TEXT",
        "sourceBox": {
          "x": -167,
          "y": 394,
          "w": 334,
          "h": 12
        },
        "derivedLocalBox": {
          "x": 28,
          "y": 844,
          "w": 334,
          "h": 12
        },
        "sourceLayout": null,
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      }
    ]
  },
  "appearance": {
    "nodeStyles": [
      {
        "nodeId": "2:3884",
        "font": {
          "family": "Inter",
          "style": "Regular",
          "size": 10,
          "weight": 400,
          "lineHeight": "auto",
          "letterSpacing": 1,
          "textCase": "ORIGINAL",
          "textDecoration": "NONE",
          "align": "CENTER"
        },
        "color": {
          "hex": "#e2e9dc",
          "opacity": 1
        }
      }
    ],
    "screenshotObservation": "Matches visible region in supplied screenshot; exact style fields only where exported."
  },
  "copy": [
    {
      "nodeId": "2:3884",
      "text": "100% ORGANIC  ·  ALWAYS SEASONAL"
    }
  ],
  "resourceRefs": [],
  "accessibility": {
    "observed": "No accessibility labels, traits, identifiers or focus order exported.",
    "proposed": "Use logical reading order; decorative imagery/icons should not add duplicate focus. System chrome should be native.",
    "approvalStatus": "unapproved recommendation"
  },
  "interactive": false
}
```

### welcome.home — Home indicator

Nodes: `2:3885`, `2:3886`

```json
{
  "role": "system-chrome",
  "layout": {
    "source": "observed node tree",
    "sourceBox": {
      "x": -195,
      "y": 420,
      "w": 390,
      "h": 30
    },
    "sourceLayout": {
      "mode": "HORIZONTAL",
      "itemSpacing": 0,
      "padding": {
        "t": 0,
        "r": 0,
        "b": 8,
        "l": 0
      },
      "primaryAxisAlign": "CENTER",
      "counterAxisAlign": "MAX",
      "sizingH": "FILL",
      "sizingV": "FIXED"
    },
    "derivedLocalBox": {
      "x": 0,
      "y": 870,
      "w": 390,
      "h": 30
    },
    "derivation": "Local coordinates derived by subtracting root origin (-195,-450); values are reference geometry, not approved adaptive constraints.",
    "nodeGeometry": [
      {
        "nodeId": "2:3885",
        "name": "Home indicator",
        "type": "FRAME",
        "sourceBox": {
          "x": -195,
          "y": 420,
          "w": 390,
          "h": 30
        },
        "derivedLocalBox": {
          "x": 0,
          "y": 870,
          "w": 390,
          "h": 30
        },
        "sourceLayout": {
          "mode": "HORIZONTAL",
          "itemSpacing": 0,
          "padding": {
            "t": 0,
            "r": 0,
            "b": 8,
            "l": 0
          },
          "primaryAxisAlign": "CENTER",
          "counterAxisAlign": "MAX",
          "sizingH": "FILL",
          "sizingV": "FIXED"
        },
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      },
      {
        "nodeId": "2:3886",
        "name": "Gesture handle",
        "type": "RECTANGLE",
        "sourceBox": {
          "x": -63,
          "y": 438,
          "w": 126,
          "h": 4
        },
        "derivedLocalBox": {
          "x": 132,
          "y": 888,
          "w": 126,
          "h": 4
        },
        "sourceLayout": {
          "mode": "NONE",
          "sizingH": "FIXED",
          "sizingV": "FIXED"
        },
        "derivation": "Screen-local coordinates derived by subtracting root origin (-195,-450); dimensions and layout are exported reference evidence."
      }
    ]
  },
  "appearance": {
    "nodeStyles": [
      {
        "nodeId": "2:3886",
        "fills": [
          {
            "hex": "#faf8f1",
            "opacity": 1
          }
        ],
        "cornerRadius": 100
      }
    ],
    "screenshotObservation": "Cream rounded horizontal handle at bottom."
  },
  "copy": [],
  "resourceRefs": [],
  "accessibility": {
    "observed": "No accessibility labels, traits, identifiers or focus order exported.",
    "proposed": "Use logical reading order; decorative imagery/icons should not add duplicate focus. System chrome should be native.",
    "approvalStatus": "unapproved recommendation"
  },
  "interactive": false
}
```

## Flows

| Trigger | Destination | Evidence status |
|---|---|---|
| Tap “Let’s grow something good” (2:3880) | Unknown; guard and back behavior unknown | Visible affordance observed; routing unknown |
| Tap “Log in” within prompt (2:3883) | Unknown; guard and back behavior unknown | Visible affordance observed; routing unknown |

## Acceptance criteria

AC-WEL-01: Given the harness presents Welcome at the reference viewport, when rendered, then all listed components, exact source copy, geometry, resource references and exported style values match their node evidence.

AC-WEL-02: Given the reference screen, when reviewing layering, then photography fills the viewport, branding remains above the message and lower copy remains readable against the visible green scrim; missing scrim parameters remain a design dependency.

AC-WEL-03: Given no route decisions, when reviewing either action contract, then its destination/guard/back behavior are recorded unknown; no recommendation is represented as observed behavior.

Proposed AC-WEL-04: After approval of accessibility/adaptive policy, both controls are reachable, semantic and at least 44pt targets across the approved matrix, with no copy clipping or system-safe-area overlap.

## Dependencies and impacts

Dependencies: source assets/font rights, scrim recipe, supported viewport/text matrix, routing and safe-area decisions. API impact: no API requirement evidenced; runtime impact remains unknown until action contracts are selected. Data impact: no data collection/persistence evidenced. Security impact: static content adds no credential handling; future authentication is outside this draft. Environment impact: source resources and fonts required; device/simulator matrix and app harness unavailable.

## Test subtasks

### Unit

#### UT-WEL-01 — Preserve reference content and style model

Behavior source: observed. Categories: initial-state. Components: welcome.brand, welcome.badge, welcome.headline, welcome.description, welcome.primary, welcome.login, welcome.footer, welcome.hero.

Preconditions: Supplied design parsed; screen presentation selected in harness.

Steps:
1. Build presentation model from node 2:3859.
2. Compare each text value and source style with design.json.

Expected results:
- All six marketing text blocks and primary label match exactly, including headline newline, curly apostrophe, double spaces and middle dot.
- No missing hero/vector references; original node IDs preserved.

#### UT-WEL-02 — Unknown route provenance is retained

Behavior source: unknown. Categories: navigation. Components: welcome.primary, welcome.login.

Preconditions: No route or API approval available.

Steps:
1. Inspect both action descriptors.
2. Inspect any generated navigation acceptance criteria.

Expected results:
- Both destinations, guards and back behavior remain unknown.
- Neither onboarding, login screen nor home is asserted as observed or approved.

#### UT-WEL-03 — Single dispatch under repeat activation — proposed

Behavior source: proposed. Categories: rapid-tap, navigation. Components: welcome.primary, welcome.login.

Preconditions: Decision dependency: approve action destinations and one-in-flight dispatch policy; use injected spy router and suspended completion.

Steps:
1. Invoke primary action ten times within 100 ms.
2. Complete dispatch; reset and repeat for login.

Expected results:
- Recommended oracle: exactly one dispatch per burst, with chosen action and approved destination; no second stack entry.
- After completion a new deliberate action can dispatch once; no analytics/API invocation assumed.

#### UT-WEL-04 — Cancel and reject route request — proposed

Behavior source: proposed. Categories: errors, lifecycle. Components: welcome.primary, welcome.login.

Preconditions: Decision dependency: approve routing error/cancellation contract; spy router returns cancellation then failure.

Steps:
1. Activate each entry action with cancellation fixture.
2. Repeat using failure fixture and retry once.

Expected results:
- Recommended oracle: cancellation leaves Welcome visible and unlocks both actions; zero destination presentations.
- Failure leaves Welcome visible, presents one approved error state if required, and retry yields exactly one dispatch; do not invent error wording.

### UI

#### UI-WEL-01 — Reference geometry, photo and layering

Behavior source: observed. Categories: presence, visual. Components: welcome.canvas, welcome.hero, welcome.scrim, welcome.status, welcome.welcome-layout, welcome.brand, welcome.message-layout, welcome.badge, welcome.headline, welcome.description, welcome.primary, welcome.login, welcome.footer, welcome.home.

Preconditions: Harness presents Welcome at 390×900 with supplied reference state.

Steps:
1. Capture unscaled screenshot.
2. Compare all regions and node-local boxes; inspect photo crop and darkening.
3. Compare status time/device frames and every status glyph against their node geometry, not only the outer band.

Expected results:
- Canvas fills 390×900; background and scrim cover it; no empty bands.
- Welcome container is (0,50,390,820), padding top26/right28/bottom14/left28; brand box (28,76,334,57); message box (28,511,334,345).
- Photo shows same grower/produce composition; dark treatment strengthens toward bottom. Gradient numeric fidelity cannot be certified without missing stops/assets.
- Status occupies y0–50; home area y870–900; handle (132,888,126,4), bottom8, radius100 and cream fill.
- Status time 2:3863 has local box (24,16.5,30,17). Device frame and cellular/Wi-Fi/battery frames and vectors each match their exact exported local boxes and sourceLayout in welcome.status.layout.nodeGeometry; device horizontal gap is 5, center alignment, with no glyph displacement within the 50-high band.

#### UI-WEL-02 — Exact text and CTA anatomy

Behavior source: observed. Categories: presence, visual. Components: welcome.brand, welcome.badge, welcome.headline, welcome.description, welcome.primary, welcome.login, welcome.footer.

Preconditions: Reference device/state, original fonts available.

Steps:
1. Read all copy and compare with exported strings.
2. Inspect typography, icon assets and button alignment.
3. Measure brand row, large sprout/vector, wordmark, promise, badge sprout/vector, CTA label/arrow/vector and their container spacing against nodeGeometry.

Expected results:
- Headline is A little closer\nto the earth. using Lora43 regular, lineHeight47.30000102519989, letterSpacing−1.2999999523162842, cream #faf8f1.
- Description uses Inter14/400, lineHeight22.40000033378601 and #e2e9dc.
- CTA box (28,731,334,54), fill #faf8f1 radius12; label Inter14/600 #315d3d and 19×19 arrow, gap14.
- Every other text exactly equals component copy; brand sprout and harvest sprout use their distinct referenced vectors.
- Brand row 2:3870 is (105,76,180,35), horizontal gap8 and center counter-axis alignment. Brand sprout 2:4525 is (105,76.5,34,34); its vector 2:4526 matches exported local box. Wordmark 2:3872 is (147,76,138,35). Promise 2:3873 is (112,121,166,12). Brand lockup vertical gap10 and center alignment are preserved; a 16×16 replacement sprout fails.
- Harvest badge container 2:3875 is (28,511,211,16), horizontal gap7 and center alignment; its sprout 2:4528 is (28,511,16,16), distinct from the 34×34 brand sprout. Its vector and overline boxes match exported nodeGeometry.
- CTA label 2:3881 is (87,749.5,183,17); arrow frame 2:4531 is (284,748.5,19,19) and vector 2:4532 matches its exported box. Source center alignment and gap14 are preserved.
- Every grouped descendant listed in nodeGeometry retains exported width/height and position, layout alignment, spacing and padding at the reference viewport, including status glyphs and home handle; matching outer bounds alone is insufficient.

#### UI-WEL-03 — Entry actions require destination decision

Behavior source: unknown. Categories: navigation. Components: welcome.primary, welcome.login.

Preconditions: No routing evidence supplied.

Steps:
1. Locate primary and Log in affordances.
2. Review proposed runtime route assertions before execution.

Expected results:
- Primary and login each have one flow descriptor with destination unknown.
- Navigation success test is blocked until a chosen destination and presentation contract exist; visible action copy alone does not establish a route.

#### UI-WEL-04 — Hit region boundaries — proposed

Behavior source: proposed. Categories: navigation. Components: welcome.primary, welcome.login, welcome.hero, welcome.footer.

Preconditions: Decision dependency: approve both control hit bounds; instrument action counters.

Steps:
1. Tap center and inside edge of each approved target.
2. Reset; tap one point outside each target, noninteractive login prefix, hero, footer and arrow outside button bounds.

Expected results:
- Recommended oracle: each inside tap invokes its action exactly once.
- Each outside/decorative/prefix tap invokes zero actions unless full sentence activation is explicitly selected.

#### UI-WEL-05 — VoiceOver and larger text — proposed

Behavior source: proposed. Categories: accessibility. Components: welcome.canvas, welcome.hero, welcome.scrim, welcome.status, welcome.welcome-layout, welcome.brand, welcome.message-layout, welcome.badge, welcome.headline, welcome.description, welcome.primary, welcome.login, welcome.footer, welcome.home.

Preconditions: Decision dependency: approve accessibility behavior; VoiceOver enabled and AX text-size fixture.

Steps:
1. Traverse screen with VoiceOver from branding to footer.
2. Activate both actions; enlarge text to approved maximum.

Expected results:
- Recommended oracle: copy announced in visual reading order; exactly two independently actionable entry controls with meaningful labels.
- Photo, scrim, duplicate sprouts and arrow do not receive separate focus; system chrome stays system-owned.
- Controls have at least 44×44pt targets, all copy readable and neither control clipped at approved maximum text size.

#### UI-WEL-06 — Compact and large viewport — proposed

Behavior source: proposed. Categories: responsive. Components: welcome.canvas, welcome.hero, welcome.scrim, welcome.status, welcome.welcome-layout, welcome.brand, welcome.message-layout, welcome.badge, welcome.headline, welcome.description, welcome.primary, welcome.login, welcome.footer, welcome.home.

Preconditions: Decision dependency: approve device matrix and adaptive/scroll policy; suggested fixtures 320×568 and 430×932.

Steps:
1. Present each viewport with reference content.
2. Inspect header/status and footer/home separation; reach both controls.

Expected results:
- Recommended oracle: background covers viewport without distortion; no text overlap, truncation or collision with native safe areas.
- Both actions remain reachable, with approved scrolling/reflow if required; 390×900 coordinates are not blindly scaled.

#### UI-WEL-07 — Repeat activation and return — proposed

Behavior source: proposed. Categories: navigation, rapid-tap. Components: welcome.primary, welcome.login.

Preconditions: Decision dependency: approve destinations, back/cancel and duplicate suppression.

Steps:
1. Tap primary ten times rapidly; return using approved back/cancel.
2. Repeat for login.

Expected results:
- Recommended oracle: exactly one destination presentation for each burst.
- Returning restores Welcome exact visible copy and usable controls; one later tap produces one presentation, with no duplicate stack entries.

## Open questions

- What destination, presentation mode, guard and back/cancel behavior apply to each entry action?
- Is only Log in actionable or the full sentence, and what minimum hit bounds apply?
- When is Welcome presented, including authenticated, first-launch and returning-user states?
- Supply actual hero/vector assets and font licensing/registration evidence; the tree provides paths, not asset contents.
- What are the photo fit/crop rules and exact scrim gradient stops, opacity and blend mode?
- Which devices, orientations, Dynamic Type sizes, locales and themes are supported; what compact-layout/scrolling policy is approved?
- What accessibility focus order, semantics, contrast targets and control identifiers are approved?
- Does either action require network/API work; if so provide request/error/offline/loading and retry contracts? No API behavior is evidenced.
- Should status bar/home indicator be native system chrome; what safe-area behavior applies on devices with other inset values?

## Definition of done

Approved source resources/behavior and responsive/accessibility decisions resolved; screen implemented against current source hashes; all agreed cases executed with receipts; matching device/state screenshots independently captured and compared using approved tolerances plus component review; no unresolved fidelity differences. Current draft does not meet those execution requirements.

## Access and validation limits

- Offline analysis only; no live Figma/Jira connector calls or prototype connections.
- Asset paths retained; actual source image/vector files not supplied in task evidence.
- No app source/simulator output supplied; unit/UI cases are specifications, not executed app tests.
- No workflow run/context manifest supplied; parent owns shared state and approvals. No phase transactions were performed.
- No routing/API/analytics approval inferred from WELCOME_REFERENCE examples.
