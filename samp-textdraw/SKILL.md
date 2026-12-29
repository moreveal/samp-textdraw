---
name: samp-textdraw
description: >
  Design, validate, preview, and compile unique SA:MP 0.3.7-R5 and open.mp TextDraw UI systems
  (menus, HUDs, inventories, speedometers, shops, minigames, logos, mobile apps) with Cyrillic
  (SanLtd/rustext), all 450 vanilla TXD sprites, and UV-textured 3D Preview Models.
  Use when the user asks to create, redesign, fix, or convert a TextDraw, текстдрав, HUD,
  server logo, in-game menu, inventory, player, or Pawn .inc UI for SA:MP or open.mp.
  Do not use for CEF/HTML/React web overlays, standard ShowPlayerDialog dialogs, or 3DTextLabels.
license: MIT
compatibility: Python 3.10+, Pillow, NumPy; optional pawncc 3.10+ for Pawn verification.
---

# SA:MP 0.3.7-R5 / open.mp TextDraw Skill

> All CLI paths below use `<skill_dir>` (the directory containing this `SKILL.md`). Never hardcode host paths or commit `<skill_dir>/cache/`.

## Prerequisites
- Install Python dependencies once: `pip install -r <skill_dir>/requirements.txt`
- Optional: `pawncc` on `PATH` (pass `--include <a_samp_dir>` for real `a_samp.inc` / `open.mp.inc`; otherwise `runtime/stubs/a_samp.inc` is used and reported).

## Context-Saving & Engine Rules (Follow Strictly)
- **No subagents for a single screen.** Use subagents only when building multiple independent screens in parallel.
- **Progressive disclosure:** Read the 3 rulebooks on demand — [references/object-choice.md](references/object-choice.md) (model vs sprite vs primitives), [references/shapes.md](references/shapes.md) (squares, circles, ellipses, semicircles, stripes, positioning), [references/layers.md](references/layers.md) (Z-order, `global` vs `player`, HUD vs modal) — plus [references/components.md](references/components.md) when authoring JSON, [references/composition.md](references/composition.md) when choosing a style, and [references/engine-r5.md](references/engine-r5.md) **only** when debugging an unfamiliar engine/R5 error.
- **Never read generated `.gen.inc` files or `scripts/*.py`** when authoring screens — treat `td.py` as a black-box CLI (`td.py <cmd> -h`, `--json`, `--verbose`), and rely on `td.py build --pawncc` to verify Pawn output.
- **Edit JSON in-place (`edit_file`)** — never rewrite the entire file for small tweaks.
- **Prefer relative layout over manual coordinates:** Use `vstack`/`hstack`/`grid`, `group` (`scale`), `{"in": "<parent>", "align": "center", "valign": "middle"}`, `{"below": "<id>", "gap": "$sm"}`, `{"align_left": "<id>"}`, `"fit": "shrink"`, `text_run`, and detail components (`badge`, `pips`, `rivets`, `corner_brackets`, 3-layer `progress_bar`).
- **Explicit exceptions only:** Intentional overlaps MUST use pair-wise `{"with": "<id>", "max": 0.15}` (or a list of pairs) — blanket `allow_overlap: true` is forbidden. Intentional upside-down models (`|rx|>90` or `|ry|>90`) require `"allow_flip": true` + `"note"`.
- **Hard engine guardrails:**
  - Lines/frames thinner than `6u` MUST use `divider` (`LD_SPAC:white`), never `UseBox` (fixed `±4px` padding drifts across 720p/1080p).
  - Never use semi-transparent colors (`alpha < 0xFF`) on `rounded_panel`, `capsule`, or `badge` (overlapping Font 4 pieces create visible alpha seams).
  - Never make a transparent (`alpha < 32`) Font 4 sprite `selectable: 1` unless you want `hover_color` to turn it opaque on hover. For clickable text over `capsule`/`rounded_panel`, use `button` with `color: "#...00"` (makes only the label selectable with `alignment=1`, clean text-only hover).
  - Never combine `outline > 0` and `shadow > 0` on the same text (mutually exclusive in GTA:SA). Never use empty strings `""` or `~`-tags after byte 255 (client crash). Keep Font 4 sprites ≤ `100` per screen and `Font 5` models ≥ `16px` from `256×256` RT edges (`[CLIP]` check).
  - Respect real SA:MP Z-order: `global` (`0..2047`) always draws below `player` (`2048..2303`), and `CFont` text (`Font 0..3`) always flushes above all `Font 4/5` sprites/models (`gta:0x53EBB1`) — never place a `Font 4` divider over text (use another `text` element instead).
  - Keep small text near `1:4` (`letter_x : letter_y`, e.g. `0.25 : 1.0`). Put static shapes/tracks in `global`, dynamic values/fills in `player`.
