# Draft Jira story: Implement Field & Folk welcome presentation

**Story ID:** WEL-01 · **Platform:** iOS · **Status:** Draft, behavior decisions unresolved

As a person opening the welcome experience, I want to see the Field & Folk identity and two entry affordances so I can choose the next action once its behavior is approved. This source does not establish that welcome is the initial app launch destination.

## Scope and source

Reproduce the supplied 390 × 900 screen, all exported geometry, typography, text and resource references. Each component group below explains its boundary through its member source nodes. Screen-relative coordinates are derived by subtracting (-195,-450); original boxes and layout rules remain authoritative.

The screenshot shows a full-screen grower photograph, pale branding near the top, and a lower dark-green treatment behind marketing and entry controls. The canvas vertical layout has zero padding/gap; status bar is 50 high, welcome is 820 high with padding top26/right28/bottom14/left28 and SPACE_BETWEEN, home region is30 high. Brand lockup gap10 and bottom message gap22 are exported. Safe areas are visual reference geometry, not a proven runtime OS policy.

## Component specification

### welcome.screen — Screen canvas

Source nodes: 2:3859. Role: screen. Interactive: False.

```json
{
  "layout": {
    "sourceKind": "observed",
    "nodes": {
      "2:3859": {
        "box": {
          "x": -195,
          "y": -450,
          "w": 390,
          "h": 900
        },
        "layout": {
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
        }
      }
    },
    "derivedScreenRelativeBoxes": {
      "2:3859": {
        "x": 0,
        "y": 0,
        "w": 390,
        "h": 900
      }
    },
    "derivation": "Derived coordinates subtract screen origin (-195,-450); not independent measurements."
  },
  "appearance": {
    "sourceKind": "observed",
    "nodes": {
      "2:3859": {
        "fills": [
          {
            "hex": "#203b2a",
            "opacity": 1
          }
        ]
      }
    }
  },
  "copy": {},
  "resourceRefs": [],
  "accessibility": {
    "sourceKind": "proposed",
    "recommendation": "Read meaningful text in visual order; heading trait for headline; avoid duplicate container focus.",
    "unknown": "Accessibility labels, traits, identifiers, Dynamic Type and contrast compliance are not exported."
  }
}
```

### welcome.hero — Farm harvest photograph

Source nodes: 2:3860. Role: image. Interactive: False.

```json
{
  "layout": {
    "sourceKind": "observed",
    "nodes": {
      "2:3860": {
        "box": {
          "x": -195,
          "y": -450,
          "w": 390,
          "h": 900
        },
        "layout": {
          "mode": "NONE",
          "sizingH": "FIXED",
          "sizingV": "FIXED"
        }
      }
    },
    "derivedScreenRelativeBoxes": {
      "2:3860": {
        "x": 0,
        "y": 0,
        "w": 390,
        "h": 900
      }
    },
    "derivation": "Derived coordinates subtract screen origin (-195,-450); not independent measurements."
  },
  "appearance": {
    "sourceKind": "observed",
    "nodes": {
      "2:3860": {
        "assets": {
          "2x": "assets/farm-harvest@2x.png",
          "3x": "assets/farm-harvest@3x.png"
        }
      }
    },
    "screenshotObservation": "Full-viewport smiling grower holding harvested vegetables in garden; crop shown by supplied 390x900 screenshot. Content-fill mode is proposed; not exported."
  },
  "copy": {},
  "resourceRefs": [
    "assets/farm-harvest@2x.png",
    "assets/farm-harvest@3x.png"
  ],
  "accessibility": {
    "sourceKind": "proposed",
    "recommendation": "Hide decorative artwork from focus.",
    "unknown": "Accessibility labels, traits, identifiers, Dynamic Type and contrast compliance are not exported."
  }
}
```

### welcome.scrim — Photo scrim

Source nodes: 2:3861. Role: overlay. Interactive: False.

```json
{
  "layout": {
    "sourceKind": "observed",
    "nodes": {
      "2:3861": {
        "box": {
          "x": -195,
          "y": -450,
          "w": 390,
          "h": 900
        },
        "layout": {
          "mode": "NONE",
          "sizingH": "FIXED",
          "sizingV": "FIXED"
        }
      }
    },
    "derivedScreenRelativeBoxes": {
      "2:3861": {
        "x": 0,
        "y": 0,
        "w": 390,
        "h": 900
      }
    },
    "derivation": "Derived coordinates subtract screen origin (-195,-450); not independent measurements."
  },
  "appearance": {
    "sourceKind": "observed",
    "nodes": {
      "2:3861": {}
    },
    "screenshotObservation": "Dark green treatment becomes strongest toward bottom; upper photograph remains visible.",
    "unknown": "No fill, opacity, gradient stops or blend mode exported; #203b2a is canvas fill, not a proven gradient endpoint."
  },
  "copy": {},
  "resourceRefs": [],
  "accessibility": {
    "sourceKind": "proposed",
    "recommendation": "Hide decorative artwork from focus.",
    "unknown": "Accessibility labels, traits, identifiers, Dynamic Type and contrast compliance are not exported."
  }
}
```

### welcome.status — Status bar

Source nodes: 2:3862, 2:3863, 2:3864, 2:4516, 2:4517, 2:4519, 2:4520, 2:4522, 2:4523. Role: system chrome. Interactive: False.

