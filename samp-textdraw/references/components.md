# Components & Layout Cheatsheet (1-Page)

## Semantic Tokens (`data/tokens/`)
- **Colors:** `$surface`, `$card`, `$border`, `$accent`, `$accent_text`, `$secondary`, `$text`, `$text_muted`, `$track`, `$success`, `$warning`, `$danger`
- **Space:** `$xs` (4), `$sm` (6), `$md` (8), `$lg` (12), `$xl` (16)
- **`text_style`:** `title`, `subtitle`, `body`, `label`, `caption`, `button`, `stat`

## Layouts & Relative Positioning (0 TDs — Prefer Over Absolute Coords)
- `vstack` / `hstack`: `x, y, w, h, padding, gap, children[], bg_style?, radius?` (children: fixed `w`/`h` or `flex`)
- `grid`: `x, y, w, h, cols, padding, gap, children[]` (`model` auto-fits as 16:9 square)
- `group`: `x, y, scale, children[]` — scales child coords, sizes, `padding`, `gap`, `max_w`, and `letter_x/y`.
- `spacer`: `w` / `h` / `flex`
- **Relative constraints** (target `id` must be declared earlier):
  - `{"in": "card", "align": "left|center|right", "valign": "top|middle|bottom"}` — centers **visible atlas ink** inside parent `padding`.
  - `{"below": "title", "gap": "$sm"}` (also `above`, `right_of`, `left_of`) + `{"align_left": "title"}` (`align_right`, `align_center`).
- **Explicit exceptions:**
  - Overlap: `"allow_overlap": {"with": "<id>", "max": 0.15}` or a list `[{"with": "a", "max": 0.2}, ...]` (blanket `true` is forbidden).
  - Upside-down model: `"allow_flip": true, "note": "<reason>"`.

## Components
| `use` | Font 4/5 Slots | Key Params | Pawn API (`scope: "player"`) |
| --- | --- | --- | --- |
| `panel` | `0` | `x, y, w, h (>=6), color` (`UseBox`) | — |
| `divider` | `1` | `x, y, w, h (1..4+), color` (`LD_SPAC:white`, resolution-exact) | — |
| `rounded_panel` | `6` | `x, y, w, h, radius, color` (opaque `alpha=FF`; compensated `chit` + `white`, seamless at 720p/1080p/1440p) | — |
| `chamfered_panel` | `0` | `x, y, w, h, cut, steps (2..4), color` | — |
| `capsule` | `3` | `x, y, w, h (<=42, w>=1.8h), color` (opaque `alpha=FF`; compensated `chit` + `white`) | — |
| `badge` | `3` | `id, x, y, w, h, label, color, text_color` (opaque `alpha=FF`; ink-centered pill) | `<P>_SetText_<id>` |
| `corner_brackets` | `8` | `x, y, w, h, arm, thickness, color` | — |
| `gradient_panel` | `0` | `x, y, w, h, colors[], steps, direction` | — |
| `button` | `1` (or `0` if `alpha=00`) | `id, label, action, style (accent/secondary/danger), padding?, fit? ("shrink")` (use `color: "#...00"` over `capsule`/`rounded_panel` for clean text-only hover) | `<P>_On_<action>`, `SetText`, `SetColor`, `SetBgColor`, `SetVisible` |
| `text` | `0` | `id, text, text_style, alignment (1/2/3), color, fit? ("shrink"), in?/below?` | `<P>_SetText_<id>` |
| `text_run` | `0` | `id, x, y, text, font, letter_x, letter_y, angle? (<=12°), arc?, spacing?, shadow_offset?` | — |
| `progress_bar` | `0` or `2..3` | `id, value (0..1), fill_color, track_color, border_color?, use_sprite?` (border+track=`global`, fill=`player`) | `<P>_SetBar_<id>(p, Float:r)` |
| `pips` | `N` | `id, x, y, count, active, size, gap, active_color, inactive_color` | — |
| `rivets` | `4` or `6` | `id, x, y, w, h, inset, size, mid_edges?, color` | — |
| `radial_arc` | `N` | `id, segments, dot_size, value, start_deg, end_deg, active_color, inactive_color` | `<P>_SetArc_<id>(p, Float:r)` |
| `segmented_bar` | `0` | `id, segments, gap, value, active_color, inactive_color, sloped` | — |
| `card_row` | `N` | `id, gap, items: [{label, price, model?, action}]` | `<P>_On_<action>` per card |
| `model` | `1` | `id, model, view?, rot[3]?, rot_offset[3]?, zoom?, veh_colors[2]? (0..127), bg_color, square_16_9 (true), allow_flip?` | `SetModel`, `SetModelRot`, `SetColor`, `SetVisible` |
| `sprite` | `1` | `id, sprite ("LIB:TEX"), color, square_16_9` (note: `LD_BEAT:chit` visible circle is `43/64 = 67.2%` of `w×h`) | click if `selectable: 1` |

## Model `view` Presets, `SetPreviewRot` & Animations
- `view`: `iso` (`-15,0,-35`), `iso_right` (`-15,0,35`), `vehicle` (`-15,0,-45`), `skin` (`0,0,-20`), `front` (`0,0,0`), `back` (`0,0,180`), `side_left` (`0,0,-90`), `side_right` (`0,0,90`), `top` (`-75,0,0`). Omit `rot`/`view` to auto-fill from `data/models_index.json` (prefer `verified: "in_game"` entries).
- `zoom` scales camera distance (`< 1.0` = closer/larger, `> 1.0` = farther/smaller; `<= 0` invalid; boats ignore `zoom` in R5). Keep ≥ `16px` margin inside the `256×256` RT (`td.py build` warns and `models --angles` marks `[CLIP]`; increase `zoom` + `w` to fix).
- `veh_colors`: `[col1, col2]` must be in `0..127` (or `-1`); `> 127` causes OOB memory read in GTA:SA.
- `animations[]` (requires `scope: "player"` target): `{"type": "spin", "target": "<id>", "speed_deg": 3.0}`, `"pulse"`, `"fade_in"`.

## Quick Recipes (Zero-Retry Patterns)
- **Rounded/capsule button with clean text-only hover (`0` extra Font 4 slots):**
  `{"use": "capsule", "id": "ok_bg", "scope": "global", "x": 248, "y": 366, "w": 144, "h": 26, "color": "#FA8A0AFF"}` + `{"use": "button", "id": "btn_ok", "scope": "player", "x": 254, "y": 367, "w": 132, "h": 24, "color": "#FA8A0A00", "text_color": "#FFFFFFFF", "label": "OK", "action": "confirm"}`
- **Strikethrough OVER text (same CFont pass — never use `divider` over `text`):**
  `{"use": "text", "id": "old_pr", "scope": "player", "x": 262, "y": 127, "text": "from $277", "font": 1, "letter_x": 0.19, "letter_y": 0.88}` + `{"use": "text", "id": "old_stk", "scope": "player", "x": 270, "y": 127, "text": "-----", "font": 1, "letter_x": 0.22, "letter_y": 0.88, "color": "#F04A1EFF", "allow_overlap": {"with": "old_pr", "max": 1.0}}`
- **Safe 3D model without RT edge clipping:** start with `zoom >= 1.0` (`view: "vehicle"` or `view: "skin"`); if `td.py build` reports RT `< 16px` or `[CLIP]`, increase `zoom` and `w` proportionally.
