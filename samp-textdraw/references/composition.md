# Composition, Skeletons & Visual Diversity

Avoid repeating the same centered dark modal card. Choose a **skeleton**, **silhouette**, **theme**, and **indicator** that fit the domain, and check `history.json` via `td.py plan` / `td.py new`.

## 1. Five Equal-Weight Skeletons (`data/skeletons/*.json`)
| Skeleton | File | Best For |
| --- | --- | --- |
| `modal` | `modal.json` | Focused dialogs, confirmations, crafting details |
| `dock` | `dock.json` | Shops, tuners, hotbars, command bars along the bottom edge |
| `side_drawer` | `side_drawer.json` | Inventory inspector, phone/PDA, mission briefing along the right edge |
| `radial` | `radial.json` | Quick-action wheels, interaction menus, radial emotes/tools |
| `islands` | `islands.json` | Detached HUD clusters (status, speedometer, needs) — auto-isolated from modal ESC registry |

## 2. Engine-Native Silhouettes
Use **1 silhouette technique (max 2)** per screen:
- `panel` — crisp architectural rectangle (`0` slots, `UseBox`)
- `chamfered_panel` — 2–4 stepped `UseBox` slices for cut corners (`0` slots!)
- `rounded_panel` — 4 compensated `LD_BEAT:chit` corners + 2 `LD_SPAC:white` rects (`6` slots, seamless at 720p/1080p/1440p, use opaque `alpha=FF`)
- `capsule` — pill shape with 2 compensated `LD_BEAT:chit` caps + 1 `LD_SPAC:white` core (`3` slots, only for `h <= 42` & `w >= 1.8*h`, opaque `alpha=FF`)
- `corner_brackets` — L-shaped corner reticles (`8` slots)
- `ornament_strip` / `diagonal_stripe` — thematic accents (craft borders, hazard stripes)

## 3. Six Equal-Weight Themes (`data/tokens/themes.json`)
1. `industrial_graphite` — dark slate + amber accent (garages, jobs, utilities)
2. `warm_tavern` — espresso brown + warm gold + crimson (food, taverns, crafting)
3. `clinical_slate` — cool blue-slate + teal (medical, police, lab, telemetry)
4. `tactical_olive` — muted olive + khaki-gold (military, hunting, factions)
5. `brutalist_paper` — warm light paper + ink black + vermilion (menus, newspapers, receipts)
6. `cobalt_noir` — deep midnight + crisp cobalt blue (banking, ATM, dealerships)

## 4. Composition Guardrails
- **Spacing scale:** Stick to `$xs (4)`, `$sm (6)`, `$md (8)`, `$lg (12)`, `$xl (16)`.
- **One focal point** per screen (3D model, radial gauge, or primary card row).
- **Shape from theme:** Pump job → pipe/gauge; tavern → menu board; medical → telemetry curve; shop → bottom dock; phone → vertical `rounded_panel` frame.
- **Anti-repetition (`td.py plan`):** Records a 4-trait passport `(skeleton, silhouette, indicator, accent_position)` in `history.json`. Any new plan matching **≥ 3 of 4** traits of the last 4 screens is rejected and re-rolled.
