# Draft Jira story: Heirloom tomato product details

**Story:** As a shopper, I can inspect the illustrated product information and choose a pack and quantity before using the visible purchase controls. Runtime destinations and commerce behavior require decisions before implementation.

**Status:** Offline draft for review; no Jira issue created and no behavior approval inferred.

## Scope and source

Source node `2:4311`, Page 1. Exported root is 390 × 1181 at (745,650), background #faf8f1, vertical fixed-width/hug-height layout. Screenshot was inspected directly. Relative coordinates below subtract the source origin and are derived. All source node geometry, typography, exact copy and resource paths are retained in result.json. Grouped components follow visual information/control boundaries; parent containers retain only their own node to avoid suggesting that grouped descendants are interactive.

Status 50 high; navigation 58 high; product content 941 high with top 12, horizontal 24, bottom 24 padding and 22 spacing; purchase region 102 high; home region 30 high. Footer sticky behavior is unknown. Gallery hero is 342 × 275 at (24,120), radius 12; organic badge sits 14 from top/left. Root-safe-area adaptation is unapproved.

Screenshot agrees with the overall reference anatomy, green/cream palette, serif headings, tomato photo, badge, initial 500 g selection, quantity 1 and two purchase controls. This is reference inspection, not an actual-app fidelity pass.

## Component responsibilities

### screen — Screen canvas

Nodes: 2:4311. Role: container. Derived frame: (0, 0), 390 × 1181. Interactive affordance: False. Exported auto-layout: `{"mode": "VERTICAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FIXED", "sizingV": "HUG"}`.

Appearance: `[{"nodeId": "2:4311", "fills": [{"hex": "#faf8f1", "opacity": 1}]}]`.

Resources: No asset reference on these nodes..

Accessibility proposal: Expose readable content in visual reading order; decorative icons hidden when paired with text.

### status — System status

Nodes: 2:4312, 2:4313, 2:4314, 2:4777, 2:4778, 2:4780, 2:4781, 2:4783, 2:4784. Role: system. Derived frame: (0, 0), 390 × 50. Interactive affordance: False. Exported auto-layout: `{"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 24, "b": 0, "l": 24}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}`.

Appearance: `[{"nodeId": "2:4312"}, {"nodeId": "2:4313", "font": {"family": "Inter", "style": "Semi Bold", "size": 14, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"nodeId": "2:4314"}, {"nodeId": "2:4777"}, {"nodeId": "2:4778"}, {"nodeId": "2:4780"}, {"nodeId": "2:4781"}, {"nodeId": "2:4783"}, {"nodeId": "2:4784"}]`.

Copy (`2:4313`): 9:41

Resources: assets/vector.svg, assets/vector-2.svg, assets/vector-4.svg.

Accessibility proposal: Expose readable content in visual reading order; decorative icons hidden when paired with text.

### navigation — Navigation bar

Nodes: 2:4318. Role: container. Derived frame: (0, 50), 390 × 58. Interactive affordance: False. Exported auto-layout: `{"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 24, "b": 0, "l": 24}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}`.

Appearance: `[{"nodeId": "2:4318"}]`.

Resources: No asset reference on these nodes..

Accessibility proposal: Expose readable content in visual reading order; decorative icons hidden when paired with text.

### back — Back action

Nodes: 2:4319, 2:4786, 2:4787. Role: button. Derived frame: (24, 60), 38 × 38. Interactive affordance: True. Exported auto-layout: `{"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FIXED", "sizingV": "FIXED"}`.

Appearance: `[{"nodeId": "2:4319", "fills": [{"hex": "#ffffff", "opacity": 1}], "strokes": [{"hex": "#e1e4d8", "opacity": 1}], "strokeWeight": 1, "cornerRadius": 100}, {"nodeId": "2:4786"}, {"nodeId": "2:4787"}]`.

Resources: assets/vector-54.svg.

Accessibility proposal: Expose as separately focusable control with descriptive label, state/value when relevant and minimum 44×44 pt hit region without overlap; all proposals await review.

### nav-title — Page title

Nodes: 2:4321. Role: text. Derived frame: (131.5, 70), 143 × 18. Interactive affordance: False. Exported auto-layout: `{}`.

Appearance: `[{"nodeId": "2:4321", "font": {"family": "Inter", "style": "Semi Bold", "size": 15, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}]`.

Copy (`2:4321`): Fresh from the farm

Resources: No asset reference on these nodes..

Accessibility proposal: Expose readable content in visual reading order; decorative icons hidden when paired with text.

### favorite — Favorite heart

Nodes: 2:4789, 2:4790. Role: button affordance. Derived frame: (344, 68), 22 × 22. Interactive affordance: True. Exported auto-layout: `{"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}`.

Appearance: `[{"nodeId": "2:4789"}, {"nodeId": "2:4790"}]`.

Resources: assets/vector-56.svg.

Accessibility proposal: Expose as separately focusable control with descriptive label, state/value when relevant and minimum 44×44 pt hit region without overlap; all proposals await review.

### content — Product content stack

Nodes: 2:4323. Role: container. Derived frame: (0, 108), 390 × 941. Interactive affordance: False. Exported auto-layout: `{"mode": "VERTICAL", "itemSpacing": 22, "padding": {"t": 12, "r": 24, "b": 24, "l": 24}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}`.

Appearance: `[{"nodeId": "2:4323"}]`.

Resources: No asset reference on these nodes..

Accessibility proposal: Expose readable content in visual reading order; decorative icons hidden when paired with text.

### gallery — Gallery geometry

Nodes: 2:4324. Role: container. Derived frame: (24, 120), 342 × 292. Interactive affordance: False. Exported auto-layout: `{"mode": "VERTICAL", "itemSpacing": 12, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}`.

Appearance: `[{"nodeId": "2:4324"}]`.

Resources: No asset reference on these nodes..

Accessibility proposal: Expose readable content in visual reading order; decorative icons hidden when paired with text.

