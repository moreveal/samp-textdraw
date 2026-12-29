# SA:MP 0.3.7-R5 & GTA:SA 1.0 US Engine Reference

All numbers and formulas below are assembly-verified against `samp.dll 0.3.7-R5` (`0x10000000`) and `gta_sa.exe 1.0 US Hoodlum` (`0x400000`), and cross-checked in-game.

## 1. Canvas, Scaling & Sprites
- Virtual canvas: **`640.0 × 448.0`** (`SX = W / 640`, `SY = H / 448` — NOT 480!).
- 16:9 pixel aspect distortion: `ratio = (16/9) / (640/448) = 1.244444...` (a square sprite or 3D model on 16:9 needs `h = w * 1.244444`).
- **Font 0..3:** scales BOTH `TextSizeX` and `TextSizeY` by `SX`.
- **Font 4..5:** scales `TextSizeX` by `SX` and `TextSizeY` by `SY`.
- **`LD_BEAT:chit` transparent padding:** the 64×64 texture has ~10.5 px transparent padding on each side; the visible circle is **`43/64 = 67.1875%`** of `TextSize`. To make a visible circle fill `vw × vh`, set `TextSize = vw / (43/64)` and offset `(x, y)` by `-(ts - vw)/2` (handled automatically by `rounded_panel`, `capsule`, and `badge`).

## 2. Hard Pool, Slot & String Limits
| Resource | Limit | Exact Behavior (`samp.dll` R5) |
| --- | --- | --- |
| Global TextDraws | `2048` (`0..2047`) | Returns `INVALID_TEXT_DRAW` |
| Player TextDraws | `256` (`2048..2303`) | Returns `INVALID_TEXT_DRAW` |
| **Font 4 + Font 5 Shared Slots** | **`200` simultaneous** | **No deduplication (`samp:0x100B2B20`)!** 50 `"LD_SPAC:white"` = 50 slots. Slot 201+ returns `-1` (OOB write at `dword_1026B568[-1]` for Font 5). |
| **Font 4 Sprites on Screen** | **`100` max (open.mp)** | Official open.mp limit for simultaneous Font 4 sprites on one client screen; prefer `UseBox` panels for large solid blocks. |
| Text buffer (`CTextDraw+0`) | **`1..799` bytes safe** | Empty string `""` destabilizes/crashes SA:MP 0.3.7 (use `"_"` or `" "`). `strlen >= 800` clears text; RPC 105 `len == 800` writes NUL OOB. |
| Font index | **`0..5`** | `font > 5` does not render; `font > 16` **crashes client** (open.mp). |
| Tilde tag content (`~...~`) | **`0..23` bytes**, even `~`, pos `<= 255` | Odd `~` or tag `>= 24` bytes → `"Error: unmatched tilde"`. **Any `~...~` color/format tag after byte 255 crashes client (open.mp).** |
| `~k~~EVENT~` tag | `len <= 255` | `len > 255` → `"Error: can't use k-codes in long string"`. Note: `CMessages::InsertPlayerControlKeysInString` (`gta:0x69E160`) uses a fixed 388-byte stack buffer. |

## 3. `CFont` Exact Formulas (`gta_sa.exe`)
- **Glyph quad (`CFont::PrintChar` `gta:0x718A10`):**
  - `scaleX = SX * letter_x`, `scaleY = SY * letter_y * 0.5`.
  - Width is always `32 * scaleX`; cursor advance is `(prop[g] + Edge) * scaleX` (`gta:0x719750`).
  - Atlas V step is **`1/12.8 = 20/256 = 0.078125`** for all rows.
  - Rows `0..11` (`g < 192`): height = `20 * scaleY`. Row `12` (`g >= 192`, e.g. SanLtd `М, В, Т, Ь`): height = `16 * scaleY` (same top `y`, bottom `4 * scaleY` higher).
- **Outline (`Edge`) & Shadow (`DropShadowPosition`) (`0x719590`, `0x719B40`):**
  - **Mutually exclusive:** setting `Outline` zeroes `Shadow` and vice versa.
  - Both offset by **scaled** `(±e * SX, ±e * SY)`. `Outline` draws **8 passes** (4 diagonals + 4 cardinals) and adds **`1.0 * Edge`** to each glyph's advance width. `Shadow` draws 1 pass `(+d * SX, +d * SY)` and does NOT affect width.
- **`UseBox` & Line Height (`0x71A620`, `0x71A700`):**
  - `lineHeight = 18 * scaleY = 9 * SY * letter_y` (identical for Font 0..3).
  - `top = y - 4.0`, `bottom = y + 4.0 + lineHeight * Nlines`; `left`/`right` also pad by **fixed `4.0` screen pixels** at all resolutions (4.98u at 720p, 3.32u at 1080p, 2.49u at 1440p).
  - Use `divider` (`LD_SPAC:white`) for hairlines `< 6u` and for `rounded_panel`/`capsule` cores so they never drift at 1080p/1440p.
- **Word Wrap (`0x71A220`):**
  - Left (1): `wrapLimit = TextSizeX * SX` (available `W - x`; if `TextSizeX <= X`, wraps every word onto its own line).
  - Center (2): `wrapLimit = TextSizeY * SX`.
  - Right (3): `wrapLimit = x - m_fRightJustifyWrap` (≈ `x`; `TextSizeX` is ignored for wrap).
  - Words without spaces are **never** split mid-word — they overflow `wrapLimit`.