```json
{
  "layout": {
    "sourceKind": "observed",
    "nodes": {
      "2:3862": {
        "box": {
          "x": -195,
          "y": -450,
          "w": 390,
          "h": 50
        },
        "layout": {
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
        }
      },
      "2:3863": {
        "box": {
          "x": -171,
          "y": -433.5,
          "w": 30,
          "h": 17
        }
      },
      "2:3864": {
        "box": {
          "x": 102,
          "y": -433.5,
          "w": 69,
          "h": 17
        },
        "layout": {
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
        }
      },
      "2:4516": {
        "box": {
          "x": 102,
          "y": -433.5,
          "w": 17,
          "h": 17
        },
        "layout": {
          "mode": "NONE",
          "sizingH": "FIXED",
          "sizingV": "FIXED"
        }
      },
      "2:4517": {
        "box": {
          "x": 102,
          "y": -429.77191162109375,
          "w": 16.31999969482422,
          "h": 10.393799781799316
        }
      },
      "2:4519": {
        "box": {
          "x": 124,
          "y": -433.5,
          "w": 17,
          "h": 17
        },
        "layout": {
          "mode": "NONE",
          "sizingH": "FIXED",
          "sizingV": "FIXED"
        }
      },
      "2:4520": {
        "box": {
          "x": 124.8499984741211,
          "y": -430.6643981933594,
          "w": 14.570448875427246,
          "h": 10.479022979736328
        }
      },
      "2:4522": {
        "box": {
          "x": 146,
          "y": -433.5,
          "w": 25,
          "h": 17
        },
        "layout": {
          "mode": "NONE",
          "sizingH": "FIXED",
          "sizingV": "FIXED"
        }
      },
      "2:4523": {
        "box": {
          "x": 146,
          "y": -430.1000061035156,
          "w": 24.400089263916016,
          "h": 11.050000190734863
        }
      }
    },
    "derivedScreenRelativeBoxes": {
      "2:3862": {
        "x": 0,
        "y": 0,
        "w": 390,
        "h": 50
      },
      "2:3863": {
        "x": 24,
        "y": 16.5,
        "w": 30,
        "h": 17
      },
      "2:3864": {
        "x": 297,
        "y": 16.5,
        "w": 69,
        "h": 17
      },
      "2:4516": {
        "x": 297,
        "y": 16.5,
        "w": 17,
        "h": 17
      },
      "2:4517": {
        "x": 297,
        "y": 20.22808837890625,
        "w": 16.31999969482422,
        "h": 10.393799781799316
      },
      "2:4519": {
        "x": 319,
        "y": 16.5,
        "w": 17,
        "h": 17
      },
      "2:4520": {
        "x": 319.8499984741211,
        "y": 19.335601806640625,
        "w": 14.570448875427246,
        "h": 10.479022979736328
      },
      "2:4522": {
        "x": 341,
        "y": 16.5,
        "w": 25,
        "h": 17
      },
      "2:4523": {
        "x": 341,
        "y": 19.899993896484375,
        "w": 24.400089263916016,
        "h": 11.050000190734863
      }
    },
    "derivation": "Derived coordinates subtract screen origin (-195,-450); not independent measurements."
  },
  "appearance": {
    "sourceKind": "observed",
    "nodes": {
      "2:3862": {},
      "2:3863": {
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
      },
      "2:3864": {},
      "2:4516": {},
      "2:4517": {},
      "2:4519": {},
      "2:4520": {},
      "2:4522": {},
      "2:4523": {}
    }
  },
  "copy": {
    "2:3863": "9:41"
  },
  "resourceRefs": [
    "assets/vector-238.svg",
    "assets/vector-240.svg",
    "assets/vector-242.svg"
  ],
  "accessibility": {
    "sourceKind": "proposed",
    "recommendation": "Use native system chrome; do not hardcode sample time or battery.",
    "unknown": "Accessibility labels, traits, identifiers, Dynamic Type and contrast compliance are not exported."
  }
}
```

### welcome.content — Welcome layout

Source nodes: 2:3868. Role: container. Interactive: False.

```json
{
  "layout": {
    "sourceKind": "observed",
    "nodes": {
      "2:3868": {
        "box": {
          "x": -195,
          "y": -400,
          "w": 390,
          "h": 820
        },
        "layout": {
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
        }
      }
    },
    "derivedScreenRelativeBoxes": {
      "2:3868": {
        "x": 0,
        "y": 50,
        "w": 390,
        "h": 820
      }
    },
    "derivation": "Derived coordinates subtract screen origin (-195,-450); not independent measurements."
  },
  "appearance": {
    "sourceKind": "observed",
    "nodes": {
      "2:3868": {}
    }
  },
  "copy": {},
  "resourceRefs": [],
  "accessibility": {
    "sourceKind": "proposed",
    "recommendation": "Read meaningful text in visual order; heading trait for headline; avoid duplicate container focus.",
    "unknown": "Accessibility labels, traits, identifiers, Dynamic Type and contrast compliance are not exported."
  }
}
```

### welcome.brand-group — Brand lockup

Source nodes: 2:3869, 2:3870. Role: container. Interactive: False.