### hero-container — Product hero overlay container

Nodes: 2:4325. Role: container. Derived frame: (24, 120), 342 × 275. Interactive affordance: False. Exported auto-layout: `{"mode": "VERTICAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}`.

Appearance: `[{"nodeId": "2:4325"}]`.

Resources: No asset reference on these nodes..

Accessibility proposal: Expose readable content in visual reading order; decorative icons hidden when paired with text.

### hero — Product photograph

Nodes: 2:4326. Role: image. Derived frame: (24, 120), 342 × 275. Interactive affordance: False. Exported auto-layout: `{"mode": "NONE", "sizingH": "FILL", "sizingV": "FIXED"}`.

Appearance: `[{"nodeId": "2:4326", "cornerRadius": 12}]`.

Resources: assets/product-photograph-6@2x.png, assets/product-photograph-6@3x.png.

Accessibility proposal: Expose readable content in visual reading order; decorative icons hidden when paired with text.

### organic — Organic badge

Nodes: 2:4327, 2:4792, 2:4793, 2:4329. Role: badge. Derived frame: (38, 134), 120 × 27. Interactive affordance: False. Exported auto-layout: `{"mode": "HORIZONTAL", "itemSpacing": 5, "padding": {"t": 7, "r": 10, "b": 7, "l": 10}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "HUG"}`.

Appearance: `[{"nodeId": "2:4327", "fills": [{"hex": "#faf8f1", "opacity": 1}], "cornerRadius": 100}, {"nodeId": "2:4792"}, {"nodeId": "2:4793"}, {"nodeId": "2:4329", "font": {"family": "Inter", "style": "Semi Bold", "size": 10, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}]`.

Copy (`2:4329`): Certified organic

Resources: assets/vector-58.svg.

Accessibility proposal: Expose readable content in visual reading order; decorative icons hidden when paired with text.

### pagination — Gallery pagination

Nodes: 2:4330, 2:4331, 2:4332, 2:4333. Role: indicator. Derived frame: (24, 407), 342 × 5. Interactive affordance: True. Exported auto-layout: `{"mode": "HORIZONTAL", "itemSpacing": 5, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}`.

Appearance: `[{"nodeId": "2:4330"}, {"nodeId": "2:4331", "fills": [{"hex": "#315d3d", "opacity": 1}], "cornerRadius": 100}, {"nodeId": "2:4332", "fills": [{"hex": "#e1e4d8", "opacity": 1}]}, {"nodeId": "2:4333", "fills": [{"hex": "#e1e4d8", "opacity": 1}]}]`.

Resources: No asset reference on these nodes..

Accessibility proposal: If gallery is interactive, announce image 1 of 3 and expose accessible next/previous actions; indicator tap and swipe behavior unknown.

### introduction — Product introduction and rating

Nodes: 2:4334, 2:4335, 2:4336, 2:4337, 2:4338, 2:4339, 2:4795, 2:4796, 2:4341. Role: information. Derived frame: (24, 434), 342 × 85. Interactive affordance: False. Exported auto-layout: `{"mode": "VERTICAL", "itemSpacing": 10, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}`.

Appearance: `[{"nodeId": "2:4334"}, {"nodeId": "2:4335", "font": {"family": "Inter", "style": "Semi Bold", "size": 10, "weight": 600, "lineHeight": "auto", "letterSpacing": 1.600000023841858, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}, {"nodeId": "2:4336", "font": {"family": "Lora", "style": "Regular", "size": 30, "weight": 400, "lineHeight": "auto", "letterSpacing": -1, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"nodeId": "2:4337"}, {"nodeId": "2:4338", "font": {"family": "Inter", "style": "Regular", "size": 12, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}, {"nodeId": "2:4339"}, {"nodeId": "2:4795"}, {"nodeId": "2:4796"}, {"nodeId": "2:4341", "font": {"family": "", "style": "", "size": 11, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}}]`.

Copy (`2:4335`): VEGETABLES · SEASONAL FAVORITE

Copy (`2:4336`): Heirloom tomatoes

Copy (`2:4338`): Willow Creek Farm · California

Copy (`2:4341`): 4.9 (48)

Resources: assets/vector-60.svg.

Accessibility proposal: Expose readable content in visual reading order; decorative icons hidden when paired with text.

### price-row — Price and quantity row

Nodes: 2:4342. Role: container. Derived frame: (24, 541), 342 × 34. Interactive affordance: False. Exported auto-layout: `{"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "SPACE_BETWEEN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "HUG"}`.

Appearance: `[{"nodeId": "2:4342"}]`.

Resources: No asset reference on these nodes..

Accessibility proposal: Expose readable content in visual reading order; decorative icons hidden when paired with text.

### price — Price per pack

Nodes: 2:4343, 2:4344, 2:4345. Role: text. Derived frame: (24, 541), 128 × 34. Interactive affordance: False. Exported auto-layout: `{"mode": "HORIZONTAL", "itemSpacing": 6, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "BASELINE", "sizingH": "HUG", "sizingV": "HUG"}`.

Appearance: `[{"nodeId": "2:4343"}, {"nodeId": "2:4344", "font": {"family": "Inter", "style": "Semi Bold", "size": 28, "weight": 600, "lineHeight": "auto", "letterSpacing": -1, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}, {"nodeId": "2:4345", "font": {"family": "Inter", "style": "Regular", "size": 12, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}]`.

Copy (`2:4344`): $4.50

Copy (`2:4345`): / 500 g

Resources: No asset reference on these nodes..

Accessibility proposal: Expose readable content in visual reading order; decorative icons hidden when paired with text.

### stepper — Quantity stepper

Nodes: 2:4346. Role: container. Derived frame: (285, 541), 81 × 34. Interactive affordance: False. Exported auto-layout: `{"mode": "HORIZONTAL", "itemSpacing": 14, "padding": {"t": 0, "r": 9, "b": 0, "l": 9}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "HUG", "sizingV": "FIXED"}`.

