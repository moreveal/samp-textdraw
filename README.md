# samp-textdraw — Agent Skill for SA:MP 0.3.7-R5 & open.mp TextDraws

An [Agent Skills (`agentskills.io`)](https://agentskills.io) compatible skill for designing, validating, previewing, and compiling **SA:MP 0.3.7-R5** and **open.mp** TextDraw UIs (menus, HUDs, inventories, speedometers, shops, logos, mobile apps) with Cyrillic (`SanLtd`), all 450 vanilla TXD sprites, and UV-textured 3D Preview Models (`Font 5`).

## Features
- **Assembly-verified R5 / GTA:SA math:** `640×448` canvas, `16:9` aspect compensation, `CFont` glyph atlas widths & word wrap, `UseBox` 720p/1080p/1440p drift, `LD_BEAT:chit` padding (`43/64`), `CHudColours` & GameText arrows (`~u~ ~d~ ~<~ ~>~`).
- **3D Preview Model Rasterizer (`Font 5`):** software UV + Z-buffer renderer with exact `samp.dll` camera (`FOV 53.13°`, `Rx·Ry·Rz`, Ped/Vehicle/Boat/Object/Weapon branches), cloned vehicle wheels, semi-transparent glass, and `256×256` RT edge `[CLIP]` detection.
- **Strict Validator & Honest Pawn Compiler:** checks SA:MP / open.mp crash limits (`""`, `~` after byte 255, `font > 5`, `>100` sprites, `200` Font 4/5 slots), Z-order (`global < player`, `CFont` above `Font 4/5`), `colorsys` contrast suggestions, and compiles `.gen.inc` via `pawncc` invoking every generated `stock`/`public` function (0 warnings required).
- **Agent-Friendly CLI (`td.py`):** PEP 723 metadata, `--json` structured output, `2×2` `--ref` comparison sheets, Set-of-Marks `--annotate`, `inspect --hover`, and stdlib-only `--no-render` mode.

## Installation

### Option 1: Universal Skills CLI (`npx skills`)
```bash
npx skills add noexabwuy/samp-textdraw --skill samp-textdraw
```

### Option 2: Manual Installation (Claude Code / Cursor / Codex / Antigravity)
Clone this repository and copy `samp-textdraw/` into your agent's skills directory:
- **Project scope:** `.claude/skills/samp-textdraw/` (or `.gemini/skills/samp-textdraw/`)
- **Global scope:** `~/.claude/skills/samp-textdraw/` (or `~/.gemini/antigravity/skills/samp-textdraw/`)

Install Python dependencies (Python 3.10+):
```bash
pip install -r samp-textdraw/requirements.txt
```
*(Optional: put `pawncc` 3.10+ on `PATH` for live Pawn compilation checks.)*

## Quick Start
```bash
# 1. Generate a diverse starter screen JSON
python samp-textdraw/scripts/td.py new --skeleton dock --theme cobalt_noir -o ui/screens/shop.json

# 2. Search 3D models & 450 open.mp sprites
python samp-textdraw/scripts/td.py models --search "infernus" --kind v
python samp-textdraw/scripts/td.py models --angles 411
python samp-textdraw/scripts/td.py sprites --search "chit" --sheet

# 3. Validate, render (720p Night/Day + 1080p), and compile to Pawn
python samp-textdraw/scripts/td.py build ui/screens/shop.json --pawncc

# 4. Inspect spacing or hover contrast
python samp-textdraw/scripts/td.py inspect ui/screens/shop.json --id btn_buy --hover
```

## Repository Structure
```text
samp-textdraw/
├── SKILL.md              # Agent instructions & workflow (agentskills.io compliant)
├── requirements.txt      # Pillow>=10.0.0, numpy>=1.24.0
├── LICENSE               # MIT
├── references/           # Rulebooks (object-choice, shapes, layers) & docs (components, composition, engine-r5)
├── data/                 # Tokens, themes, skeletons, r5.json, 10k model & 450 sprite catalogs
├── assets/fonts/         # SanLtd GTA:SA font atlases (font1.png, font2.png)
├── runtime/              # td_ui.inc (ESC, disconnect, modal isolation) & a_samp.inc stubs
├── scripts/              # td.py CLI + modular tdlib/ package
└── evals/                # Automated test suite (run_tests.py) & reference eval screens
```

## Running Tests
```bash
python -B samp-textdraw/evals/run_tests.py --require-pawncc
```

## License
MIT — see [samp-textdraw/LICENSE](samp-textdraw/LICENSE).