```json
{
  "layout": {
    "sourceKind": "observed",
    "nodes": {
      "2:3869": {
        "box": {
          "x": -167,
          "y": -374,
          "w": 334,
          "h": 57
        },
        "layout": {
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
        }
      },
      "2:3870": {
        "box": {
          "x": -90,
          "y": -374,
          "w": 180,
          "h": 35
        },
        "layout": {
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
        }
      }
    },
    "derivedScreenRelativeBoxes": {
      "2:3869": {
        "x": 28,
        "y": 76,
        "w": 334,
        "h": 57
      },
      "2:3870": {
        "x": 105,
        "y": 76,
        "w": 180,
        "h": 35
      }
    },
    "derivation": "Derived coordinates subtract screen origin (-195,-450); not independent measurements."
  },
  "appearance": {
    "sourceKind": "observed",
    "nodes": {
      "2:3869": {},
      "2:3870": {}
    }
  },
  "copy": {},
  "resourceRefs": [],
  "accessibility": {
    "sourceKind": "proposed",
    "recommendation": "Read meaningful text in visual order; heading trait for headline; avoid duplicate container focus.",
    "unknown": "Accessibility labels, traits, identifiers, Dynamic Type and contrast compliance are not exported."
  }
}
```

### welcome.brand-icon — Brand sprout

Source nodes: 2:4525, 2:4526. Role: decorative icon. Interactive: False.

```json
{
  "layout": {
    "sourceKind": "observed",
    "nodes": {
      "2:4525": {
        "box": {
          "x": -90,
          "y": -373.5,
          "w": 34,
          "h": 34
        },
        "layout": {
          "mode": "NONE",
          "sizingH": "FIXED",
          "sizingV": "FIXED"
        }
      },
      "2:4526": {
        "box": {
          "x": -84.33219909667969,
          "y": -369.25,
          "w": 22.664400100708008,
          "h": 25.5
        }
      }
    },
    "derivedScreenRelativeBoxes": {
      "2:4525": {
        "x": 105,
        "y": 76.5,
        "w": 34,
        "h": 34
      },
      "2:4526": {
        "x": 110.66780090332031,
        "y": 80.75,
        "w": 22.664400100708008,
        "h": 25.5
      }
    },
    "derivation": "Derived coordinates subtract screen origin (-195,-450); not independent measurements."
  },
  "appearance": {
    "sourceKind": "observed",
    "nodes": {
      "2:4525": {},
      "2:4526": {}
    }
  },
  "copy": {},
  "resourceRefs": [
    "assets/vector-244.svg"
  ],
  "accessibility": {
    "sourceKind": "proposed",
    "recommendation": "Hide decorative artwork from focus.",
    "unknown": "Accessibility labels, traits, identifiers, Dynamic Type and contrast compliance are not exported."
  }
}
```

### welcome.wordmark — Wordmark

Source nodes: 2:3872. Role: brand text. Interactive: False.

```json
{
  "layout": {
    "sourceKind": "observed",
    "nodes": {
      "2:3872": {
        "box": {
          "x": -48,
          "y": -374,
          "w": 138,
          "h": 35
        }
      }
    },
    "derivedScreenRelativeBoxes": {
      "2:3872": {
        "x": 147,
        "y": 76,
        "w": 138,
        "h": 35
      }
    },
    "derivation": "Derived coordinates subtract screen origin (-195,-450); not independent measurements."
  },
  "appearance": {
    "sourceKind": "observed",
    "nodes": {
      "2:3872": {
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
      }
    }
  },
  "copy": {
    "2:3872": "field & folk"
  },
  "resourceRefs": [],
  "accessibility": {
    "sourceKind": "proposed",
    "recommendation": "Read meaningful text in visual order; heading trait for headline; avoid duplicate container focus.",
    "unknown": "Accessibility labels, traits, identifiers, Dynamic Type and contrast compliance are not exported."
  }
}
```

### welcome.tagline — Brand promise

Source nodes: 2:3873. Role: text. Interactive: False.

```json
{
  "layout": {
    "sourceKind": "observed",
    "nodes": {
      "2:3873": {
        "box": {
          "x": -83,
          "y": -329,
          "w": 166,
          "h": 12
        }
      }
    },
    "derivedScreenRelativeBoxes": {
      "2:3873": {
        "x": 112,
        "y": 121,
        "w": 166,
        "h": 12
      }
    },
    "derivation": "Derived coordinates subtract screen origin (-195,-450); not independent measurements."
  },
  "appearance": {
    "sourceKind": "observed",
    "nodes": {
      "2:3873": {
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
    }
  },
  "copy": {
    "2:3873": "GOOD FOOD. ROOTED IN NATURE."
  },
  "resourceRefs": [],
  "accessibility": {
    "sourceKind": "proposed",
    "recommendation": "Read meaningful text in visual order; heading trait for headline; avoid duplicate container focus.",
    "unknown": "Accessibility labels, traits, identifiers, Dynamic Type and contrast compliance are not exported."
  }
}
```

### welcome.message — Welcome message layout

Source nodes: 2:3874. Role: container. Interactive: False.

```json
{
  "layout": {
    "sourceKind": "observed",
    "nodes": {
      "2:3874": {
        "box": {
          "x": -167,
          "y": 61,
          "w": 334,
          "h": 345
        },
        "layout": {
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
        }
      }
    },
    "derivedScreenRelativeBoxes": {
      "2:3874": {
        "x": 28,
        "y": 511,
        "w": 334,
        "h": 345
      }
    },
    "derivation": "Derived coordinates subtract screen origin (-195,-450); not independent measurements."
  },
  "appearance": {
    "sourceKind": "observed",
    "nodes": {
      "2:3874": {}
    }
  },
  "copy": {},
  "resourceRefs": [],
  "accessibility": {
    "sourceKind": "proposed",
    "recommendation": "Read meaningful text in visual order; heading trait for headline; avoid duplicate container focus.",
    "unknown": "Accessibility labels, traits, identifiers, Dynamic Type and contrast compliance are not exported."
  }
}
```