Appearance: `[{"nodeId": "2:4346", "strokes": [{"hex": "#e1e4d8", "opacity": 1}], "strokeWeight": 1, "cornerRadius": 8}]`.

Resources: No asset reference on these nodes..

Accessibility proposal: Expose readable content in visual reading order; decorative icons hidden when paired with text.

### decrement — Decrease quantity

Nodes: 2:4798, 2:4799. Role: button affordance. Derived frame: (294, 551), 14 × 14. Interactive affordance: True. Exported auto-layout: `{"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}`.

Appearance: `[{"nodeId": "2:4798"}, {"nodeId": "2:4799"}]`.

Resources: assets/vector-14.svg.

Accessibility proposal: Expose as separately focusable control with descriptive label, state/value when relevant and minimum 44×44 pt hit region without overlap; all proposals await review.

### quantity — Quantity value

Nodes: 2:4348. Role: text. Derived frame: (322, 550), 7 × 16. Interactive affordance: False. Exported auto-layout: `{}`.

Appearance: `[{"nodeId": "2:4348", "font": {"family": "Inter", "style": "Semi Bold", "size": 13, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}]`.

Copy (`2:4348`): 1

Resources: No asset reference on these nodes..

Accessibility proposal: Expose readable content in visual reading order; decorative icons hidden when paired with text.

### increment — Increase quantity

Nodes: 2:4801, 2:4802. Role: button affordance. Derived frame: (343, 551), 14 × 14. Interactive affordance: True. Exported auto-layout: `{"mode": "NONE", "sizingH": "FIXED", "sizingV": "FIXED"}`.

Appearance: `[{"nodeId": "2:4801"}, {"nodeId": "2:4802"}]`.

Resources: assets/vector-16.svg.

Accessibility proposal: Expose as separately focusable control with descriptive label, state/value when relevant and minimum 44×44 pt hit region without overlap; all proposals await review.

### pack-size — Pack size section

Nodes: 2:4350. Role: container. Derived frame: (24, 597), 342 × 69. Interactive affordance: False. Exported auto-layout: `{"mode": "VERTICAL", "itemSpacing": 10, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}`.

Appearance: `[{"nodeId": "2:4350"}]`.

Resources: No asset reference on these nodes..

Accessibility proposal: Expose readable content in visual reading order; decorative icons hidden when paired with text.

### size-label — Choose your size

Nodes: 2:4351. Role: text. Derived frame: (24, 597), 100 × 15. Interactive affordance: False. Exported auto-layout: `{}`.

Appearance: `[{"nodeId": "2:4351", "font": {"family": "Inter", "style": "Semi Bold", "size": 12, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}]`.

Copy (`2:4351`): Choose your size

Resources: No asset reference on these nodes..

Accessibility proposal: Expose readable content in visual reading order; decorative icons hidden when paired with text.

### sizes — Size option row

Nodes: 2:4352. Role: container. Derived frame: (24, 622), 342 × 44. Interactive affordance: False. Exported auto-layout: `{"mode": "HORIZONTAL", "itemSpacing": 10, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}`.

Appearance: `[{"nodeId": "2:4352"}]`.

Resources: No asset reference on these nodes..

Accessibility proposal: Expose readable content in visual reading order; decorative icons hidden when paired with text.

### size-500 — Selected 500 g pack

Nodes: 2:4353, 2:4354, 2:4804, 2:4805. Role: selection affordance. Derived frame: (24, 622), 166 × 44. Interactive affordance: True. Exported auto-layout: `{"mode": "HORIZONTAL", "itemSpacing": 8, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}`.

Appearance: `[{"nodeId": "2:4353", "fills": [{"hex": "#e9eedf", "opacity": 1}], "strokes": [{"hex": "#315d3d", "opacity": 1}], "strokeWeight": 1, "cornerRadius": 12}, {"nodeId": "2:4354", "font": {"family": "Inter", "style": "Semi Bold", "size": 13, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}, {"nodeId": "2:4804"}, {"nodeId": "2:4805"}]`.

Copy (`2:4354`): 500 g · $4.50

Resources: assets/vector-66.svg.

Accessibility proposal: Expose as separately focusable control with descriptive label, state/value when relevant and minimum 44×44 pt hit region without overlap; all proposals await review.

### size-1000 — 1 kg pack option

Nodes: 2:4356, 2:4357. Role: selection affordance. Derived frame: (200, 622), 166 × 44. Interactive affordance: True. Exported auto-layout: `{"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}`.

Appearance: `[{"nodeId": "2:4356", "strokes": [{"hex": "#e1e4d8", "opacity": 1}], "strokeWeight": 1, "cornerRadius": 12}, {"nodeId": "2:4357", "font": {"family": "Inter", "style": "Regular", "size": 13, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}]`.

Copy (`2:4357`): 1 kg · $9.00

Resources: No asset reference on these nodes..

Accessibility proposal: Expose as separately focusable control with descriptive label, state/value when relevant and minimum 44×44 pt hit region without overlap; all proposals await review.

### nutrition — Nutrition information

Nodes: 2:4358, 2:4359, 2:4360, 2:4361, 2:4362, 2:4363, 2:4364, 2:4365, 2:4366, 2:4367, 2:4368, 2:4369, 2:4370, 2:4371, 2:4372, 2:4373, 2:4374. Role: information card. Derived frame: (24, 688), 342 × 105. Interactive affordance: False. Exported auto-layout: `{"mode": "VERTICAL", "itemSpacing": 16, "padding": {"t": 16, "r": 16, "b": 16, "l": 16}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}`.