- **Tilde Colors (`CHudColours` `gta:0xBAB22C`, `ParseToken` `gta:0x718F00`):**
  - `~r~` `#B4191D`, `~g~` `#36682C`, `~b~` `#323C7F`, `~y~` `#E2C063`, `~p~` `#A86EFC`, `~w~`/`~s~` `#E1E1E1`, `~l~` `#000000` — alpha is preserved from `LetterColour` and persists across `~n~`.
  - `~h~`: `c' = (uint8)min(c * 1.5, 255.0)` per RGB channel (max 13 steps to saturate `c >= 2`).

## 4. Font 5 (`SetPreviewModel` / `SetPreviewRot`) (`samp:0x1006BE40`)
- **Render target & camera:** `256×256` RT, camera at `(0, 0, 50)` looking along `-Y`, up `+Z`, `near = 0.01`, `far = 300.0`, `ViewWindow(0.5, 0.5)` → **`FOV = 2·atan(0.5) = 53.130102°`**. Single ambient `RpLight(1,1,1,1)` (no directional light).
- **Distances (`y` along `-Y`) & Pivot (`(0, 0, 0)` local origin):**
  - Ped (`0..311`, `samp:0x1006C140`): `y = -2.25 * zoom`, `z = 50.05` (`50.15` for model `162`). Frozen at `t=0` of anim #3 (`CPed::SetModelIndex`, `gta:0x5E4880`); model `0` (CJ) is modular (`player.img`) with no single `.dff`.
  - Vehicle (`400..611`) & Weapons (`321..373`, `samp:0x1006C3C0`): `y = -(1.0 + 2*R) * zoom` (`C` not subtracted). **Boats (type 4: `430,446,452,453,454,472,473,484,493,595`):** `y = -(5.5 + 2.5*R)` — **`zoom` is ignored!** Wheels cloned from `wheel` prototype (`gta:0x4C8E60`) with `wheel_scale_front/rear` (`+0x40/+0x44`); glass rendered in separate alpha pass (`CVisibilityPlugins::RenderAlphaAtomics`).
  - Object (`samp:0x1006C9B0`): `y = -(0.1 + 2.25*R) * zoom`, using `CColModel::m_boundSphere` (`R`, `C`).
- **Rotation order (`samp:0x100B5790` / `0x100B1D20`):** X→Y→Z `rwCOMBINEPOSTCONCAT` → `M = Rx * Ry * Rz` (applies `Rz` first, then `Ry`, then `Rx` to geometry).
- **Object off-center rotation quirk (`samp:0x1006C9B0`):** Because `Translate(-C)` is post-concatenated with `Rotate(R)`, objects with `C != 0` shift by `(R - I) * C` when rotated (e.g. model `1559` at `rot=(0,180,0)` shifts by `-2·Cz` and clips at the top).
- **Vehicle colors (`SetPreviewVehCol`):** `CVehicleModelInfo::ms_vehicleColourTable` (`gta:0xB4E480`) has **128 entries (`0..127`)**; indices `> 127` (or `< -1`) read OOB in `gta:0x4C838D`.
- **Colors:** `RwCameraClear` uses `BackgroundColour`; final quad (`samp:0x100B3090`) multiplies RT by `hoverHighlight ? hoverColour : LetterColour`.

## 5. Z-Order, Hitboxes & Hover (`samp:0x100B31A0`, `0x100B3090`, `0x10071310`)
- **Z-order:** `UseBox` and `Font 4/5` draw immediately in pool order `0..2303`. `Font 0..3` glyphs buffer in `CFont` and flush at `gta:0x53EBB1` (above all sprites), unless flushed early by switching font texture (`0/2` ↔ `1/3`) or buffer overflow.
- **Hitboxes (`PtInRect`):**
  - Font 4/5: `[T(X), T(Y), T(X)+T(TextSizeX*SX), T(Y)+T(TextSizeY*SY)]`. Negative `TextSizeX` or `TextSizeY` flips the sprite visually, **but `PtInRect` always returns `FALSE`** (unclickable).
  - Font 0..3 (`H = TextSizeY * SX`!): Left `[T(X), T(Y), T(W), T(Y+H)]`; Center `[T(X-H/2), T(Y), left+T(H), T(Y+H)]` (always square `H×H` — never make centered text selectable); Right `[T(2X-W), T(Y), T(X), T(Y+H)]` (R5 bug — avoid).
- **Hover:** Font 0..3 changes ONLY `LetterColour` (not `BoxColour`/`BackgroundColour`). Font 4/5 replaces full RGBA `Color` with `hoverColour` (including alpha — transparent `0x01` buttons turn opaque on hover).

## 6. Cyrillic & Trap ASCII Characters
- Raw CP1251 (`0xC0..0xFF`) is invisible in Font 0/1 and reads OOB widths in Font 2/3. Always use SanLtd byte encoding (`encoding: "sanltd"`) or `rustext`.
- `|` (`0x7C`) renders as degree `°` in `fonts.txd` — use `/` or `-` instead.
- `_` (`0x5F`) maps to `g = 0` (blank) — used intentionally only for `UseBox` spacers.