### welcome.badge — Harvest badge

Source nodes: 2:3875, 2:4528, 2:4529, 2:3877. Role: overline with decorative icon. Interactive: False.

```json
{
  "layout": {
    "sourceKind": "observed",
    "nodes": {
      "2:3875": {
        "box": {
          "x": -167,
          "y": 61,
          "w": 211,
          "h": 16
        },
        "layout": {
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
        }
      },
      "2:4528": {
        "box": {
          "x": -167,
          "y": 61,
          "w": 16,
          "h": 16
        },
        "layout": {
          "mode": "NONE",
          "sizingH": "FIXED",
          "sizingV": "FIXED"
        }
      },
      "2:4529": {
        "box": {
          "x": -164.33279418945312,
          "y": 63,
          "w": 10.665599822998047,
          "h": 12
        }
      },
      "2:3877": {
        "box": {
          "x": -144,
          "y": 62.5,
          "w": 188,
          "h": 13
        }
      }
    },
    "derivedScreenRelativeBoxes": {
      "2:3875": {
        "x": 28,
        "y": 511,
        "w": 211,
        "h": 16
      },
      "2:4528": {
        "x": 28,
        "y": 511,
        "w": 16,
        "h": 16
      },
      "2:4529": {
        "x": 30.667205810546875,
        "y": 513,
        "w": 10.665599822998047,
        "h": 12
      },
      "2:3877": {
        "x": 51,
        "y": 512.5,
        "w": 188,
        "h": 13
      }
    },
    "derivation": "Derived coordinates subtract screen origin (-195,-450); not independent measurements."
  },
  "appearance": {
    "sourceKind": "observed",
    "nodes": {
      "2:3875": {},
      "2:4528": {},
      "2:4529": {},
      "2:3877": {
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
    }
  },
  "copy": {
    "2:3877": "FROM OUR FARMS TO YOUR TABLE"
  },
  "resourceRefs": [
    "assets/vector-246.svg"
  ],
  "accessibility": {
    "sourceKind": "proposed",
    "recommendation": "Read meaningful text in visual order; heading trait for headline; avoid duplicate container focus.",
    "unknown": "Accessibility labels, traits, identifiers, Dynamic Type and contrast compliance are not exported."
  }
}
```

### welcome.headline — Headline

Source nodes: 2:3878. Role: heading. Interactive: False.

```json
{
  "layout": {
    "sourceKind": "observed",
    "nodes": {
      "2:3878": {
        "box": {
          "x": -167,
          "y": 99,
          "w": 334,
          "h": 94
        }
      }
    },
    "derivedScreenRelativeBoxes": {
      "2:3878": {
        "x": 28,
        "y": 549,
        "w": 334,
        "h": 94
      }
    },
    "derivation": "Derived coordinates subtract screen origin (-195,-450); not independent measurements."
  },
  "appearance": {
    "sourceKind": "observed",
    "nodes": {
      "2:3878": {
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
    }
  },
  "copy": {
    "2:3878": "A little closer\nto the earth."
  },
  "resourceRefs": [],
  "accessibility": {
    "sourceKind": "proposed",
    "recommendation": "Read meaningful text in visual order; heading trait for headline; avoid duplicate container focus.",
    "unknown": "Accessibility labels, traits, identifiers, Dynamic Type and contrast compliance are not exported."
  }
}
```

### welcome.description — Description

Source nodes: 2:3879. Role: text. Interactive: False.

```json
{
  "layout": {
    "sourceKind": "observed",
    "nodes": {
      "2:3879": {
        "box": {
          "x": -167,
          "y": 215,
          "w": 334,
          "h": 44
        }
      }
    },
    "derivedScreenRelativeBoxes": {
      "2:3879": {
        "x": 28,
        "y": 665,
        "w": 334,
        "h": 44
      }
    },
    "derivation": "Derived coordinates subtract screen origin (-195,-450); not independent measurements."
  },
  "appearance": {
    "sourceKind": "observed",
    "nodes": {
      "2:3879": {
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
    }
  },
  "copy": {
    "2:3879": "Seasonal produce, honest growers, and a fresh start for your everyday."
  },
  "resourceRefs": [],
  "accessibility": {
    "sourceKind": "proposed",
    "recommendation": "Read meaningful text in visual order; heading trait for headline; avoid duplicate container focus.",
    "unknown": "Accessibility labels, traits, identifiers, Dynamic Type and contrast compliance are not exported."
  }
}
```

### welcome.primary — Get started

Source nodes: 2:3880, 2:3881, 2:4531, 2:4532. Role: primary action. Interactive: True.