Appearance: `[{"nodeId": "2:4358", "fills": [{"hex": "#e9eedf", "opacity": 1}], "cornerRadius": 18}, {"nodeId": "2:4359"}, {"nodeId": "2:4360", "font": {"family": "Inter", "style": "Semi Bold", "size": 13, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"nodeId": "2:4361", "font": {"family": "Inter", "style": "Regular", "size": 10, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}, {"nodeId": "2:4362"}, {"nodeId": "2:4363"}, {"nodeId": "2:4364", "font": {"family": "Inter", "style": "Semi Bold", "size": 20, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}, {"nodeId": "2:4365", "font": {"family": "Inter", "style": "Regular", "size": 10, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}, {"nodeId": "2:4366"}, {"nodeId": "2:4367", "font": {"family": "Inter", "style": "Semi Bold", "size": 20, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}, {"nodeId": "2:4368", "font": {"family": "Inter", "style": "Regular", "size": 10, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}, {"nodeId": "2:4369"}, {"nodeId": "2:4370", "font": {"family": "Inter", "style": "Semi Bold", "size": 20, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}, {"nodeId": "2:4371", "font": {"family": "Inter", "style": "Regular", "size": 10, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}, {"nodeId": "2:4372"}, {"nodeId": "2:4373", "font": {"family": "Inter", "style": "Semi Bold", "size": 20, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}, {"nodeId": "2:4374", "font": {"family": "Inter", "style": "Regular", "size": 10, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}]`.

Copy (`2:4360`): A little goodness in every bite

Copy (`2:4361`): per 100 g

Copy (`2:4364`): 18

Copy (`2:4365`): kcal

Copy (`2:4367`): 0.9 g

Copy (`2:4368`): Protein

Copy (`2:4370`): 3.9 g

Copy (`2:4371`): Carbs

Copy (`2:4373`): 0.2 g

Copy (`2:4374`): Fat

Resources: No asset reference on these nodes..

Accessibility proposal: Expose readable content in visual reading order; decorative icons hidden when paired with text.

### harvest — Harvest description and storage

Nodes: 2:4375, 2:4376, 2:4377, 2:4378, 2:4807, 2:4808, 2:4380. Role: information. Derived frame: (24, 815), 342 × 127. Interactive affordance: False. Exported auto-layout: `{"mode": "VERTICAL", "itemSpacing": 10, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}`.

Appearance: `[{"nodeId": "2:4375"}, {"nodeId": "2:4376", "font": {"family": "Lora", "style": "Regular", "size": 22, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"nodeId": "2:4377", "font": {"family": "Inter", "style": "Regular", "size": 13, "weight": 400, "lineHeight": 21.449999690055847, "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}, {"nodeId": "2:4378"}, {"nodeId": "2:4807"}, {"nodeId": "2:4808"}, {"nodeId": "2:4380", "font": {"family": "Inter", "style": "Regular", "size": 11, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}]`.

Copy (`2:4376`): Sun-ripened. Full of character.

Copy (`2:4377`): Sweet, juicy heirlooms grown in living soil at Willow Creek Farm. Hand-picked at peak ripeness. Lovely in salads, on toast, or just with a pinch of sea salt.

Copy (`2:4380`): Store at room temperature. Enjoy within 5 days.

Resources: assets/vector-68.svg.

Accessibility proposal: Expose readable content in visual reading order; decorative icons hidden when paired with text.

### delivery — Delivery promise

Nodes: 2:4381, 2:4810, 2:4811, 2:4383, 2:4384, 2:4385. Role: information card. Derived frame: (24, 964), 342 × 61. Interactive affordance: False. Exported auto-layout: `{"mode": "HORIZONTAL", "itemSpacing": 12, "padding": {"t": 14, "r": 14, "b": 14, "l": 14}, "primaryAxisAlign": "MIN", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "HUG"}`.

Appearance: `[{"nodeId": "2:4381", "strokes": [{"hex": "#e1e4d8", "opacity": 1}], "strokeWeight": 1, "cornerRadius": 12}, {"nodeId": "2:4810"}, {"nodeId": "2:4811"}, {"nodeId": "2:4383"}, {"nodeId": "2:4384", "font": {"family": "Inter", "style": "Semi Bold", "size": 12, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#263c2d", "opacity": 1}}, {"nodeId": "2:4385", "font": {"family": "Inter", "style": "Regular", "size": 11, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#7a8173", "opacity": 1}}]`.

Copy (`2:4384`): At your door tomorrow, 9 am–12 pm

Copy (`2:4385`): $3.50 delivery · Free on orders $35+

Resources: assets/vector-70.svg.

Accessibility proposal: Expose readable content in visual reading order; decorative icons hidden when paired with text.

### purchase — Purchase action footer

Nodes: 2:4386. Role: container. Derived frame: (0, 1049), 390 × 102. Interactive affordance: False. Exported auto-layout: `{"mode": "VERTICAL", "itemSpacing": 12, "padding": {"t": 18, "r": 24, "b": 8, "l": 24}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}`.

Appearance: `[{"nodeId": "2:4386", "fills": [{"hex": "#ffffff", "opacity": 1}], "strokes": [{"hex": "#e1e4d8", "opacity": 1}]}]`.

Resources: No asset reference on these nodes..

Accessibility proposal: Expose readable content in visual reading order; decorative icons hidden when paired with text.

### action-row — Purchase buttons row

Nodes: 2:4387. Role: container. Derived frame: (24, 1067), 342 × 52. Interactive affordance: False. Exported auto-layout: `{"mode": "HORIZONTAL", "itemSpacing": 12, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "MIN", "counterAxisAlign": "MIN", "sizingH": "FILL", "sizingV": "HUG"}`.

Appearance: `[{"nodeId": "2:4387"}]`.

Resources: No asset reference on these nodes..

Accessibility proposal: Expose readable content in visual reading order; decorative icons hidden when paired with text.

### add-cart — Add to cart

Nodes: 2:4388, 2:4813, 2:4814, 2:4390. Role: button. Derived frame: (24, 1067), 166 × 52. Interactive affordance: True. Exported auto-layout: `{"mode": "HORIZONTAL", "itemSpacing": 9, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}`.