- **Minimal images:** `td.py build` skips rendering while errors exist. When `OK`, open **only ONE image**: `*_sheet.png` (`720p Night | 720p Day | 1080p Night`, plus optional `--ref`). After small edits, open `*_diff.png` if generated.

## Choosing How to Draw an Object (Stop at First Match)
1. **Text or simple shape** (panel, line, badge) → `text` / `panel` / `divider` / `badge`.
2. **Flat icon** (arrow, heart, cross, money) present in `td.py sprites --search` → `sprite` (Font 4).
3. **Real 3D object** (vehicle, skin, weapon, food, inventory item) present in `td.py models --search` (supports RU & EN) → `model` (Font 5).
4. **Logo, emblem, brand mark, or custom icon** absent from both sprites and models → assemble from primitives inside a `group` (`"kind": "emblem"` / `"icon"`).
5. **Primitives > 12 elements** or silhouette unrecognizable at 720p → simplify the idea and state it honestly rather than piling on micro-details.

- **Do NOT use a model if:** unrecognizable at 720p (`< 24u`), exact brand color / flat style is required, or no close model exists ("roughly similar" is worse than a clean flat icon).
- **Always:** shop/inventory items, vehicles, and skins → **model only**; UI controls (close, back, plus) → **never a model**; keep every row/column uniform (all models or all flat sprites, never mixed); count Font 4 + Font 5 against the shared `200`-slot budget; if torn between two options, render both on one sheet and pick by 1:1 720p legibility; in your final report, write **one line per object** stating what you chose and why.
- See [references/object-choice.md](references/object-choice.md) for Good/Bad visual examples and calibration notes.

## References (Tier 3 — Load On Demand)
| File | Read When |
| --- | --- |
| [references/object-choice.md](references/object-choice.md) | Deciding between 3D models, sprites, text, or primitive groups; Good/Bad visual examples |
| [references/shapes.md](references/shapes.md) | Drawing squares, circles, ellipses, semicircles, stripes, or positioning relative layouts |
| [references/layers.md](references/layers.md) | Organizing `global` vs `player` scopes, Z-order, overlays on text, or `layer: "hud"` |
| [references/components.md](references/components.md) | Looking up component parameters, semantic tokens, Pawn APIs, or quick JSON recipes |
| [references/composition.md](references/composition.md) | Picking a skeleton, silhouette, color theme, or diversity plan |
| [references/engine-r5.md](references/engine-r5.md) | Debugging an unfamiliar SA:MP 0.3.7-R5 / GTA:SA engine formula or crash limit |

## Server Project Layout
```text
ui/
├── theme.json            # Optional semantic token overrides
├── history.json          # 4-trait anti-repetition passports
├── screens/<name>.json   # Declarative blueprint
├── gen/<name>.gen.inc    # Auto-generated Pawn include (auto-routed by td.py build)
├── preview/<name>_*.png  # Rendered sheets (auto-routed by td.py build)
└── logic/<name>.inc      # Server business logic
```
Include `<skill_dir>/runtime/td_ui.inc` once in the gamemode (ESC, `OnPlayerDisconnect`, active modal tracking; HUDs with `layer: "hud"` or no selectable elements are auto-isolated).

## 4-Step Workflow
1. **Design Brief (3–4 lines) & Starter (`td.py new`):** Before editing JSON, state in 3–4 lines: **skeleton**, **focal element**, **silhouette + palette**, and **spacing rhythm**. Generate a valid starter JSON:
   ```powershell
   python <skill_dir>/scripts/td.py new --skeleton <skel> --theme <theme> --history ui/history.json --record -o ui/screens/<name>.json
   ```