```json
{
  "layout": {
    "sourceKind": "observed",
    "nodes": {
      "2:3880": {
        "box": {
          "x": -167,
          "y": 281,
          "w": 334,
          "h": 54
        },
        "layout": {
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
        }
      },
      "2:3881": {
        "box": {
          "x": -108,
          "y": 299.5,
          "w": 183,
          "h": 17
        }
      },
      "2:4531": {
        "box": {
          "x": 89,
          "y": 298.5,
          "w": 19,
          "h": 19
        },
        "layout": {
          "mode": "NONE",
          "sizingH": "FIXED",
          "sizingV": "FIXED"
        }
      },
      "2:4532": {
        "box": {
          "x": 92.95770263671875,
          "y": 302.45770263671875,
          "w": 11.084600448608398,
          "h": 11.084600448608398
        }
      }
    },
    "derivedScreenRelativeBoxes": {
      "2:3880": {
        "x": 28,
        "y": 731,
        "w": 334,
        "h": 54
      },
      "2:3881": {
        "x": 87,
        "y": 749.5,
        "w": 183,
        "h": 17
      },
      "2:4531": {
        "x": 284,
        "y": 748.5,
        "w": 19,
        "h": 19
      },
      "2:4532": {
        "x": 287.95770263671875,
        "y": 752.4577026367188,
        "w": 11.084600448608398,
        "h": 11.084600448608398
      }
    },
    "derivation": "Derived coordinates subtract screen origin (-195,-450); not independent measurements."
  },
  "appearance": {
    "sourceKind": "observed",
    "nodes": {
      "2:3880": {
        "fills": [
          {
            "hex": "#faf8f1",
            "opacity": 1
          }
        ],
        "cornerRadius": 12
      },
      "2:3881": {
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
      },
      "2:4531": {},
      "2:4532": {}
    }
  },
  "copy": {
    "2:3881": "Let’s grow something good"
  },
  "resourceRefs": [
    "assets/vector-248.svg"
  ],
  "accessibility": {
    "sourceKind": "proposed",
    "recommendation": "Expose a single button labeled Let’s grow something good; hide arrow from focus.",
    "unknown": "Accessibility labels, traits, identifiers, Dynamic Type and contrast compliance are not exported."
  }
}
```

### welcome.login — Login prompt

Source nodes: 2:3883. Role: text entry action. Interactive: True.

```json
{
  "layout": {
    "sourceKind": "observed",
    "nodes": {
      "2:3883": {
        "box": {
          "x": -167,
          "y": 357,
          "w": 334,
          "h": 15
        }
      }
    },
    "derivedScreenRelativeBoxes": {
      "2:3883": {
        "x": 28,
        "y": 807,
        "w": 334,
        "h": 15
      }
    },
    "derivation": "Derived coordinates subtract screen origin (-195,-450); not independent measurements."
  },
  "appearance": {
    "sourceKind": "observed",
    "nodes": {
      "2:3883": {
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
    }
  },
  "copy": {
    "2:3883": "Already part of the family?  Log in"
  },
  "resourceRefs": [],
  "accessibility": {
    "sourceKind": "proposed",
    "recommendation": "Expose Log in as a separate accessible action; non-action sentence must not activate it. Hit area requires decision.",
    "unknown": "Accessibility labels, traits, identifiers, Dynamic Type and contrast compliance are not exported."
  }
}
```

### welcome.footer — Organic assurance

Source nodes: 2:3884. Role: text. Interactive: False.

```json
{
  "layout": {
    "sourceKind": "observed",
    "nodes": {
      "2:3884": {
        "box": {
          "x": -167,
          "y": 394,
          "w": 334,
          "h": 12
        }
      }
    },
    "derivedScreenRelativeBoxes": {
      "2:3884": {
        "x": 28,
        "y": 844,
        "w": 334,
        "h": 12
      }
    },
    "derivation": "Derived coordinates subtract screen origin (-195,-450); not independent measurements."
  },
  "appearance": {
    "sourceKind": "observed",
    "nodes": {
      "2:3884": {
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
    }
  },
  "copy": {
    "2:3884": "100% ORGANIC  ·  ALWAYS SEASONAL"
  },
  "resourceRefs": [],
  "accessibility": {
    "sourceKind": "proposed",
    "recommendation": "Read meaningful text in visual order; heading trait for headline; avoid duplicate container focus.",
    "unknown": "Accessibility labels, traits, identifiers, Dynamic Type and contrast compliance are not exported."
  }
}
```

### welcome.home — Home indicator

Source nodes: 2:3885, 2:3886. Role: system chrome. Interactive: False.

```json
{
  "layout": {
    "sourceKind": "observed",
    "nodes": {
      "2:3885": {
        "box": {
          "x": -195,
          "y": 420,
          "w": 390,
          "h": 30
        },
        "layout": {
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
        }
      },
      "2:3886": {
        "box": {
          "x": -63,
          "y": 438,
          "w": 126,
          "h": 4
        },
        "layout": {
          "mode": "NONE",
          "sizingH": "FIXED",
          "sizingV": "FIXED"
        }
      }
    },
    "derivedScreenRelativeBoxes": {
      "2:3885": {
        "x": 0,
        "y": 870,
        "w": 390,
        "h": 30
      },
      "2:3886": {
        "x": 132,
        "y": 888,
        "w": 126,
        "h": 4
      }
    },
    "derivation": "Derived coordinates subtract screen origin (-195,-450); not independent measurements."
  },
  "appearance": {
    "sourceKind": "observed",
    "nodes": {
      "2:3885": {},
      "2:3886": {
        "fills": [
          {
            "hex": "#faf8f1",
            "opacity": 1
          }
        ],
        "cornerRadius": 100
      }
    }
  },
  "copy": {},
  "resourceRefs": [],
  "accessibility": {
    "sourceKind": "proposed",
    "recommendation": "Use native system chrome; do not hardcode sample time or battery.",
    "unknown": "Accessibility labels, traits, identifiers, Dynamic Type and contrast compliance are not exported."
  }
}
```

## Acceptance criteria and responsibilities