Appearance: `[{"nodeId": "2:4388", "fills": [{"hex": "#faf8f1", "opacity": 1}], "strokes": [{"hex": "#315d3d", "opacity": 1}], "strokeWeight": 1, "cornerRadius": 12}, {"nodeId": "2:4813"}, {"nodeId": "2:4814"}, {"nodeId": "2:4390", "font": {"family": "Inter", "style": "Semi Bold", "size": 14, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#315d3d", "opacity": 1}}]`.

Copy (`2:4390`): Add to cart

Resources: assets/vector-72.svg.

Accessibility proposal: Expose as separately focusable control with descriptive label, state/value when relevant and minimum 44×44 pt hit region without overlap; all proposals await review.

### buy-now — Buy now

Nodes: 2:4391, 2:4392, 2:4816, 2:4817. Role: button. Derived frame: (202, 1067), 164 × 52. Interactive affordance: True. Exported auto-layout: `{"mode": "HORIZONTAL", "itemSpacing": 9, "padding": {"t": 0, "r": 0, "b": 0, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER", "sizingH": "FILL", "sizingV": "FIXED"}`.

Appearance: `[{"nodeId": "2:4391", "fills": [{"hex": "#315d3d", "opacity": 1}], "strokes": [{"hex": "#315d3d", "opacity": 1}], "strokeWeight": 0, "cornerRadius": 12}, {"nodeId": "2:4392", "font": {"family": "Inter", "style": "Semi Bold", "size": 14, "weight": 600, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "LEFT"}, "color": {"hex": "#faf8f1", "opacity": 1}}, {"nodeId": "2:4816"}, {"nodeId": "2:4817"}]`.

Copy (`2:4392`): Buy now

Resources: assets/vector-36.svg.

Accessibility proposal: Expose as separately focusable control with descriptive label, state/value when relevant and minimum 44×44 pt hit region without overlap; all proposals await review.

### total — Purchase summary

Nodes: 2:4394. Role: text. Derived frame: (24, 1131), 342 × 12. Interactive affordance: False. Exported auto-layout: `{}`.

Appearance: `[{"nodeId": "2:4394", "font": {"family": "Inter", "style": "Regular", "size": 10, "weight": 400, "lineHeight": "auto", "letterSpacing": 0, "textCase": "ORIGINAL", "textDecoration": "NONE", "align": "CENTER"}, "color": {"hex": "#7a8173", "opacity": 1}}]`.

Copy (`2:4394`): 1 pack · 500 g · $4.50

Resources: No asset reference on these nodes..

Accessibility proposal: Expose readable content in visual reading order; decorative icons hidden when paired with text.

### home — Home indicator

Nodes: 2:4395, 2:4396. Role: system. Derived frame: (0, 1151), 390 × 30. Interactive affordance: False. Exported auto-layout: `{"mode": "HORIZONTAL", "itemSpacing": 0, "padding": {"t": 0, "r": 0, "b": 8, "l": 0}, "primaryAxisAlign": "CENTER", "counterAxisAlign": "MAX", "sizingH": "FILL", "sizingV": "FIXED"}`.

Appearance: `[{"nodeId": "2:4395"}, {"nodeId": "2:4396", "fills": [{"hex": "#263c2d", "opacity": 1}], "cornerRadius": 100}]`.

Resources: No asset reference on these nodes..

Accessibility proposal: Expose readable content in visual reading order; decorative icons hidden when paired with text.

## Interaction provenance

Every visible action is represented below with unknown destination. Pagination is conservatively tracked as a possible interaction; whether dots or hero accept taps/swipes is unknown. Rating/farm and informational cards have no evidenced interaction.

- Activate Back action (2:4319) → **unknown**. No supplied prototype or user routing contract.
- Activate Favorite heart (2:4789) → **unknown**. No supplied prototype or user routing contract.
- Activate Gallery pagination (2:4330) → **unknown**. No supplied prototype or user routing contract.
- Activate Decrease quantity (2:4798) → **unknown**. No supplied prototype or user routing contract.
- Activate Increase quantity (2:4801) → **unknown**. No supplied prototype or user routing contract.
- Activate Selected 500 g pack (2:4353) → **unknown**. No supplied prototype or user routing contract.
- Activate 1 kg pack option (2:4356) → **unknown**. No supplied prototype or user routing contract.
- Activate Add to cart (2:4388) → **unknown**. No supplied prototype or user routing contract.
- Activate Buy now (2:4391) → **unknown**. No supplied prototype or user routing contract.

## Acceptance criteria

- Given the supplied product fixture, when rendered in the reference state, then all specified regions, exact strings, assets and exported styling appear with source node traceability (PD-AC01; all components).
- Given the initial reference state, when inspecting selection and totals, then 500 g is visibly selected, quantity is 1 and the summary is “1 pack · 500 g · $4.50” (PD-AC02; size-500, size-1000, quantity, price, total).
- Given no navigation/API contract, when preparing the implementation plan, then destinations, success/error states and guards stay unresolved; no checkout/payment/analytics behavior is inferred (PD-AC03; interactive components).
- Proposed: Given approved accessibility/device rules, when using VoiceOver or larger text, then all information and controls remain readable/reachable with distinct accessible actions and safe-area treatment (PD-AC04; all components; approval dependency).

## Dependencies, exclusions and impacts

Dependencies: actual photo/vector assets and licensed fonts; rating font correction; product and purchase data contracts; navigation, quantity/selection and accessibility/device decisions. Shared MVVM/resource implementation is a recommendation from the skill, not an existing app finding. Proposed branch name `feature/product-details` requires actual repository/story mapping. Story points and provider issue types are unset.

Excluded: new analytics, checkout/payment implementation, authentication, additional screens, unprovided locale/theme designs and remote writes. API impact: unresolved, because cart/buy/favorite data behavior is absent. Data impact: unresolved for inventory, favorites and cart persistence; observed fixture display only is specified. Security impact: no new security behavior approved; future authenticated commerce requires a separate contract. Environment impact: no environment change in this offline draft; actual iOS execution environment is not supplied.

