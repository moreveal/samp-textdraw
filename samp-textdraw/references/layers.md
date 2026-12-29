# Layers & Z-Order Rulebook

SA:MP 0.3.7-R5 / open.mp has no `z-index` property. Draw order is strictly determined by **TextDraw pool (`global` vs `player`), JSON declaration order, and render pass** (`samp:0x100B31A0`, `gta:0x53EBB1`).

## 1. Exact Draw Order (Bottom to Top)
1. **`global` (`0..2047`) — `UseBox`, `Font 4` sprites, `Font 5` models:** drawn immediately in JSON declaration order.
2. **`player` (`2048..2303`) — `UseBox`, `Font 4` sprites, `Font 5` models:** drawn **always above all `global` TDs**, in JSON declaration order.
3. **`CFont` text (`Font 0..3`, without `UseBox`):** buffered by GTA:SA and flushed **above all `Font 4` sprites and `Font 5` models** (`gta:0x53EBB1`), in declaration order within the font buffer.

## 2. Four Core Layer Rules

### Rule 1: Static in `global`, Dynamic in `player`
- **`global` (`2048` server limit):** window frames, opaque backgrounds, dividers, progress-bar borders/tracks, static titles, and static icons.
- **`player` (`256` per-player limit):** clickable buttons (`button`), dynamic labels (name, price, HP, timer), progress-bar fills, swappable 3D models (`SetModel`), and animated elements (`animations[]`).
- **Trap:** never place an opaque `player` background over a `global` icon or model — `player` always draws on top of `global`, regardless of JSON order.

### Rule 2: JSON Order = Layer Order (Within the Same `scope`)
Declare elements strictly **back-to-front**:
1. Outer border / shadow (`win_bd`)
2. Main window background (`win_bg`)
3. Inner cards and dividers (`card_bg`, `divider`)
4. 3D models and sprites (`model`, `sprite`)
5. Text and clickable buttons (`text`, `button`)

An opaque `panel` or `divider` declared after a button, sprite, or model in the same `scope` buries it completely.

### Rule 3: Never Place `Font 4` / `Font 5` Above `CFont` Text
Because `CFont` flushes after all sprites/models (`gta:0x53EBB1`), a `divider` (`LD_SPAC:white`), sprite, or model declared after a `text` element will still render **behind** that text in-game.
- **Strikethrough or overlay on text:** use a second `text` (`Font 0..3`, e.g. `"-----"`) declared after the base text with `"allow_overlap": {"with": "<id>", "max": 1.0}`.

### Rule 4: UI Layer Isolation (`layer: "hud"` vs. Modal Menus)
- **Modal menus** (interactive screens requiring cursor and `ESC` dismissal): omit `layer` (auto-registered in `td_ui.inc`).
- **HUDs / logos / speedometers** (persistent overlays that must never steal cursor or `ESC`): always set `"layer": "hud"`.

## 3. Automated Layer Checks in `td.py build`
`validate.py` automatically detects all 3 Z-order bugs:
1. **`player` over `global`:** opaque `player` element covering `>= 85%` of a `global` element.
2. **Buried element:** opaque `panel`/`divider` declared later in the same `scope` covering `>= 85%` of a button, model, or sprite.
3. **`Font 4/5` after text:** sprite, divider, or model declared after an overlapping `Font 0..3` text element.

## 4. Good vs. Bad Visual Example
![Layers: Good vs Bad](examples/good_bad_layers.png)
- **Good:** `global` card + `global` model in back-to-front order, and a 2nd `CFont` text (`"-----"`) drawing cleanly over `$299`.
- **Bad:** `player` panel burying a `global` model (even when declared earlier), and a `Font 4` divider declared after `$299` still rendering behind the text.