- **AC-WEL-01 / REQ-WEL-01:** Given the reference viewport, when welcome is rendered, then welcome.screen matches its exported node geometry, appearance and exact copy above. Its resource references remain traceable. Covered by UI-WEL-001; primary details also UI-WEL-002.
- **AC-WEL-02 / REQ-WEL-02:** Given the reference viewport, when welcome is rendered, then welcome.hero matches its exported node geometry, appearance and exact copy above. Its resource references remain traceable. Covered by UI-WEL-001; primary details also UI-WEL-002.
- **AC-WEL-03 / REQ-WEL-03:** Given the reference viewport, when welcome is rendered, then welcome.scrim matches its exported node geometry, appearance and exact copy above. Its resource references remain traceable. Covered by UI-WEL-001; primary details also UI-WEL-002.
- **AC-WEL-04 / REQ-WEL-04:** Given the reference viewport, when welcome is rendered, then welcome.status matches its exported node geometry, appearance and exact copy above. Its resource references remain traceable. Covered by UI-WEL-001; primary details also UI-WEL-002.
- **AC-WEL-05 / REQ-WEL-05:** Given the reference viewport, when welcome is rendered, then welcome.content matches its exported node geometry, appearance and exact copy above. Its resource references remain traceable. Covered by UI-WEL-001; primary details also UI-WEL-002.
- **AC-WEL-06 / REQ-WEL-06:** Given the reference viewport, when welcome is rendered, then welcome.brand-group matches its exported node geometry, appearance and exact copy above. Its resource references remain traceable. Covered by UI-WEL-001; primary details also UI-WEL-002.
- **AC-WEL-07 / REQ-WEL-07:** Given the reference viewport, when welcome is rendered, then welcome.brand-icon matches its exported node geometry, appearance and exact copy above. Its resource references remain traceable. Covered by UI-WEL-001; primary details also UI-WEL-002.
- **AC-WEL-08 / REQ-WEL-08:** Given the reference viewport, when welcome is rendered, then welcome.wordmark matches its exported node geometry, appearance and exact copy above. Its resource references remain traceable. Covered by UI-WEL-001; primary details also UI-WEL-002.
- **AC-WEL-09 / REQ-WEL-09:** Given the reference viewport, when welcome is rendered, then welcome.tagline matches its exported node geometry, appearance and exact copy above. Its resource references remain traceable. Covered by UI-WEL-001; primary details also UI-WEL-002.
- **AC-WEL-10 / REQ-WEL-10:** Given the reference viewport, when welcome is rendered, then welcome.message matches its exported node geometry, appearance and exact copy above. Its resource references remain traceable. Covered by UI-WEL-001; primary details also UI-WEL-002.
- **AC-WEL-11 / REQ-WEL-11:** Given the reference viewport, when welcome is rendered, then welcome.badge matches its exported node geometry, appearance and exact copy above. Its resource references remain traceable. Covered by UI-WEL-001; primary details also UI-WEL-002.
- **AC-WEL-12 / REQ-WEL-12:** Given the reference viewport, when welcome is rendered, then welcome.headline matches its exported node geometry, appearance and exact copy above. Its resource references remain traceable. Covered by UI-WEL-001; primary details also UI-WEL-002.
- **AC-WEL-13 / REQ-WEL-13:** Given the reference viewport, when welcome is rendered, then welcome.description matches its exported node geometry, appearance and exact copy above. Its resource references remain traceable. Covered by UI-WEL-001; primary details also UI-WEL-002.
- **AC-WEL-14 / REQ-WEL-14:** Given the reference viewport, when welcome is rendered, then welcome.primary matches its exported node geometry, appearance and exact copy above. Its resource references remain traceable. Covered by UI-WEL-001; primary details also UI-WEL-002.
- **AC-WEL-15 / REQ-WEL-15:** Given the reference viewport, when welcome is rendered, then welcome.login matches its exported node geometry, appearance and exact copy above. Its resource references remain traceable. Covered by UI-WEL-001; primary details also UI-WEL-002.
- **AC-WEL-16 / REQ-WEL-16:** Given the reference viewport, when welcome is rendered, then welcome.footer matches its exported node geometry, appearance and exact copy above. Its resource references remain traceable. Covered by UI-WEL-001; primary details also UI-WEL-002.
- **AC-WEL-17 / REQ-WEL-17:** Given the reference viewport, when welcome is rendered, then welcome.home matches its exported node geometry, appearance and exact copy above. Its resource references remain traceable. Covered by UI-WEL-001; primary details also UI-WEL-002.

- **Proposed AC-WEL-18:** Given approved accessibility/device rules, meaningful copy is readable, controls expose meaningful traits, and supported sizes have no clipping or system-chrome overlap. UI-WEL-004/005 are proposed verification oracles.
- **Unknown AC-WEL-19:** Both entry actions retain explicit unresolved destinations until a sourced decision selects routes, guards, lifecycle and back behavior. UT-WEL-002 checks the draft evidence boundary; runtime routing is not approved.

## Flow evidence

[
  {
    "trigger": "Tap primary CTA “Let’s grow something good” (2:3880)",
    "destination": "unknown",
    "sourceKind": "unknown",
    "sourceEvidence": [
      "design.json node 2:3880 establishes control appearance only; no prototype connection or user routing decision supplied."
    ],
    "guard": "unknown",
    "backBehavior": "unknown"
  },
  {
    "trigger": "Activate “Log in” in login prompt (2:3883)",
    "destination": "unknown",
    "sourceKind": "unknown",
    "sourceEvidence": [
      "design.json node 2:3883 and screenshot show login affordance; text substring hit region and navigation not exported."
    ],
    "guard": "unknown",
    "backBehavior": "unknown"
  }
]

## Decisions needed