Definition of done: approve unresolved runtime scope; retain source-to-component-to-criterion-to-case links; implement approved contracts/resources; execute unit/UI cases on supported devices; capture actual app in matched reference state and run measured comparison with approved tolerances; resolve discrepancies; create/read back Jira story and test subtasks only under later authorization. A JSON or draft review does not meet runtime completion.

## Open questions

1. What destination and fallback should Back use for normal entry and direct/deep-link entry?
2. Does the heart toggle a saved favorite, require login, or navigate? What persistence and error/cancellation behavior applies?
3. Is the gallery swipeable or tappable? Supply the other two images, selected-index rules and image accessibility descriptions.
4. What quantity minimum, maximum, inventory cap and out-of-stock behavior apply? Should size changes preserve quantity?
5. Does selecting 1 kg update headline price, unit and footer total? Confirm rounding, currency/locale and stock rules.
6. What are Add to cart and Buy now destinations, API requests/responses, loading, success, failure, cancellation and repeat-tap policies?
7. Are rating/farm text interactive? No such route is evidenced.
8. Is the purchase footer pinned, and which region scrolls on shorter devices? Confirm supported sizes, safe areas, Dynamic Type, language and theme scope.
9. Supply the missing rating font family/style/weight, icon color metadata and actual image/vector resources; confirm image crop/content mode and font licensing.
10. Is delivery copy dynamic by address/time zone/date, and what delivery eligibility and threshold calculation apply?
11. Confirm accessibility labels/traits/focus order and expanded hit targets for the 38×38 back, 22×22 heart and 14×14 stepper icons.
12. What product data source, offline/cache, loading/empty/error states and lifecycle restoration policies are approved?

## Unit test subtasks

All cases are specifications, not executed results. Observed cases assert reference rendering/data; proposed cases require their listed decisions. Unknown cases document a current blocker.

### PD-U01 — Reference fixture mapping

Behavior source: **observed**. Components: quantity, size-500, size-1000, price, total, nutrition. Categories: initial-state.

Preconditions: Use only supplied node-tree fixture.

Steps:
1. Load reference product fixture and map visible strings/selected styling.

Expected assertions:
- Quantity is 1; selected option is 500 g · $4.50; other option is 1 kg · $9.00.
- Price is $4.50 / 500 g; footer is exactly 1 pack · 500 g · $4.50; nutrition pairs remain 18 kcal, 0.9 g Protein, 3.9 g Carbs, 0.2 g Fat.

### PD-U02 — Unresolved route provenance

Behavior source: **unknown**. Components: back, favorite, pagination, decrement, increment, size-500, size-1000, add-cart, buy-now. Categories: navigation.

Preconditions: Analyze export without user decisions or prototype connections.

Steps:
1. Enumerate every interactive component and resolve evidence.

Expected assertions:
- Each interactive component has an unknown-destination flow.
- No checkout, cart, login, farm, review or previous-screen destination is asserted as observed.

### PD-U03 — Quantity and subtotal recommendation

Behavior source: **proposed**. Components: decrement, increment, quantity, size-500, size-1000, total. Categories: validation.

Preconditions: Proposal only: min 1, max 99, preserve quantity on size changes, exact decimal prices; decisions unresolved.

Steps:
1. Start 500 g, quantity 1; decrement once.
2. Increment twice.
3. Select 1 kg; decrement once.
4. Set quantity 99; increment; supply quantity 0 and -1 through model input.

Expected assertions:
- Proposed: first decrement keeps 1 and subtotal $4.50.
- Proposed: two increments give 3, 1500 g and $13.50.
- Proposed: 1 kg keeps 3 and gives 3 kg/$27.00; decrement yields 2 kg/$18.00.
- Proposed: 99 remains 99; invalid 0 and -1 are rejected with no state mutation. Inventory cap may replace 99 after decision.

### PD-U04 — Repeat selection and input sequence

Behavior source: **proposed**. Components: size-500, size-1000, increment, decrement, quantity, total. Categories: rapid-tap.

Preconditions: Proposed quantity policy from PD-U03, not approved.

Steps:
1. Select 500 g five times at quantity 1.
2. Send 10 serialized increment actions then 10 decrement actions.

Expected assertions:
- Proposed: size remains 500 g with one selected option, quantity 1 and $4.50.
- Proposed: quantity follows 1→11→1 with $49.50 at 11 and $4.50 at final 1; no lost actions or duplicate selections.

### PD-U05 — Purchase single-flight, failure and retry

Behavior source: **proposed**. Components: add-cart, quantity, size-500, total. Categories: rapid-tap, errors.

Preconditions: Proposal only: injected fake cart service, no navigation destination chosen.

Steps:
1. Tap Add to cart 5 times while one request is pending for 500 g × 1.
2. Return network error; retry once; return success.

Expected assertions:
- Proposed: exactly 1 request with selected product, 500 g and quantity 1; pending state prevents duplicate requests.
- Proposed: error clears pending, preserves selection and shows actionable failure; retry makes request count 2.
- Proposed: success reports cart update once; route remains unresolved until chosen. No paid-order claim is made.

### PD-U06 — Buy now cancellation and failure

Behavior source: **proposed**. Components: buy-now, size-1000, quantity, total. Categories: errors, lifecycle.

Preconditions: Proposed checkout orchestration; route, order and payment contracts unresolved.

Steps:
1. Activate Buy now once at 1 kg × 2; hold service pending.
2. Cancel pending flow; deliver late success callback.
3. Re-enter and return service failure.

Expected assertions:
- Proposed: one initiation uses 1 kg × 2 and $18.00 item subtotal, excluding unknown fees/tax.
- Proposed: cancellation clears pending and late completion creates no navigation or paid state.
- Proposed: failure preserves selection and permits retry; no successful purchase or destination is inferred.

### PD-U07 — Favorite persistence rollback recommendation