2. **Models & Sprites (Cache-First):**
   - Search 3D models (`models_index.json` with RU+EN tags + 10,303-model catalog; prints bounds and recommends `rot` along the thinnest axis):
     ```powershell
     python <skill_dir>/scripts/td.py models --search "<ru_or_en_query>" [--kind v|s|o]
     python <skill_dir>/scripts/td.py models <id> --fetch
     python <skill_dir>/scripts/td.py models --angles <id>
     ```
   - Save a confirmed angle (`preview_only` or `in_game`):
     ```powershell
     python <skill_dir>/scripts/td.py models <id> --save-rot rx,ry,rz --zoom 1.0 --verified preview_only
     ```
   - Search the 450-sprite open.mp catalog and inspect a visual contact sheet:
     ```powershell
     python <skill_dir>/scripts/td.py sprites --search "<query>" [--txd LD_BEAT] --sheet
     ```
3. **One-Shot Build & Visual Critique (`td.py build`):**
   ```powershell
   python <skill_dir>/scripts/td.py build ui/screens/<name>.json --pawncc [--include <a_samp_dir>] [--annotate] [--no-render] [--json] [--verbose] [--offline]
   ```
   - If `ERR`: fix the exact component & delta printed by the validator, then re-run.
   - If `OK`: open `*_sheet.png` (or `*_diff.png`) via `read_file` and run the **Visual Critic Checklist** below. On dense screens (20+ elements), use `--annotate` for a Set-of-Marks ID map (`*_annotated.png`). For tight spacing or hover contrast checks:
     ```powershell
     python <skill_dir>/scripts/td.py inspect ui/screens/<name>.json --all
     python <skill_dir>/scripts/td.py inspect ui/screens/<name>.json --id <btn_id> --hover
     ```
4. **Honest Report:** Report TD/slot counts, warnings, `pawncc` result (real `a_samp.inc` vs stubs), **one line per object** explaining what representation was chosen and why, and what still needs in-game verification (`preview_only` model angles, rotated objects with non-zero `CColModel` center offset, custom `fonts.dat`).

### Visual Critic Checklist (Anti Self-Validation Bias)
Do NOT say "looks good". After opening `*_sheet.png`, grade all 5 items explicitly as `PASS` or `FIX (<id>: <exact change>)`:
1. **Focus @ 720p:** Primary focal element is unmistakable and all labels are legible at 1:1 on `720p`.
2. **Spacing & Air:** Margins/gaps follow `$xs..$xl` with no cramped edges or unintended overlaps.
3. **Hover Readability:** Button `text_color` stays legible against `hover_color` (verify with `inspect --hover`).
4. **1080p Seams:** `rounded_panel`/`capsule`/`badge` have zero seams or `UseBox` drift on the `1080p Night` tile.
5. **3D / Sprite Fit:** Font 5 models and Font 4 sprites match the intended angle, framing, and aspect.

## Working From a Reference Image (`--ref`)
1. **Decompose first:** List visual masses, relative positions/sizes, layer order, and SA:MP engine limitations + approximations.
2. **Build coarse-to-fine:** Large masses → silhouettes (stepped strips, clustered `LD_BEAT:chit`, offset 3D text + black outline) → fine details.
3. **Compare side-by-side:** Pass `--ref <image>` to `td.py build`. Fix the top 5 visible differences per round, **max 3 rounds**, then honestly list remaining engine-limited differences.

## Troubleshooting
- **Offline / no network:** Pass `--offline` to `td.py build`, `models`, or `sprites` to render strictly from `<skill_dir>/cache/`.
- **Stale 404 cache:** Run `td.py models --clear-failed` or `td.py sprites --clear-failed` to retry previously failed downloads.
- **`pawncc` not found:** `td.py build --pawncc` reports `skipped`; never claim Pawn compilation passed without `pawncc` running.
- **Run full regression suite:** `python <skill_dir>/evals/run_tests.py --require-pawncc [--include <a_samp_dir>]`.