- What destination, prerequisites, dismissal/back policy and duplicate-action policy apply to each entry action?
- Is only “Log in” tappable, and how should its accessible 44pt hit target avoid activating the surrounding prompt?
- What is the approved hero crop/content mode and exact scrim gradient, opacity and blend mode? Can the referenced 2x/3x PNGs and SVGs be supplied?
- Which iPhones, safe areas, orientations, Dynamic Type sizes and Display Zoom modes are supported, and what reflow/scroll rules apply?
- Which locales and themes are required? No alternative design references are supplied.
- What are the font registration/licensing and accessibility label/trait/contrast requirements?
- Does entry require networking, authentication gating or persistent state? What loading, cancellation, failure, retry and lifecycle rules apply? No API contract is supplied.
- Is this the app launch destination? The frame name Splash does not establish launch precedence.

## Implementation notes, dependencies and exclusions

Use separate background/scrim, brand header, message/action and native chrome responsibilities, with parent-owned action callbacks as a proposal. Do not derive backend behavior from button text. Dependency: obtain source image/SVG files, font registration/licensing, scrim tokens and approved platform/responsive/accessibility contracts. Branch mapping and actual Jira provider issue/subtask types await project context.

API impact: none evidenced; no endpoints are supplied. Data impact: no user fields or persistence evidenced. Security impact: no credential collection evidenced on this screen; authentication security is out of this draft. Environment impact: no services/secrets/config changes evidenced; device/font/assets setup remains a dependency. Analytics, registration/login implementation, app launch gating, backend, expanded locales/themes and remote ticket creation are excluded.

## Unit and UI test specifications

These cases are authored specifications. No case has been executed; observed means the oracle is sourced from design, not a runtime pass. Proposed runtime assertions are recommendations subject to the explicit dependencies in their preconditions.

### UT-WEL-001 — Exact static copy and source mapping

Behavior source: observed. Categories: initial-state. Components: welcome.wordmark, welcome.tagline, welcome.badge, welcome.headline, welcome.description, welcome.primary, welcome.login, welcome.footer.

Preconditions: Load supplied design fixture.

Steps:
1. Build the presentation specification from node 2:3859.
2. Read all text entries and node IDs.

Expected results:
- All text matches component copy including headline newline, curly apostrophe, two spaces before Log in, and two spaces surrounding ·.
- Each source node ID remains unchanged; coordinates derived from origin are labeled derived.

### UT-WEL-002 — No fabricated destination

Behavior source: unknown. Categories: navigation. Components: welcome.primary, welcome.login.

Preconditions: No routing decisions or prototype connections supplied.

Steps:
1. Read both entry action flow records.

Expected results:
- Exactly two observed entry affordances have flow records.
- Both destinations, guards and back policies remain unknown; onboarding/login/home routes and analytics are not asserted as approved.

### UT-WEL-003 — primary single and repeated action dispatch

Behavior source: proposed. Categories: navigation, rapid-tap. Components: welcome.primary.

Preconditions: Proposed oracle pending action/coordinator and repeat-action approval; inject spy, transition initially idle.

Steps:
1. Activate action once.
2. While transition is pending, activate same action 10 times within 100ms.

Expected results:
- Proposed: spy records exactly one action-specific intent and at most one pending transition; no destination is named until approved.
- Proposed: repeated actions while pending create zero additional transitions.

### UT-WEL-004 — login single and repeated action dispatch

Behavior source: proposed. Categories: navigation, rapid-tap. Components: welcome.login.

Preconditions: Proposed oracle pending action/coordinator and repeat-action approval; inject spy, transition initially idle.

Steps:
1. Activate action once.
2. While transition is pending, activate same action 10 times within 100ms.

Expected results:
- Proposed: spy records exactly one action-specific intent and at most one pending transition; no destination is named until approved.
- Proposed: repeated actions while pending create zero additional transitions.

### UT-WEL-005 — Cross-action race

Behavior source: proposed. Categories: rapid-tap. Components: welcome.primary, welcome.login.

Preconditions: Proposed transition exclusion contract pending; injected spy with unresolved destination.

Steps:
1. Activate primary, then login while first transition is pending.

Expected results:
- Proposed: total pending transitions = 1; second action is rejected without changing first intent.

### UT-WEL-006 — Cancellation and failure recover entry state

Behavior source: proposed. Categories: errors, lifecycle. Components: welcome.primary, welcome.login.

Preconditions: Proposed asynchronous transition model pending; spy can fail/cancel.

Steps:
1. Dispatch primary; return cancellation.
2. Dispatch login; return failure.
3. Retry the failed action once.

Expected results:
- Proposed: after cancellation and failure, pending count = 0 and both actions enabled.
- Proposed: failed action produces zero successful destination commits; retry emits exactly one new intent.
- Error copy/visibility remain unknown pending contract.

### UT-WEL-007 — Return and reappearance

Behavior source: proposed. Categories: lifecycle. Components: welcome.screen, welcome.primary, welcome.login.

Preconditions: Lifecycle/back policy unresolved; proposed state model.

Steps:
1. Present, leave, and restore welcome twice.

Expected results:
- Proposed: visible copy remains identical, pending count = 0, no automatic navigation intent occurs during restoration.
- No analytics events are required or invented.

### UI-WEL-001 — Complete reference rendering

Behavior source: observed. Categories: presence, visual. Components: welcome.screen, welcome.hero, welcome.scrim, welcome.status, welcome.content, welcome.brand-group, welcome.brand-icon, welcome.wordmark, welcome.tagline, welcome.message, welcome.badge, welcome.headline, welcome.description, welcome.primary, welcome.login, welcome.footer, welcome.home.