Behavior source: **proposed**. Components: favorite. Categories: rapid-tap, errors, lifecycle.

Preconditions: Proposal only: injected favorites service, initially unsaved.

Steps:
1. Activate heart; delay response; activate again while pending.
2. Return failure; retry and return success; reload product.

Expected assertions:
- Proposed: one pending save request; duplicate tap rejected.
- Proposed: failure restores unsaved state; success yields saved state and exactly one persisted favorite.
- Proposed: reload restores saved state; authentication and route remain undecided.

### PD-U08 — Gallery index boundary recommendation

Behavior source: **proposed**. Components: hero, pagination. Categories: validation.

Preconditions: Proposal only: three supplied images required; not currently available.

Steps:
1. Start index 0; advance 3 times; retreat 3 times.

Expected assertions:
- Proposed non-wrapping oracle: indices 0→1→2→2 and 2→1→0→0.
- Exactly one active indicator; no invalid resource access. This recommendation requires gallery behavior approval.

### PD-U09 — Data loading/error recommendation

Behavior source: **proposed**. Components: content, price, purchase. Categories: errors, lifecycle.

Preconditions: Proposal only: injected product repository; response and caching contracts absent.

Steps:
1. Return pending, then network failure with no cache.
2. Retry with fixture success; simulate screen disposal before callback.

Expected assertions:
- Proposed: pending exposes loading and purchase disabled; failure exposes retry and no fabricated product/pricing.
- Proposed: success maps reference data; disposed screen receives no stale callback mutation. Offline policy requires decision.

## UI test subtasks

All cases are specifications, not executed results. Observed cases assert reference rendering/data; proposed cases require their listed decisions. Unknown cases document a current blocker.

### PD-UI-screen — Render Screen canvas

Behavior source: **observed**. Components: screen. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4311 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-status — Render System status

Behavior source: **observed**. Components: status. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4312, 2:4313, 2:4314, 2:4777, 2:4778, 2:4780, 2:4781, 2:4783, 2:4784 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-navigation — Render Navigation bar

Behavior source: **observed**. Components: navigation. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4318 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-back — Render Back action

Behavior source: **observed**. Components: back. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4319, 2:4786, 2:4787 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-nav-title — Render Page title

Behavior source: **observed**. Components: nav-title. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4321 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-favorite — Render Favorite heart

Behavior source: **observed**. Components: favorite. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4789, 2:4790 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-content — Render Product content stack

Behavior source: **observed**. Components: content. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4323 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-gallery — Render Gallery geometry

Behavior source: **observed**. Components: gallery. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4324 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-hero-container — Render Product hero overlay container

Behavior source: **observed**. Components: hero-container. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4325 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-hero — Render Product photograph

Behavior source: **observed**. Components: hero. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4326 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-organic — Render Organic badge

Behavior source: **observed**. Components: organic. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4327, 2:4792, 2:4793, 2:4329 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-pagination — Render Gallery pagination

Behavior source: **observed**. Components: pagination. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4330, 2:4331, 2:4332, 2:4333 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-introduction — Render Product introduction and rating

Behavior source: **observed**. Components: introduction. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4334, 2:4335, 2:4336, 2:4337, 2:4338, 2:4339, 2:4795, 2:4796, 2:4341 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-price-row — Render Price and quantity row

Behavior source: **observed**. Components: price-row. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4342 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-price — Render Price per pack

Behavior source: **observed**. Components: price. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4343, 2:4344, 2:4345 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-stepper — Render Quantity stepper

Behavior source: **observed**. Components: stepper. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4346 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-decrement — Render Decrease quantity

Behavior source: **observed**. Components: decrement. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4798, 2:4799 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-quantity — Render Quantity value

Behavior source: **observed**. Components: quantity. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4348 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-increment — Render Increase quantity

Behavior source: **observed**. Components: increment. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4801, 2:4802 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-pack-size — Render Pack size section

Behavior source: **observed**. Components: pack-size. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4350 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-size-label — Render Choose your size

Behavior source: **observed**. Components: size-label. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4351 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-sizes — Render Size option row

Behavior source: **observed**. Components: sizes. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4352 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-size-500 — Render Selected 500 g pack

Behavior source: **observed**. Components: size-500. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4353, 2:4354, 2:4804, 2:4805 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-size-1000 — Render 1 kg pack option

Behavior source: **observed**. Components: size-1000. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4356, 2:4357 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-nutrition — Render Nutrition information

Behavior source: **observed**. Components: nutrition. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4358, 2:4359, 2:4360, 2:4361, 2:4362, 2:4363, 2:4364, 2:4365, 2:4366, 2:4367, 2:4368, 2:4369, 2:4370, 2:4371, 2:4372, 2:4373, 2:4374 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-harvest — Render Harvest description and storage

Behavior source: **observed**. Components: harvest. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4375, 2:4376, 2:4377, 2:4378, 2:4807, 2:4808, 2:4380 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-delivery — Render Delivery promise

Behavior source: **observed**. Components: delivery. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4381, 2:4810, 2:4811, 2:4383, 2:4384, 2:4385 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-purchase — Render Purchase action footer

Behavior source: **observed**. Components: purchase. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4386 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-action-row — Render Purchase buttons row

Behavior source: **observed**. Components: action-row. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4387 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-add-cart — Render Add to cart

Behavior source: **observed**. Components: add-cart. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4388, 2:4813, 2:4814, 2:4390 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-buy-now — Render Buy now

Behavior source: **observed**. Components: buy-now. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4391, 2:4392, 2:4816, 2:4817 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-total — Render Purchase summary

Behavior source: **observed**. Components: total. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4394 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-home — Render Home indicator

Behavior source: **observed**. Components: home. Categories: presence, visual.

Preconditions: Reference fixture, English reference styling, 390×1181 reference canvas; actual implementation required for execution.

Steps:
1. Render screen in reference state.
2. Inspect 2:4395, 2:4396 against tree and screenshot.

