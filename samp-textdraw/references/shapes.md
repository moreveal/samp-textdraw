# Shapes & Positioning Rulebook

SA:MP 0.3.7-R5 / open.mp has no vector primitives and no clip masks. Every shape is built from `UseBox`, `LD_SPAC:white`, and `LD_BEAT:chit` on the `640 × 448` virtual canvas.

## 1. 16:9 Aspect Compensation
- Virtual canvas aspect is `640 / 448 = 1.4286`, while 16:9 is `1.7778`.
- Horizontal stretch factor: **`ratio = 1.2444`**.
- **True square / true circle rule:** Setting `w = 40, h = 40` produces a wide rectangle/oval on 16:9. For equal visual sides on 16:9, set **`h = round(w * 1.2444, 1)`** (or `"square_16_9": true` on `sprite` / `model`).

## 2. Shape Reference Table
| Shape | Component | Font 4/5 Slots | Rules & Positioning Notes |
| --- | --- | --- | --- |
| **Rectangle (`h >= 6u`)** | `panel` (`UseBox`) | `0` | Zero sprite slots. Note fixed `±4px` screen padding (shrinks `-1.7u` at 1080p vs 720p); do not use for pixel-tight seams with rounded corners. |
| **Rectangle (`h < 6u`) / exact seam** | `divider` (`LD_SPAC:white`) | `1` | Resolution-exact on 720p / 1080p / 1440p. Mandatory for hairlines, borders, ticks, and highlights thinner than `6u`. |
| **Square** | `panel` or `divider` | `0` or `1` | On 16:9, set `h = round(w * 1.2444, 1)`. |
| **Line / stripe / rule** | `divider` (`LD_SPAC:white`) | `1` | Never draw lines `< 6u` with `UseBox` (minimum `UseBox` height drifts across resolutions). |
| **Progress bar** | `progress_bar` | `0` or `2..3` | 3 layers: border + track in `global`, fill in `player`. Set `"use_sprite": true` for thin bars `< 6u`. |
| **Circle / dot** | `sprite` (`LD_BEAT:chit`) | `1` | **Visible circle = `43/64 = 67.2%`** of `w × h` (~10.5 px transparent padding per side in the 64×64 TXD). To fill visual `vw × vh`: set `w = vw / 0.6719`, `h = vh / 0.6719`, and shift `(x, y)` by `-(w - vw)/2, -(h - vh)/2`. Use `"square_16_9": true` on 16:9. |
| **Ellipse (oval)** | `sprite` (`LD_BEAT:chit`) | `1` | Set `"square_16_9": false` and explicit `w != h` accounting for the `67.2%` visible area and `1.2444` stretch. |
| **Semicircle / arc** | `LD_BEAT:chit` + `divider` mask, or `radial_arc` | `2` (or `N`) | No clip masks exist in SA:MP. **Solid semicircle:** draw `LD_BEAT:chit`, then cover the unwanted half with an opaque (`alpha=FF`) background-colored `divider` declared **later** in the same `scope`. **Gauge / arc:** use `radial_arc` (`start_deg`..`end_deg`). |
| **Rounded panel** | `rounded_panel` | `6` | 4 compensated `LD_BEAT:chit` corners + 2 `LD_SPAC:white` cores. **Opaque (`alpha = FF`) only** — semi-transparent colors create visible alpha-overlap seams. |
| **Capsule / pill** | `capsule` / `badge` | `3` | 2 `LD_BEAT:chit` caps + 1 `LD_SPAC:white` core. Valid only for `h <= 42` and `w >= 1.8 * h`; **opaque (`alpha = FF`) only**. |
| **Chamfered panel** | `chamfered_panel` | `0` | 2–4 stepped `UseBox` slices (`cut`, `steps`). Zero Font 4 slots — ideal for cyber/HUD badges. |
| **Dots / rivets / corner reticles** | `pips`, `rivets`, `corner_brackets` | `N` / `4..6` / `8` | Use built-in components with fixed proportions instead of manually placing dozens of tiny sprites. |

## 3. Shape Don'ts
- **No semi-transparent (`alpha < FF`) composite shapes:** `rounded_panel`, `capsule`, and `badge` overlap internal pieces and produce dark seams if translucent. Use `panel` or `chamfered_panel` for translucent backgrounds.
- **No thin `UseBox` (`h < 6u`):** height drifts between 720p and 1080p; always use `divider`.
- **No `selectable: 1` on transparent `Font 4` (`alpha < 32`):** hover replaces the full RGBA with `hover_color`, turning the invisible hitbox into an opaque box. Over `capsule`/`rounded_panel`, use `button` with `color: "#...00"` for clean text-only hover.
- **No negative `w` or `h` on selectable sprites:** `PtInRect` always returns `FALSE` in SA:MP R5.

## 4. Positioning Rules
1. **Containers before manual coordinates:** use `vstack`, `hstack`, `grid` for lists/rows/grids, and `group` (`x`, `y`, `scale`, `kind`) for custom icons/emblems.
2. **Relative constraints** (target `id` must appear **earlier** in JSON):
   - `{"in": "<parent>", "align": "left|center|right", "valign": "top|middle|bottom"}` — centers text by **visible atlas ink**, not `TextSize`.
   - `{"below": "<id>", "gap": "$sm"}` (also `above`, `right_of`, `left_of`, `align_left`, `align_right`, `align_center`).
3. **Coordinate precision:** prefer integer coordinates for small UI details (open.mp recommendation); use fractional offsets (e.g. `+1.5`) only for tight border/fill seams and verify both `720p` and `1080p` tiles on `*_sheet.png`.
4. **Slot discipline:** `Font 4` sprites are capped at `100` per screen (open.mp) and share `200` slots with `Font 5`. Use `panel` (`0` slots) for flat inner cards instead of `rounded_panel` (`6` slots).

## 5. Good vs. Bad Visual Example
![Shapes: Good vs Bad](examples/good_bad_shapes.png)
- **Good:** `square_16_9: true` circle, semicircle masked with an opaque background-colored `divider`, and crisp `2u` `divider` hairline.
- **Bad:** uncompensated `w == h` oval, semi-transparent `rounded_panel` with visible corner alpha seams, and bloated thin `UseBox`.