Preconditions: Render welcome directly in test host at 390x900, reference locale/text size; not an app launch assertion.

Steps:
1. Capture screenshot.
2. Compare each major region to source screenshot and node data.

Expected results:
- Canvas and photograph span 390x900; dark green lower scrim remains visible.
- Brand at relative y76, message at y511, CTA at (28,731) size334x54 radius12, footer at y844, home handle at (132,888) size126x4.
- Status region occupies y0–50; welcome region y50–870; home region y870–900.
- Every component listed in specification is present; branding, overline, two-line headline, description, both actions and footer match exact copy and exported fonts/colors.
- Gradient exact token equality cannot be asserted because tokens are absent.

### UI-WEL-002 — Primary anatomy and geometry

Behavior source: observed. Categories: visual, presence. Components: welcome.primary.

Preconditions: Reference viewport rendered directly.

Steps:
1. Inspect CTA label, arrow, bounds and fill.

Expected results:
- CTA cream #faf8f1, text #315d3d Inter14 weight600; 334x54 with radius12.
- Arrow frame19x19 uses vector-248.svg; centered horizontal arrangement gap14.

### UI-WEL-003 — Negative hit regions

Behavior source: proposed. Categories: navigation. Components: welcome.hero, welcome.headline, welcome.footer, welcome.login.

Preconditions: Proposed hit-region policy pending; intent counter reset to zero.

Steps:
1. Tap headline center, footer center, photograph at (195,300), and non-action login sentence.
2. Tap Log in action center once.

Expected results:
- Proposed: first four taps leave intent count0 and welcome visible.
- Proposed: Log in produces exactly one action intent; its destination remains unknown.

### UI-WEL-004 — Accessible action and reading order

Behavior source: proposed. Categories: accessibility. Components: welcome.hero, welcome.scrim, welcome.brand-icon, welcome.wordmark, welcome.tagline, welcome.badge, welcome.headline, welcome.description, welcome.primary, welcome.login, welcome.footer.

Preconditions: VoiceOver enabled; proposed accessibility contract pending.

Steps:
1. Traverse meaningful elements in visual order.
2. Activate each entry action once in isolated runs.

Expected results:
- Proposed: brand, tagline, badge, headline, description, primary, login and footer occur in that order with no decorative photograph/icon/arrow stops.
- Proposed: both entry actions have button traits and meaningful labels; primary label exactly Let’s grow something good and login label Log in.
- Proposed: each activation dispatches one corresponding intent, with no asserted destination.

### UI-WEL-005 — Compact/large safe areas and text size

Behavior source: proposed. Categories: responsive, accessibility. Components: welcome.screen, welcome.hero, welcome.scrim, welcome.status, welcome.content, welcome.brand-group, welcome.brand-icon, welcome.wordmark, welcome.tagline, welcome.message, welcome.badge, welcome.headline, welcome.description, welcome.primary, welcome.login, welcome.footer, welcome.home.

Preconditions: Device matrix not approved; proposed test data 320x568 and430x932, standard and largest accessibility text sizes.

Steps:
1. Render each size/text combination.
2. Inspect clipping, safe area separation, scroll access and hit targets.

Expected results:
- Proposed: zero text/control overlaps or truncations; both actions reachable with at least44x44pt targets.
- Proposed: meaningful foreground does not overlap system chrome; hero covers viewport without empty strips.
- Reflow/scroll decisions and exact adaptive positions require approval; only390x900 is an observed geometry oracle.

### UI-WEL-006 — Tap repetition at UI level

Behavior source: proposed. Categories: navigation, rapid-tap. Components: welcome.primary, welcome.login.

Preconditions: Proposed duplicate-action policy pending; transition spy remains pending.

Steps:
1. Tap primary10 times in100ms; reset host.
2. Tap Log in10 times in100ms.

Expected results:
- Proposed: each isolated run produces one pending transition and zero duplicate destination presentations; destinations remain unknown.

### UI-WEL-007 — Back, cancel and failure recovery

Behavior source: proposed. Categories: navigation, errors, lifecycle. Components: welcome.screen, welcome.primary, welcome.login.

Preconditions: Destinations/back/error contracts unknown; proposed spy-based host.

Steps:
1. Trigger action and simulate cancel.
2. Trigger action and simulate transition error.
3. After route selection is approved, navigate and exercise agreed back action.

Expected results:
- Proposed: cancel/error retain welcome with both controls usable; one retry generates one intent.
- Proposed: return shows original copy, no stale loading indicator and zero automatic transition.
- Actual destination, back mechanism and error text cannot be tested until selected.

## Definition of done and verification limits

All source components and acceptance criteria retain node/component/test traceability; supplied assets and fonts are verified; unresolved routes and responsive/accessibility contracts are decided before implementation approval; story/test payloads are reviewed before any Jira write. Actual app screenshots must match device, locale, theme and text size and undergo approved visual comparison plus component review. Unit/UI execution reports must contain real test IDs/results. No tolerance or passing metrics can be invented.

- Offline supplied tree and screenshot inspected; no authenticated Figma/Jira calls performed.
- Referenced resource files not included in supplied task folder; their paths are preserved but binaries, variants and licensing were not verified.
- No application, simulator capture or execution receipts supplied; tests are specifications, not executed results.
- No workflow run or scoped manifest supplied; no phase status, shared state or approvals modified.
- No app source changes or remote writes performed.