Expected assertions:
- All exact copy listed for component appears with exported typography and colors where specified.
- Component geometry, corner/stroke treatment and resource identity match exported layout; root-relative positions are derived by origin subtraction.
- Missing metadata/resources are reported, never replaced with a fidelity-pass claim.

### PD-UI-quantity-interaction — Operate quantity and size recommendation

Behavior source: **proposed**. Components: increment, decrement, quantity, size-500, size-1000, price, total. Categories: validation, rapid-tap.

Preconditions: Approved implementation still needed; proposed PD-U03 policy.

Steps:
1. Tap plus twice from 500 g × 1.
2. Select 1 kg, then decrement to 1; tap minus again.
3. Tap selected size 3 times.

Expected assertions:
- Proposed: quantity 3; summary 3 packs · 1.5 kg · $13.50.
- Proposed: 1 kg × 1 shows $9.00 / 1 kg and 1 pack · 1 kg · $9.00; final minus keeps 1.
- Proposed: one selected checkmark only, no quantity change from repeated selection. Exact plural/weight formatting requires copy approval.

### PD-UI-hit — Negative control hit regions

Behavior source: **proposed**. Components: back, favorite, increment, introduction, nutrition, delivery, sizes. Categories: validation.

Preconditions: Proposed expanded hit regions; coordinates below are derived from export.

Steps:
1. Tap category at (50,440), nutrition at (100,750), delivery text at (100,985), gap between sizes at (195,644).
2. Tap back at (43,79), plus at (350,558), heart at (355,79).

Expected assertions:
- Proposed: information and size gap taps cause zero selection changes, requests or navigation.
- Proposed: actual controls dispatch exactly one corresponding action; overlapping expanded targets do not trigger neighbors. Destinations unresolved.

### PD-UI-navigation-unresolved — Resolve navigation without invented destinations

Behavior source: **unknown**. Components: back, add-cart, buy-now. Categories: navigation.

Preconditions: No routing decisions supplied; executable navigation test deferred.

Steps:
1. Activate Back, Add to cart and Buy now after future contract selection.
2. Record selected destination and back/cancel handling in approved contract before execution.

Expected assertions:
- Currently all three destinations remain unknown and this case cannot certify navigation.
- Proposed future oracle: exactly one chosen destination per accepted tap; cancel/back returns to retained pack/quantity without a duplicate cart/order operation. Destination names must come from a future decision.

### PD-UI-service — Pending/error/retry purchase recommendation

Behavior source: **proposed**. Components: add-cart, buy-now, purchase, quantity, total. Categories: rapid-tap, errors, lifecycle.

Preconditions: Injected controllable fake service; proposed single-flight policy.

Steps:
1. Tap Add to cart rapidly 5 times during delay; fail first request.
2. Retry once; return success.
3. Start Buy now; cancel before completion.

Expected assertions:
- Proposed: one request during pending and visible progress; both purchase actions block conflicting work.
- Proposed: error announces failure, retains selected pack/quantity and retry creates exactly one extra request.
- Proposed: cancellation restores usable screen, late success does not route or claim paid order.

### PD-UI-accessibility — VoiceOver and hit-target recommendation

Behavior source: **proposed**. Components: screen, status, navigation, back, nav-title, favorite, content, gallery, hero-container, hero, organic, pagination, introduction, price-row, price, stepper, decrement, quantity, increment, pack-size, size-label, sizes, size-500, size-1000, nutrition, harvest, delivery, purchase, action-row, add-cart, buy-now, total, home. Categories: accessibility.

Preconditions: VoiceOver enabled; proposed labels, traits and expanded targets await review.

Steps:
1. Traverse screen in visual reading order.
2. Focus heart, quantity controls, each size and purchase actions; activate each once.
3. Inspect back/heart/stepper target rectangles.

Expected assertions:
- Proposed: labels identify Back, Save favorite, Decrease quantity, Increase quantity; quantity announces 1 and 500 g announces selected.
- Proposed: nutrition announces each value with label and per 100 g basis; text paired icons are not duplicate focus stops.
- Proposed: controls are at least 44×44 pt with nonoverlapping targets; each activation dispatches one action. Source artwork dimensions remain unchanged.

### PD-UI-responsive — Short viewport and large text recommendation

Behavior source: **proposed**. Components: screen, status, navigation, back, nav-title, favorite, content, gallery, hero-container, hero, organic, pagination, introduction, price-row, price, stepper, decrement, quantity, increment, pack-size, size-label, sizes, size-500, size-1000, nutrition, harvest, delivery, purchase, action-row, add-cart, buy-now, total, home. Categories: responsive, accessibility.

Preconditions: Proposed 320×568 and 390×844 pt devices, default and accessibility XXXL; supported scope unresolved.

Steps:
1. Render each size/text combination; scroll from first content to purchase summary.
2. Inspect safe areas, text wrapping and action reachability.

Expected assertions:
- Proposed: every text/control remains reachable, without horizontal clipping or overlapping actions.
- Proposed: no content or purchase action hidden under status/home safe areas; nutrition and size rows adapt without lost copy.
- Pinned footer versus scrolling footer remains a decision; no claim that export establishes sticky behavior.

## Evidence and execution limits

- Offline supplied export only; screenshot inspected with view_image. No authenticated Figma/Jira calls attempted; none required or authorized for this trial.
- No workflow run/context manifest assigned; no shared state mutations, approvals or phase completion claims.
- No actual app, Xcode simulator/device capture or executed application tests. Visual comparison not run; reference review only.
- Task directory supplies image and JSON; referenced asset files not inspected. Case specifications are unexecuted; proposed behaviors are not approved.

Source hashes:
- `evaluations/tasks/product-details/design.json`: `abeeda6ac6e01c16d121b56797d6fe64fa53648a2ee931ca68d5aeb03efa79df`
- `evaluations/tasks/product-details/design.png`: `64fbcbb479ab3e541f5f2c02a025ae368d7610940635c8a2d370b445c1786981`
