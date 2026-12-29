# Object Choice Rulebook (Models vs. Sprites vs. Primitives)

Stop at the **first matching rule** when deciding how to render any visual object in SA:MP 0.3.7-R5 / open.mp.

## 1. Decision Tree (Evaluate in Order)
1. **Text or simple shape** (panel, line, divider, badge) → `text` / `panel` / `divider` / `badge`.
2. **Flat icon** (arrow, heart, cross, money, HUD blip) present in `td.py sprites --search` → `sprite` (`Font 4`).
3. **Real 3D item** (vehicle, skin, weapon, food, inventory item) present in `td.py models --search` (supports English & Russian tags) → `model` (`Font 5`).
4. **Logo, emblem, brand letter, or custom icon** absent from both sprites and models → assemble from primitives inside a `group` (`"kind": "emblem"` or `"icon"`).
5. **More than 12 primitives** or silhouette unrecognizable at 720p → **simplify the concept** and state the simplification honestly instead of piling on micro-details.

## 2. When NOT to Use a 3D Model (`Font 5`)
- Unrecognizable at 720p (starter validator threshold: `< 24u`).
- Exact brand color or flat vector aesthetic is required.
- No close model exists and you would have to settle for "roughly similar".

## 3. Hard Invariants
- **Shop / inventory items, vehicles, and skins:** `model` (`Font 5`) only.
- **UI control icons (close, back, plus, check):** never a `model` — use `text` or a flat `sprite`.
- **Row / column consistency:** every icon in the same row or list column must be the same type (all `model` or all flat `sprite` — never mixed).
- **Slot budget:** `Font 4` and `Font 5` share the same **200-slot** pool (`100` Font 4 sprite cap on open.mp).
- **Uncertain between two options:** render both on one sheet and pick by 1:1 legibility at 720p.
- **Mandatory report line:** in your final summary, include **one line per visual object** stating what representation you chose and why.

> **Calibration note:** The `12`-primitive budget and `24u` minimum model size are starter baselines, not engine hard limits. Calibrate them against in-game 720p / 1080p screenshots.

## 4. Automated Checks in `td.py build`
| Check | Trigger | Source |
| --- | --- | --- |
| Small 3D model | `Font 5` with `min(w, h) < 24u` | `validate.py` (`MIN_MODEL_SIZE_U`) |
| Primitive budget | Decorative `group` (`kind: emblem/icon/logo` or no `button`/`model`) expanding to `> 12` TDs | `layout.py` |
| Mixed icons | `Font 5` model and comparable `Font 4` icon sprite in the same row or column | `validate.py` |

## 5. Good vs. Bad Visual Examples

### Food & Shop Items: 3D Model vs. 14 Primitives
![Food: Good vs Bad](examples/good_bad_food.png)
- **Good:** `#2880` (`1` TD) — immediately recognizable at 720p.
- **Bad:** 14 stacked boxes — exceeds the `12`-primitive budget, wastes 14 slots, and reads as a pixelated block.

### UI Control Icon: Text `X` vs. Tiny 3D Model
![Close button: Good vs Bad](examples/good_bad_close.png)
- **Good:** `Font 2` `"X"` button — sharp at 720p, `0` Font 5 slots.
- **Bad:** `18u` 3D model inside a close button — illegible blob (`< 24u` warning) and violates the UI-icon invariant.

### Item Row: Uniform Models vs. Mixed Row
![Row consistency: Good vs Bad](examples/good_bad_row.png)
- **Good:** all 3 cards use `Font 5` models (`#2880`, `#2769`, `#2804`).
- **Bad:** flat `Font 4` sprite mixed between two 3D models — visual mismatch (caught by `mixed icons`).

### Faction Emblem: Clean Silhouette (≤ 12) vs. Over-Detailed Cluster (> 12)
![Emblem budget: Good vs Bad](examples/good_bad_emblem.png)
- **Good:** LSPD shield in `6` primitives — reads cleanly at 1:1 on 720p.
- **Bad:** `16` micro-parts — triggers the `group > 12` warning and dissolves into noise.
