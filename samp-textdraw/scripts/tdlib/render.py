"""Honest SA:MP 0.3.7-R5 preview renderer (720p/1080p/1440p, GTA-ATLAS, exact bounds, 3x crop, debug overlay)."""

import functools
import math
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

from PIL import Image, ImageChops, ImageDraw, ImageFont

from .dff3d import get_missing_textures, render_dff_preview
from .sprites import get_sprite_image, prefetch_sprites
from .geometry import (
    CHIT_VIS_RATIO,
    FONT_WIDTHS,
    RES_TABLE,
    SKILL_ROOT,
    PrimitiveTD,
    compute_hitbox_px,
    measure_text_ink_v640,
    measure_text_v640,
    rgba_tuple,
    to_game_bytes,
    wrap_text_lines,
)

ASSETS_FONTS_DIR = SKILL_ROOT / "assets" / "fonts"

# Exact GTA:SA 1.0 US CHudColours (gta:0xBAB22C, ctor 0x58FDA0) RGB table; alpha is preserved from current LetterColour!
TILDE_COLORS = {
    "r": (180, 25, 29),    # #B4191D (HUD 0)
    "g": (54, 104, 44),    # #36682C (HUD 1)
    "b": (50, 60, 127),    # #323C7F (HUD 2)
    "w": (225, 225, 225),  # #E1E1E1 (HUD 4)
    "s": (225, 225, 225),  # #E1E1E1 (HUD 4)
    "l": (0, 0, 0),        # #000000 (HUD 5)
    "p": (168, 110, 252),  # #A86EFC (HUD 7)
    "y": (226, 192, 99),   # #E2C063 (HUD 11)
}

_ATLAS_CACHE: Optional[Dict[int, Image.Image]] = None
_BACKDROP_CACHE: Dict[Tuple[int, int, str], Image.Image] = {}
_UI_FONT_CACHE: Dict[Tuple[int, bool], Any] = {}


@functools.lru_cache(maxsize=256)
def _scale_lut(factor: int) -> List[int]:
    """Precomputed 256-entry C-level LUT for band.point() (avoids 256 Python lambda calls per channel)."""
    return [(p * factor) // 255 for p in range(256)]


def _blit_alpha(dst: Image.Image, src: Image.Image, x: int, y: int) -> None:
    """Porter-Duff OVER alpha_composite with safe clipping for negative/out-of-bounds coordinates."""
    dw, dh = dst.size
    sw, sh = src.size
    if x >= dw or y >= dh or x + sw <= 0 or y + sh <= 0:
        return
    sx = -x if x < 0 else 0
    sy = -y if y < 0 else 0
    dx = 0 if x < 0 else x
    dy = 0 if y < 0 else y
    dst.alpha_composite(src, dest=(dx, dy), source=(sx, sy))


def _load_ui_ttf(size_px: int, bold: bool = False) -> Any:
    key = (size_px, bold)
    if key in _UI_FONT_CACHE:
        return _UI_FONT_CACHE[key]
    try:
        f = ImageFont.load_default(size=size_px)
    except TypeError:
        f = ImageFont.load_default()
    _UI_FONT_CACHE[key] = f
    return f


def load_font_atlases() -> Dict[int, Image.Image]:
    """font2.png = tex 0 (Font 0 Diploma + Font 2 Bank Gothic); font1.png = tex 1 (Font 1 Subtitles + Font 3 Pricedown)."""
    global _ATLAS_CACHE
    if _ATLAS_CACHE is not None:
        return _ATLAS_CACHE
    atlases: Dict[int, Image.Image] = {}
    p0 = ASSETS_FONTS_DIR / "font2.png"
    p1 = ASSETS_FONTS_DIR / "font1.png"
    if p0.exists():
        atlases[0] = Image.open(p0).convert("RGBA")
    if p1.exists():
        atlases[1] = Image.open(p1).convert("RGBA")
    _ATLAS_CACHE = atlases
    return atlases


@functools.lru_cache(maxsize=4096)
def _get_atlas_glyph(
    tex_idx: int,
    g: int,
    gw: int,
    gh: int,
    color: Tuple[int, int, int, int],
) -> Optional[Image.Image]:
    atlases = load_font_atlases()
    atlas = atlases.get(tex_idx)
    if atlas is None:
        return None
    row, col = divmod(g, 16)
    cell_w = atlas.width / 16.0
    std_h = int(round(atlas.height / 12.8))
    # Exact GTA:SA CFont::PrintChar UV mapping:
    # rows 0..11 occupy 20/256 (1/12.8) each; row 12 (g >= 192) occupies the remaining 16/256 (64px on 1024).
    # Pad row 12 at the bottom to std_h so every row scales with the EXACT same vertical ratio -> gh!
    y0 = int(round(row * (atlas.height / 12.8)))
    y1 = atlas.height if row >= 12 else int(round((row + 1) * (atlas.height / 12.8)))
    cell = atlas.crop((int(round(col * cell_w)), y0, int(round((col + 1) * cell_w)), y1))
    if cell.height < std_h:
        padded = Image.new("RGBA", (cell.width, std_h), (0, 0, 0, 0))
        padded.paste(cell, (0, 0))
        cell = padded
    # DirectX 9 / GTA:SA samples fonts.txd with hardware bilinear filtering (D3DTEXF_LINEAR)
    cell = cell.resize((gw, gh), Image.Resampling.BILINEAR)
    r, gr, b, a = cell.split()
    cr, cg, cb, ca = color
    return Image.merge(
        "RGBA",
        (
            r if cr == 255 else r.point(_scale_lut(cr)),
            gr if cg == 255 else gr.point(_scale_lut(cg)),
            b if cb == 255 else b.point(_scale_lut(cb)),
            a if ca == 255 else a.point(_scale_lut(ca)),
        ),
    )


_SPECIAL_TAG_CODE = {"u": -1, "d": -2, "<": -3, ">": -4, "]": -5}


def parse_line_segments(
    line: str,
    cur_col: Tuple[int, int, int, int],
) -> Tuple[List[Tuple[str, Tuple[int, int, int, int]]], Tuple[int, int, int, int]]:
    """Split a single wrapped line by ~r~/~g~/~h~ color tags and ~u~/~d~/~<~/~>~/~]~ symbol tags."""
    segs: List[Tuple[str, Tuple[int, int, int, int]]] = []
    pos = 0
    for m in re.finditer(r"~([^~]*)~", line):
        if m.start() > pos:
            segs.append((line[pos : m.start()], cur_col))
        tag = m.group(1).lower()
        if tag in TILDE_COLORS:
            tr, tg, tb = TILDE_COLORS[tag]
            cur_col = (tr, tg, tb, cur_col[3])
        elif tag == "h":
            # Exact CFont::ParseToken (gta:0x718F00): c' = (uint8)min(c * 1.5, 255.0), alpha preserved
            cur_col = (
                min(255, int(cur_col[0] * 1.5)),
                min(255, int(cur_col[1] * 1.5)),
                min(255, int(cur_col[2] * 1.5)),
                cur_col[3],
            )
        elif tag in _SPECIAL_TAG_CODE:
            segs.append((f"\x01{tag}", cur_col))
        pos = m.end()
    if pos < len(line):
        segs.append((line[pos:], cur_col))
    return segs, cur_col


def _tint_multiply(img: Image.Image, color: Tuple[int, int, int, int]) -> Image.Image:
    if color == (255, 255, 255, 255):
        return img
    tint = Image.new("RGBA", img.size, color)
    return ImageChops.multiply(img, tint)


def _draw_atlas_line(
    canvas: Image.Image,
    tex_idx: int,
    segments: List[Tuple[str, Tuple[int, int, int, int]]],
    td: PrimitiveTD,
    x_px: float,
    y_px: float,
    sx: float,
    sy: float,
    encoding: str,
) -> None:
    """Pixel-exact CFont::PrintChar renderer using float advance accumulation (zero rounding drift)."""
    scale_x = sx * td.letter_x
    scale_y = sy * td.letter_y * 0.5
    table = FONT_WIDTHS["bytes"]
    unprop = FONT_WIDTHS["meta"]["unprop"][str(td.font)]
    fkey = f"f{td.font}"
    drop_col = rgba_tuple(td.bg_color)
    gw = max(2, int(round(32.0 * scale_x)))

    glyph_runs: List[Tuple[int, float, Tuple[int, int, int, int]]] = []
    total_w = 0.0
    for seg_str, seg_col in segments:
        if len(seg_str) == 2 and seg_str[0] == "\x01" and seg_str[1] in _SPECIAL_TAG_CODE:
            adv = (18.0 + (td.outline if td.outline > 0 else 0)) * scale_x
            glyph_runs.append((_SPECIAL_TAG_CODE[seg_str[1]], adv, seg_col))
            total_w += adv
            continue
        for b in to_game_bytes(seg_str, mode=encoding):
            entry = table.get(f"{b:02X}")
            g = entry[fkey][0] if entry else 0
            w_raw = (entry[fkey][1] if entry else unprop) if td.proportional else unprop
            adv = (w_raw + (td.outline if td.outline > 0 else 0)) * scale_x
            glyph_runs.append((g, adv, seg_col))
            total_w += adv

    if td.alignment == 2:
        cur_x = x_px - total_w / 2.0
    elif td.alignment == 3:
        cur_x = x_px - total_w
    else:
        cur_x = x_px

    ox, oy = td.outline * sx, td.outline * sy
    shx, shy = td.shadow * sx, td.shadow * sy

    gh = max(2, int(round(20.0 * scale_y)))
    for g, adv_f, seg_col in glyph_runs:
        if g > 0:
            if td.outline > 0:
                drop_glyph = _get_atlas_glyph(tex_idx, g, gw, gh, drop_col)
                if drop_glyph is not None:
                    for dx in (-ox, 0, ox):
                        for dy in (-oy, 0, oy):
                            if dx or dy:
                                canvas.alpha_composite(drop_glyph, (int(round(cur_x + dx)), int(round(y_px + dy))))
            elif td.shadow > 0:
                drop_glyph = _get_atlas_glyph(tex_idx, g, gw, gh, drop_col)
                if drop_glyph is not None:
                    canvas.alpha_composite(drop_glyph, (int(round(cur_x + shx)), int(round(y_px + shy))))
            lit_glyph = _get_atlas_glyph(tex_idx, g, gw, gh, seg_col)
            if lit_glyph is not None:
                canvas.alpha_composite(lit_glyph, (int(round(cur_x)), int(round(y_px))))
        elif g < 0:
            # Built-in GTA:SA GameText arrows (~u~=-1, ~d~=-2, ~<~=-3, ~>~=-4) and star (~]~=-5)
            dd = ImageDraw.Draw(canvas, "RGBA")
            sw_px = max(4.0, adv_f * 0.72)
            sh_px = max(4.0, gh * 0.52)
            cx = cur_x + adv_f * 0.45
            cy = y_px + gh * 0.48
            hw, hh = sw_px * 0.5, sh_px * 0.5
            def _sym_poly(dx: float = 0.0, dy: float = 0.0) -> List[Tuple[float, float]]:
                if g == -1:  # ~u~ up
                    return [(cx + dx, cy - hh + dy), (cx - hw + dx, cy + hh + dy), (cx + hw + dx, cy + hh + dy)]
                if g == -2:  # ~d~ down
                    return [(cx - hw + dx, cy - hh + dy), (cx + hw + dx, cy - hh + dy), (cx + dx, cy + hh + dy)]
                if g == -3:  # ~<~ left
                    return [(cx - hw + dx, cy + dy), (cx + hw + dx, cy - hh + dy), (cx + hw + dx, cy + hh + dy)]
                if g == -4:  # ~>~ right
                    return [(cx + hw + dx, cy + dy), (cx - hw + dx, cy - hh + dy), (cx - hw + dx, cy + hh + dy)]
                # ~]~ star/diamond
                return [(cx + dx, cy - hh + dy), (cx + hw + dx, cy + dy), (cx + dx, cy + hh + dy), (cx - hw + dx, cy + dy)]
            if td.outline > 0:
                for dx in (-ox, 0, ox):
                    for dy in (-oy, 0, oy):
                        if dx or dy:
                            dd.polygon(_sym_poly(dx, dy), fill=drop_col)
            elif td.shadow > 0:
                dd.polygon(_sym_poly(shx, shy), fill=drop_col)
            dd.polygon(_sym_poly(), fill=seg_col)
        cur_x += adv_f


def get_backdrop(w: int, h: int, bg_mode: str = "night") -> Image.Image:
    key = (w, h, bg_mode)
    cached = _BACKDROP_CACHE.get(key)
    if cached is not None:
        return cached.copy()
    strip = Image.new("RGB", (1, h))
    if bg_mode == "day":
        pixels = [(int(95 + 115 * y / (h - 1)), int(160 + 68 * y / (h - 1)), int(225 + 20 * y / (h - 1))) for y in range(h)]
    else:
        pixels = [(int(18 + 16 * (1 - y / (h - 1))), int(24 + 22 * (1 - y / (h - 1))), int(38 + 28 * (1 - y / (h - 1)))) for y in range(h)]
    strip.putdata(pixels)
    img = strip.resize((w, h), Image.Resampling.NEAREST)
    draw = ImageDraw.Draw(img, "RGBA")
    sx, sy = w / 640.0, h / 448.0
    grid_col = (0, 0, 0, 22) if bg_mode == "day" else (255, 255, 255, 14)
    for gx in range(0, 641, 64):
        draw.line([(int(gx * sx), 0), (int(gx * sx), h)], fill=grid_col)
    for gy in range(0, 449, 64):
        draw.line([(0, int(gy * sy)), (w, int(gy * sy))], fill=grid_col)
    _BACKDROP_CACHE[key] = img
    return img.copy()


def exact_rect_coords(x0: float, y0: float, x1: float, y1: float) -> Optional[Tuple[int, int, int, int]]:
    """Convert half-open pixel bounds [x0, x1) x [y0, y1) to PIL inclusive [ix0, iy0, ix1-1, iy1-1]."""
    ix0, iy0 = int(round(x0)), int(round(y0))
    ix1, iy1 = int(round(x1)), int(round(y1))
    if ix1 <= ix0 or iy1 <= iy0:
        return None
    return (ix0, iy0, ix1 - 1, iy1 - 1)


def render_primitives(
    global_prims: List[PrimitiveTD],
    player_prims: List[PrimitiveTD],
    out_preview: Path,
    out_debug: Optional[Path],
    stats: Dict[str, Any],
    aspect: str = "16:9",
    res: str = "720p",
    bg_mode: str = "night",
    encoding: str = "sanltd",
    allow_network: bool = False,
    hover_ids: Optional[Set[str]] = None,
    hover_color: Optional[int] = None,
) -> Tuple[Path, Optional[Path], Optional[Path]]:
    """Render primitives into full preview PNG, 3x crop PNG, and optional debug overlay PNG."""
    W, H = RES_TABLE.get(res, RES_TABLE["720p"]).get(aspect, (1280, 720))
    sx, sy = W / 640.0, H / 448.0
    atlases = load_font_atlases()

    canvas = get_backdrop(W, H, bg_mode=bg_mode).convert("RGBA")
    draw_base = ImageDraw.Draw(canvas, "RGBA")
    all_tds = global_prims + player_prims

    wrapped_lines_map: Dict[int, List[str]] = {}
    measured_widths: Dict[int, List[float]] = {}
    for idx, td in enumerate(all_tds):
        if td.font in (0, 1, 2, 3):
            wlines = wrap_text_lines(
                td.text, td.font, td.letter_x, td.alignment,
                td.x, td.text_size_x, td.text_size_y, td.outline, td.proportional, encoding,
            )
            wrapped_lines_map[idx] = wlines
            measured_widths[idx] = [
                measure_text_v640(wl, td.font, td.letter_x, td.outline, td.proportional, encoding)[0] for wl in wlines
            ]

    # Track UI bounding box for 3x crop
    ui_min_x, ui_min_y, ui_max_x, ui_max_y = W, H, 0, 0

    # Parallel prefetch of all unique Font 4 sprites on this screen (fast ~0.8s on 1st run, 0ms cached)
    f4_names = [td.text for td in all_tds if td.font == 4 and ":" in td.text and td.text.lower() != "ld_spac:white"]
    if f4_names:
        prefetch_sprites(f4_names, allow_network=allow_network)

    def _expand_bbox(x0: float, y0: float, x1: float, y1: float) -> None:
        nonlocal ui_min_x, ui_min_y, ui_max_x, ui_max_y
        ui_min_x = min(ui_min_x, int(min(x0, x1)))
        ui_min_y = min(ui_min_y, int(min(y0, y1)))
        ui_max_x = max(ui_max_x, int(max(x0, x1)))
        ui_max_y = max(ui_max_y, int(max(y0, y1)))

    # Pass 1: Immediate elements (UseBox + Font 4 + Font 5)
    for idx, td in enumerate(all_tds):
        if td.font in (0, 1, 2, 3) and td.use_box:
            nlines = max(1, len(wrapped_lines_map[idx]))
            x_px, y_px = td.x * sx, td.y * sy
            w_px, h_px = td.text_size_x * sx, td.text_size_y * sx
            top = y_px - 4.0
            bottom = y_px + 4.0 + (9.0 * sy * td.letter_y) * nlines
            if td.alignment == 2:
                left, right = x_px - (h_px / 2.0 + 4.0), x_px + (h_px / 2.0 + 4.0)
            elif td.alignment == 3:
                left, right = -4.0, x_px + 4.0
            else:
                left, right = x_px - 4.0, w_px + 4.0
            rc = exact_rect_coords(left, top, right, bottom)
            if rc:
                draw_base.rectangle(rc, fill=rgba_tuple(td.box_color))
                _expand_bbox(left, top, right, bottom)

        elif td.font == 4:
            x0, y0 = td.x * sx, td.y * sy
            x1, y1 = x0 + td.text_size_x * sx, y0 + td.text_size_y * sy
            rx0, rx1, ry0, ry1 = min(x0, x1), max(x0, x1), min(y0, y1), max(y0, y1)
            is_hov = bool(hover_ids and hover_color is not None and td.selectable and (td.source_id in hover_ids or td.id_name in hover_ids))
            col = rgba_tuple(hover_color if is_hov else td.color)
            bw_px = max(1, int(round(rx1 - rx0)))
            bh_px = max(1, int(round(ry1 - ry0)))
            rc = exact_rect_coords(rx0, ry0, rx1, ry1)
            _expand_bbox(rx0, ry0, rx1, ry1)

            spr_raw = None
            if ":" in td.text and td.text.lower() != "ld_spac:white":
                spr_raw = get_sprite_image(td.text, allow_network=allow_network)

            if spr_raw is not None:
                simg = spr_raw.resize((bw_px, bh_px), Image.Resampling.BILINEAR)
                if td.text_size_x < 0:
                    simg = simg.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
                if td.text_size_y < 0:
                    simg = simg.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
                simg = _tint_multiply(simg, col)
                _blit_alpha(canvas, simg, int(round(rx0)), int(round(ry0)))
            elif (td.is_circle or td.text.lower() == "ld_beat:chit") and rc:
                # Honest GTA:SA LD_BEAT:chit fallback when offline & PNG not yet cached: 43/64 (67.2%) of TextSize
                pad_x = (rx1 - rx0) * (1.0 - CHIT_VIS_RATIO) * 0.5
                pad_y = (ry1 - ry0) * (1.0 - CHIT_VIS_RATIO) * 0.5
                crc = exact_rect_coords(rx0 + pad_x, ry0 + pad_y, rx1 - pad_x, ry1 - pad_y)
                if crc:
                    draw_base.ellipse(crc, fill=col)
            elif td.text.lower() == "ld_spac:white" and rc:
                draw_base.rectangle(rc, fill=col)
            elif rc:
                draw_base.rounded_rectangle(
                    rc,
                    radius=max(2, min(bw_px, bh_px) // 6),
                    fill=(max(35, col[0] // 3), max(45, col[1] // 3), max(60, col[2] // 3), min(col[3], 210)),
                    outline=(col[0], col[1], col[2], 210),
                    width=1,
                )

        elif td.font == 5:
            x0, y0 = td.x * sx, td.y * sy
            x1, y1 = x0 + td.text_size_x * sx, y0 + td.text_size_y * sy
            rx0, rx1, ry0, ry1 = min(x0, x1), max(x0, x1), min(y0, y1), max(y0, y1)
            rc = exact_rect_coords(rx0, ry0, rx1, ry1)
            _expand_bbox(rx0, ry0, rx1, ry1)
            bg = rgba_tuple(td.bg_color)
            if bg[3] > 0 and rc:
                draw_base.rectangle(rc, fill=bg)
            bw_px = max(2, int(round(rx1 - rx0)))
            bh_px = max(2, int(round(ry1 - ry0)))
            cutout = render_dff_preview(td.model, td.rot, td.zoom, td.veh_colors, size=256, allow_network=allow_network)
            for m_txd, m_tex in get_missing_textures(td.model):
                entry = (td.model, m_txd, m_tex)
                mlist = stats.setdefault("missing_textures", [])
                if entry not in mlist:
                    mlist.append(entry)
            if cutout is not None:
                mimg = cutout.resize((bw_px, bh_px), Image.Resampling.BILINEAR)
                if td.text_size_x < 0:
                    mimg = mimg.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
                if td.text_size_y < 0:
                    mimg = mimg.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
                is_hov = bool(hover_ids and hover_color is not None and td.selectable and (td.source_id in hover_ids or td.id_name in hover_ids))
                mimg = _tint_multiply(mimg, rgba_tuple(hover_color if is_hov else td.color))
                _blit_alpha(canvas, mimg, int(round(rx0)), int(round(ry0)))
            elif rc:
                draw_base.rounded_rectangle(
                    rc, radius=6, fill=(40, 56, 82, 130), outline=(96, 165, 250, 200), width=2
                )
                fnt = _load_ui_ttf(max(10, int(min(bw_px, bh_px) * 0.16)), bold=True)
                draw_base.text(((rx0 + rx1) / 2, (ry0 + ry1) / 2), f"3D #{td.model}", fill=(147, 197, 253, 255), font=fnt, anchor="mm")

    # Pass 2: Buffered CFont text glyphs (flushed after pool loop at gta:0x53EBB1)
    for idx, td in enumerate(all_tds):
        if td.font not in (0, 1, 2, 3) or td.text in ("", "_") or td.text.startswith("*"):
            continue
        x_px, y_px = td.x * sx, td.y * sy
        line_h_px = 9.0 * sy * td.letter_y
        is_hov = bool(hover_ids and hover_color is not None and td.selectable and (td.source_id in hover_ids or td.id_name in hover_ids))
        cur_col = rgba_tuple(hover_color if is_hov else td.color)
        tex_idx = 0 if td.font in (0, 2) else 1
        wlines = wrapped_lines_map[idx]
        wwidths = measured_widths[idx]

        for li, wline in enumerate(wlines):
            segs, cur_col = parse_line_segments(wline, cur_col)
            if not segs:
                continue
            ly_px = y_px + li * line_h_px
            w_px = wwidths[li] * sx
            if td.alignment == 2:
                _expand_bbox(x_px - w_px / 2, ly_px, x_px + w_px / 2, ly_px + line_h_px)
            elif td.alignment == 3:
                _expand_bbox(x_px - w_px, ly_px, x_px, ly_px + line_h_px)
            else:
                _expand_bbox(x_px, ly_px, x_px + w_px, ly_px + line_h_px)

            if tex_idx in atlases:
                _draw_atlas_line(canvas, tex_idx, segs, td, x_px, ly_px, sx, sy, encoding)
            else:
                d = ImageDraw.Draw(canvas)
                fnt = _load_ui_ttf(max(10, int(line_h_px * 0.85)), bold=(td.font in (2, 3)))
                anc = "mt" if td.alignment == 2 else ("rt" if td.alignment == 3 else "lt")
                d.text((x_px, ly_px), "".join(s for s, _ in segs), fill=segs[0][1], font=fnt, anchor=anc)

    out_preview.parent.mkdir(parents=True, exist_ok=True)
    canvas.convert("RGB").save(out_preview, compress_level=1)

    # 3x tight crop for sharp visual inspection
    crop_path: Optional[Path] = None
    if ui_max_x > ui_min_x and ui_max_y > ui_min_y:
        pad = 24
        cx0, cy0 = max(0, ui_min_x - pad), max(0, ui_min_y - pad)
        cx1, cy1 = min(W, ui_max_x + pad), min(H, ui_max_y + pad)
        cropped = canvas.convert("RGB").crop((cx0, cy0, cx1, cy1))
        if cropped.width < 900:
            scale = min(3, max(2, 900 // max(1, cropped.width)))
            cropped = cropped.resize((cropped.width * scale, cropped.height * scale), Image.Resampling.NEAREST)
        crop_path = out_preview.with_name(out_preview.stem + "_crop.png")
        cropped.save(crop_path, compress_level=1)

    # Optional debug overlay
    debug_written: Optional[Path] = None
    if out_debug is not None:
        dbg = canvas.copy()
        dd = ImageDraw.Draw(dbg, "RGBA")
        fnt_dbg = _load_ui_ttf(11, bold=True)
        for idx, td in enumerate(all_tds):
            if td.selectable:
                rect = compute_hitbox_px(td, W, H)
                if rect:
                    dd.rectangle(rect, outline=(250, 204, 21, 255), fill=(250, 204, 21, 35), width=2)
                    dd.text((rect[0] + 3, rect[1] + 2), f"HIT:{td.source_id or td.id_name}", fill=(250, 204, 21, 255), font=fnt_dbg)
            elif td.font == 5:
                rx0, ry0 = td.x * sx, td.y * sy
                rx1, ry1 = rx0 + td.text_size_x * sx, ry0 + td.text_size_y * sy
                rc = exact_rect_coords(min(rx0, rx1), min(ry0, ry1), max(rx0, rx1), max(ry0, ry1))
                if rc:
                    dd.rectangle(rc, outline=(56, 189, 248, 220), width=1)
                    rx, ry, rz = td.rot
                    dd.text((rc[0] + 3, rc[1] + 2), f"RT#{td.model} rot({rx:.0f},{ry:.0f},{rz:.0f}) z{td.zoom:.1f}", fill=(56, 189, 248, 255), font=fnt_dbg)
            elif td.font in (0, 1, 2, 3) and td.text not in ("", "_", "."):
                tx0, ty0, tx1, ty1 = measure_text_ink_v640(
                    td.text, td.font, td.letter_x, td.letter_y, td.alignment,
                    td.x, td.y, td.text_size_x, td.text_size_y, td.outline, td.shadow, td.proportional, encoding,
                )
                rc = exact_rect_coords(tx0 * sx, ty0 * sy, tx1 * sx, ty1 * sy)
                if rc:
                    dd.rectangle(rc, outline=(255, 255, 255, 220), width=1)

        # Telemetry bar
        dd.rectangle((0, 0, W, 24), fill=(10, 12, 18, 220))
        tele = (
            f"R5 Preview {W}x{H} ({res}) | Global:{stats['global_count']} Player:{stats['player_count']} "
            f"| Font4/5 Slots:{stats['font45_slots']}/200 | Hitboxes:{stats['selectable_count']} "
            f"| Err:{stats['errors']} Warn:{stats['warnings']} | FontAtlas:{'GTA-ATLAS' if atlases else 'TTF'}"
        )
        dd.text((10, 5), tele, fill=(226, 232, 240, 255), font=fnt_dbg)
        dbg.convert("RGB").save(out_debug, compress_level=1)
        debug_written = out_debug

    return out_preview, crop_path, debug_written


def _crop_ui_tile(img: Image.Image, target_w: int = 560) -> Image.Image:
    """Resize a cropped UI tile to a clean width for the 3-up contact sheet."""
    if img.width <= target_w:
        return img
    h = max(1, int(round(img.height * (target_w / img.width))))
    return img.resize((target_w, h), Image.Resampling.LANCZOS)


def render_contact_sheet(
    prims_720: Tuple[List[PrimitiveTD], List[PrimitiveTD]],
    prims_1080: Tuple[List[PrimitiveTD], List[PrimitiveTD]],
    out_sheet: Path,
    stats: Dict[str, Any],
    aspect: str = "16:9",
    encoding: str = "sanltd",
    out_diff: Optional[Path] = None,
    ref_image: Optional[Path] = None,
    allow_network: bool = False,
) -> Tuple[Path, Optional[Path]]:
    """Render ONE combined sheet: [Optional Reference] | 720p Night | 720p Day | 1080p Night."""
    import tempfile

    prev_img = Image.open(out_sheet).convert("RGB") if (out_diff and out_sheet.exists()) else None
    tiles: List[Tuple[str, Image.Image]] = []
    with tempfile.TemporaryDirectory() as tmp:
        td = Path(tmp)
        specs = [
            ("720p Night", prims_720, "720p", "night"),
            ("720p Day", prims_720, "720p", "day"),
            ("1080p Night", prims_1080, "1080p", "night"),
        ]
        for label, (gp, pp), res, bg in specs:
            p_png, c_png, _ = render_primitives(
                gp, pp, td / f"{res}_{bg}.png", None, stats, aspect=aspect, res=res, bg_mode=bg, encoding=encoding, allow_network=allow_network
            )
            src = Image.open(c_png if c_png and c_png.exists() else p_png).convert("RGB")
            tiles.append((label, _crop_ui_tile(src, target_w=540)))

    if ref_image and ref_image.exists():
        ref_src = Image.open(ref_image).convert("RGB")
        # Match height of the first preview tile for true 1:1 visual scale comparison
        target_h = tiles[0][1].height
        rw = max(1, int(round(ref_src.width * (target_h / max(1, ref_src.height)))))
        if rw > 540:
            ref_tile = _crop_ui_tile(ref_src, target_w=540)
        else:
            ref_tile = ref_src.resize((rw, target_h), Image.Resampling.LANCZOS)
        tiles.insert(0, ("Reference", ref_tile))

    pad = 12
    hdr_h = 22
    top_bar = 26
    # Use a compact 2x2 grid when 4 tiles (e.g. --ref + 3 resolutions) to maximize vision-token readability
    if len(tiles) == 4:
        col_w0 = max(tiles[0][1].width, tiles[2][1].width)
        col_w1 = max(tiles[1][1].width, tiles[3][1].width)
        row_h0 = max(tiles[0][1].height, tiles[1][1].height)
        row_h1 = max(tiles[2][1].height, tiles[3][1].height)
        total_w = col_w0 + col_w1 + pad * 3
        total_h = top_bar + hdr_h * 2 + row_h0 + row_h1 + pad * 3
        positions = [
            (pad, top_bar + pad),
            (pad * 2 + col_w0, top_bar + pad),
            (pad, top_bar + pad * 2 + hdr_h + row_h0),
            (pad * 2 + col_w0, top_bar + pad * 2 + hdr_h + row_h0),
        ]
    else:
        total_w = sum(t.width for _, t in tiles) + pad * (len(tiles) + 1)
        max_h = max(t.height for _, t in tiles)
        total_h = top_bar + hdr_h + max_h + pad * 2
        positions = []
        cx = pad
        for _, tile in tiles:
            positions.append((cx, top_bar + pad))
            cx += tile.width + pad

    sheet = Image.new("RGB", (total_w, total_h), (15, 18, 26))
    dr = ImageDraw.Draw(sheet)
    fnt = _load_ui_ttf(12, bold=True)
    dr.rectangle((0, 0, total_w, top_bar), fill=(10, 12, 18))
    dr.text(
        (pad, 6),
        f"slots {stats['font45_slots']}/200  gtd {stats['global_count']}/2048  ptd {stats['player_count']}/256  hit {stats['selectable_count']}  warn {stats['warnings']}",
        fill=(226, 232, 240),
        font=fnt,
    )

    for (label, tile), (px, py) in zip(tiles, positions):
        dr.text((px, py), label, fill=(148, 163, 184), font=fnt)
        sheet.paste(tile, (px, py + hdr_h))

    out_sheet.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_sheet, compress_level=1)

    diff_written: Optional[Path] = None
    if prev_img is not None and prev_img.size == sheet.size and out_diff is not None:
        diff = ImageChops.difference(prev_img, sheet)
        # Mask out top telemetry bar
        dd = ImageDraw.Draw(diff)
        dd.rectangle((0, 0, diff.width, top_bar + hdr_h), fill=(0, 0, 0))
        bb = diff.getbbox()
        if bb:
            mx0 = max(0, bb[0] - 24)
            my0 = max(top_bar, bb[1] - 24)
            mx1 = min(sheet.width, bb[2] + 24)
            my1 = min(sheet.height, bb[3] + 24)
            # Only emit diff if changed area is < 65% of the sheet
            if (mx1 - mx0) * (my1 - my0) < 0.65 * sheet.width * sheet.height:
                sheet.crop((mx0, my0, mx1, my1)).save(out_diff, compress_level=1)
                diff_written = out_diff

    return out_sheet, diff_written


def _draw_dashed_rect(
    draw: ImageDraw.ImageDraw,
    rect: Tuple[int, int, int, int],
    color: Tuple[int, int, int, int],
    dash: int = 6,
    gap: int = 4,
    width: int = 2,
) -> None:
    x0, y0, x1, y1 = rect
    for x in range(x0, x1, dash + gap):
        draw.line([(x, y0), (min(x + dash, x1), y0)], fill=color, width=width)
        draw.line([(x, y1), (min(x + dash, x1), y1)], fill=color, width=width)
    for y in range(y0, y1, dash + gap):
        draw.line([(x0, y), (x0, min(y + dash, y1))], fill=color, width=width)
        draw.line([(x1, y), (x1, min(y + dash, y1))], fill=color, width=width)


def render_inspect_tile(
    global_prims: List[PrimitiveTD],
    player_prims: List[PrimitiveTD],
    target_id: str,
    stats: Dict[str, Any],
    aspect: str = "16:9",
    encoding: str = "sanltd",
    px_per_u: int = 10,
    hover_color: Optional[int] = None,
) -> Optional[Image.Image]:
    """Render a zoomed-in 1u-grid diagnostic tile for a single component `target_id`."""
    import tempfile

    all_tds = global_prims + player_prims
    matched = [td for td in all_tds if td.source_id == target_id or td.id_name == target_id]
    if not matched:
        return None

    W, H = RES_TABLE["720p"].get(aspect, (1280, 720))
    sx, sy = W / 640.0, H / 448.0

    # Determine virtual bounding box of target_id
    vx0, vy0, vx1, vy1 = 640.0, 448.0, 0.0, 0.0
    elem_box: Optional[Tuple[float, float, float, float]] = None
    elem_pad: float = 0.0
    ink_boxes: List[Tuple[PrimitiveTD, Tuple[float, float, float, float]]] = []
    hit_boxes_v: List[Tuple[float, float, float, float]] = []

    for td in matched:
        if td.font in (4, 5) and td.text_size_x > 0 and td.text_size_y > 0:
            bx0, by0, bx1, by1 = td.x, td.y, td.x + td.text_size_x, td.y + td.text_size_y
            vx0, vy0, vx1, vy1 = min(vx0, bx0), min(vy0, by0), max(vx1, bx1), max(vy1, by1)
            if elem_box is None:
                elem_box = (bx0, by0, bx1, by1)
                elem_pad = float(td.meta.get("padding", 0.0))
        elif td.font in (0, 1, 2, 3) and td.text not in ("", "_", "."):
            ib = measure_text_ink_v640(
                td.text, td.font, td.letter_x, td.letter_y, td.alignment,
                td.x, td.y, td.text_size_x, td.text_size_y, td.outline, td.shadow, td.proportional, encoding,
            )
            ink_boxes.append((td, ib))
            vx0, vy0, vx1, vy1 = min(vx0, ib[0]), min(vy0, ib[1]), max(vx1, ib[2]), max(vy1, ib[3])
            if td.inside_box:
                bx0, by0, bx1, by1 = td.inside_box
                vx0, vy0, vx1, vy1 = min(vx0, bx0), min(vy0, by0), max(vx1, bx1), max(vy1, by1)
                if elem_box is None:
                    elem_box = td.inside_box
                    elem_pad = td.inside_pad
        if td.selectable:
            hr = compute_hitbox_px(td, W, H)
            if hr:
                hit_boxes_v.append((hr[0] / sx, hr[1] / sy, hr[2] / sx, hr[3] / sy))

    if vx1 <= vx0 or vy1 <= vy0:
        return None

    margin_u = 8.0
    rx0 = max(0.0, math.floor(vx0 - margin_u))
    ry0 = max(0.0, math.floor(vy0 - margin_u))
    rx1 = min(640.0, math.ceil(vx1 + margin_u))
    ry1 = min(448.0, math.ceil(vy1 + margin_u))

    # Render full 720p base and crop+scale to px_per_u
    with tempfile.TemporaryDirectory() as tmp:
        p_png, _, _ = render_primitives(global_prims, player_prims, Path(tmp) / "base.png", None, stats, aspect, "720p", "night", encoding)
        base_img = Image.open(p_png).convert("RGBA")

    tw = max(120, int(round((rx1 - rx0) * px_per_u)))
    th = max(80, int(round((ry1 - ry0) * px_per_u)))
    crop = base_img.crop((int(round(rx0 * sx)), int(round(ry0 * sy)), int(round(rx1 * sx)), int(round(ry1 * sy))))
    tile = crop.resize((tw, th), Image.Resampling.NEAREST)
    hdr_h = 26
    out = Image.new("RGBA", (tw, th + hdr_h), (12, 15, 22, 255))
    out.paste(tile, (0, hdr_h))
    dr = ImageDraw.Draw(out, "RGBA")
    fnt = _load_ui_ttf(11, bold=True)

    def _u2p(ux: float, uy: float) -> Tuple[int, int]:
        return (int(round((ux - rx0) * px_per_u)), hdr_h + int(round((uy - ry0) * px_per_u)))

    # Subtle 1u grid (every 4th line gently brighter so it never obscures the artwork)
    for gx in range(int(rx0), int(rx1) + 1):
        px = int(round((gx - rx0) * px_per_u))
        col = (255, 255, 255, 34) if gx % 4 == 0 else (255, 255, 255, 10)
        dr.line([(px, hdr_h), (px, hdr_h + th)], fill=col, width=1)
    for gy in range(int(ry0), int(ry1) + 1):
        py = hdr_h + int(round((gy - ry0) * px_per_u))
        col = (255, 255, 255, 34) if gy % 4 == 0 else (255, 255, 255, 10)
        dr.line([(0, py), (tw, py)], fill=col, width=1)

    # Blue: element frame; Green dashed: padding box
    if elem_box:
        p0, p1 = _u2p(elem_box[0], elem_box[1]), _u2p(elem_box[2], elem_box[3])
        dr.rectangle([p0[0], p0[1], p1[0], p1[1]], outline=(59, 130, 246, 255), width=2)
        if elem_pad > 0:
            pp0 = _u2p(elem_box[0] + elem_pad, elem_box[1] + elem_pad)
            pp1 = _u2p(elem_box[2] - elem_pad, elem_box[3] - elem_pad)
            if pp1[0] > pp0[0] and pp1[1] > pp0[1]:
                _draw_dashed_rect(dr, (pp0[0], pp0[1], pp1[0], pp1[1]), (34, 197, 94, 240))

    # Cyan: hitbox
    for hb in hit_boxes_v:
        h0, h1 = _u2p(hb[0], hb[1]), _u2p(hb[2], hb[3])
        dr.rectangle([h0[0] + 1, h0[1] + 1, h1[0] - 1, h1[1] - 1], outline=(56, 189, 248, 220), width=1)

    # White: real text ink; Red fill: out-of-bounds / padding violation
    margin_summary = ""
    for td, ib in ink_boxes:
        i0, i1 = _u2p(ib[0], ib[1]), _u2p(ib[2], ib[3])
        dr.rectangle([i0[0], i0[1], i1[0], i1[1]], outline=(255, 255, 255, 255), width=2)
        if td.inside_box:
            bx0, by0, bx1, by1 = td.inside_box
            pad = td.inside_pad
            ml, mr, mt, mb = ib[0] - bx0, bx1 - ib[2], ib[1] - by0, by1 - ib[3]
            margin_summary = f"L:{ml:.1f} R:{mr:.1f} T:{mt:.1f} B:{mb:.1f} (pad {pad:.0f})"
            if ml < pad - 0.3 or mr < pad - 0.3 or mt < pad - 0.3 or mb < pad - 0.3:
                dr.rectangle([i0[0], i0[1], i1[0], i1[1]], fill=(239, 68, 68, 95))
        if ib[0] < 0 or ib[1] < 0 or ib[2] > 640 or ib[3] > 448:
            dr.rectangle([i0[0], i0[1], i1[0], i1[1]], fill=(239, 68, 68, 110))

    # Header bar
    dr.rectangle((0, 0, tw, hdr_h), fill=(10, 12, 18, 255))
    hdr_txt = f"inspect:{target_id}  {margin_summary}".strip()
    dr.text((8, 6), hdr_txt, fill=(241, 245, 249, 255), font=fnt)
    normal_rgb = out.convert("RGB")

    if hover_color is None:
        return normal_rgb

    # Side-by-side Hover simulation (exact samp:0x100B3090 / 0x100B31A0 color swap)
    with tempfile.TemporaryDirectory() as tmp:
        h_png, _, _ = render_primitives(
            global_prims, player_prims, Path(tmp) / "hov.png", None, stats, aspect, "720p", "night", encoding,
            hover_ids={target_id}, hover_color=hover_color,
        )
        hov_img = Image.open(h_png).convert("RGBA")
    hcrop = hov_img.crop((int(round(rx0 * sx)), int(round(ry0 * sy)), int(round(rx1 * sx)), int(round(ry1 * sy))))
    htile = hcrop.resize((tw, th), Image.Resampling.NEAREST).convert("RGB")

    gap = 6
    combo = Image.new("RGB", (tw * 2 + gap, th + hdr_h), (10, 12, 18))
    combo.paste(normal_rgb, (0, 0))
    combo.paste(htile, (tw + gap, hdr_h))
    cdr = ImageDraw.Draw(combo)
    cdr.text((tw + gap + 8, 6), f"HOVER (0x{hover_color:08X})", fill=(74, 222, 128), font=fnt)
    return combo


def render_inspect_sheet(
    global_prims: List[PrimitiveTD],
    player_prims: List[PrimitiveTD],
    target_ids: List[str],
    out_path: Path,
    stats: Dict[str, Any],
    aspect: str = "16:9",
    encoding: str = "sanltd",
    hover_color: Optional[int] = None,
) -> Optional[Path]:
    tiles = [
        t for tid in target_ids
        if (t := render_inspect_tile(global_prims, player_prims, tid, stats, aspect, encoding, hover_color=hover_color)) is not None
    ]
    if not tiles:
        return None
    if len(tiles) == 1:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        tiles[0].save(out_path, compress_level=1)
        return out_path
    cols = min(2, len(tiles))
    rows = math.ceil(len(tiles) / cols)
    pad = 12
    cw = max(t.width for t in tiles)
    ch = max(t.height for t in tiles)
    sheet = Image.new("RGB", (cols * cw + pad * (cols + 1), rows * ch + pad * (rows + 1)), (15, 18, 26))
    for i, t in enumerate(tiles):
        r, c = divmod(i, cols)
        sheet.paste(t, (pad + c * (cw + pad), pad + r * (ch + pad)))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_path, compress_level=1)
    return out_path


def render_model_angles_sheet(
    model_id: int,
    out_path: Path,
    zoom: float = 1.0,
    veh_colors: Optional[Tuple[int, int]] = None,
    allow_network: bool = True,
    gta_path: Optional[Path] = None,
) -> Optional[Path]:
    """Render a 4x2 contact sheet of 8 distinct angles with rot/zoom captions for a Font 5 model."""
    from .dff3d import get_model_bounds, load_catalog

    bounds = get_model_bounds(model_id, allow_network=allow_network, gta_path=gta_path)
    if bounds is None:
        return None
    cat = load_catalog().get(model_id, ("", "", "o"))
    is_skin = cat[2] == "s" or (0 <= model_id <= 311)
    if is_skin:
        angles: List[Tuple[str, Tuple[float, float, float], float]] = [
            ("front", (0.0, 0.0, 0.0), zoom),
            ("right (+90Z)", (0.0, 0.0, 90.0), zoom),
            ("back (180Z)", (0.0, 0.0, 180.0), zoom),
            ("left (-90Z)", (0.0, 0.0, -90.0), zoom),
            ("3/4 L (-20Z)", (0.0, 0.0, -20.0), zoom),
            ("3/4 R (+20Z)", (0.0, 0.0, 20.0), zoom),
            ("iso FL", (-15.0, 0.0, -45.0), zoom),
            ("top (-90X)", (-90.0, 0.0, 0.0), zoom),
        ]
    else:
        angles = [
            ("front", (0.0, 0.0, 0.0), zoom),
            ("right (+90Z)", (0.0, 0.0, 90.0), zoom),
            ("back (180Z)", (0.0, 0.0, 180.0), zoom),
            ("left (-90Z)", (0.0, 0.0, -90.0), zoom),
            ("iso FL", (-15.0, 0.0, -45.0), zoom),
            ("iso FR", (-15.0, 0.0, 45.0), zoom),
            ("iso low", (-25.0, 0.0, -135.0), zoom),
            ("top (-90X)", (-90.0, 0.0, 0.0), zoom),
        ]
    tile_sz = 200
    pad = 10
    lbl_h = 28
    top_h = 30
    cols, rows = 4, 2
    W = cols * tile_sz + (cols + 1) * pad
    H = top_h + rows * (tile_sz + lbl_h) + (rows + 1) * pad

    sheet = Image.new("RGB", (W, H), (16, 20, 28))
    dr = ImageDraw.Draw(sheet)
    fnt = _load_ui_ttf(12, bold=True)
    fnt_sm = _load_ui_ttf(11, bold=False)

    sx, sy, sz = bounds["size"]
    rec = bounds["recommended_rot"]
    hdr = (
        f"Model #{model_id} ({cat[0]})  size=({sx:.2f} x {sy:.2f} x {sz:.2f})  "
        f"tris={bounds['tris']}  thinnest={bounds['thinnest_axis']} -> rot={list(rec)}"
    )
    dr.rectangle((0, 0, W, top_h), fill=(10, 13, 20))
    dr.text((pad, 7), hdr, fill=(226, 232, 240), font=fnt)

    for idx, (name, rot, zm) in enumerate(angles):
        r, c = divmod(idx, cols)
        x0 = pad + c * (tile_sz + pad)
        y0 = top_h + pad + r * (tile_sz + lbl_h + pad)
        bg = Image.new("RGBA", (tile_sz, tile_sz), (26, 32, 44, 255))
        img = render_dff_preview(model_id, rot, zoom=zm, veh_colors=veh_colors, size=tile_sz, allow_network=allow_network, gta_path=gta_path)
        clip_sides: List[str] = []
        if img is not None:
            bg.alpha_composite(img)
            import numpy as np
            al = np.asarray(img, dtype=np.uint8)[:, :, 3]
            ys, xs = np.nonzero(al > 0)
            if len(xs) > 0:
                if int(xs.min()) < 12:
                    clip_sides.append("L")
                if int((tile_sz - 1) - xs.max()) < 12:
                    clip_sides.append("R")
                if int(ys.min()) < 12:
                    clip_sides.append("T")
                if int((tile_sz - 1) - ys.max()) < 12:
                    clip_sides.append("B")
        sheet.paste(bg.convert("RGB"), (x0, y0))
        is_rec = tuple(float(v) for v in rot) == tuple(float(v) for v in rec)
        border_col = (239, 68, 68) if clip_sides else ((34, 197, 94) if is_rec else (51, 65, 85))
        dr.rectangle((x0, y0, x0 + tile_sz - 1, y0 + tile_sz - 1), outline=border_col, width=2 if (is_rec or clip_sides) else 1)
        if "L" in clip_sides:
            dr.line((x0 + 1, y0, x0 + 1, y0 + tile_sz - 1), fill=(239, 68, 68), width=3)
        if "R" in clip_sides:
            dr.line((x0 + tile_sz - 2, y0, x0 + tile_sz - 2, y0 + tile_sz - 1), fill=(239, 68, 68), width=3)
        if "T" in clip_sides:
            dr.line((x0, y0 + 1, x0 + tile_sz - 1, y0 + 1), fill=(239, 68, 68), width=3)
        if "B" in clip_sides:
            dr.line((x0, y0 + tile_sz - 2, x0 + tile_sz - 1, y0 + tile_sz - 2), fill=(239, 68, 68), width=3)
        clip_tag = f" [CLIP:{''.join(clip_sides)}]" if clip_sides else ""
        cap1 = f"{name}{' [REC]' if is_rec else ''}{clip_tag}"
        cap2 = f"rot=[{rot[0]:g}, {rot[1]:g}, {rot[2]:g}]  zoom={zm:g}"
        cap_col = (248, 113, 113) if clip_sides else ((134, 239, 172) if is_rec else (226, 232, 240))
        dr.text((x0 + 4, y0 + tile_sz + 2), cap1, fill=cap_col, font=fnt_sm)
        dr.text((x0 + 4, y0 + tile_sz + 14), cap2, fill=(148, 163, 184), font=fnt_sm)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_path, compress_level=1)
    return out_path


def render_annotated_preview(
    global_prims: List[PrimitiveTD],
    player_prims: List[PrimitiveTD],
    out_path: Path,
    stats: Dict[str, Any],
    aspect: str = "16:9",
    encoding: str = "sanltd",
) -> Path:
    """Set-of-Marks (DESIGN_MAP) annotated 720p preview with component `id` labels drawn directly on elements."""
    import tempfile

    W, H = RES_TABLE["720p"].get(aspect, (1280, 720))
    sx, sy = W / 640.0, H / 448.0
    all_tds = global_prims + player_prims

    with tempfile.TemporaryDirectory() as tmp:
        p_png, _, _ = render_primitives(global_prims, player_prims, Path(tmp) / "base.png", None, stats, aspect, "720p", "night", encoding)
        img = Image.open(p_png).convert("RGBA")

    boxes: Dict[str, List[float]] = {}
    kinds: Dict[str, str] = {}
    for td in all_tds:
        sid = td.source_id or td.id_name
        if td.font in (4, 5) and td.text_size_x != 0 and td.text_size_y != 0:
            x0, y0 = td.x * sx, td.y * sy
            x1, y1 = (td.x + td.text_size_x) * sx, (td.y + td.text_size_y) * sy
            bx0, by0, bx1, by1 = min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)
        elif td.font in (0, 1, 2, 3) and td.text not in ("", "_", "."):
            ib = measure_text_ink_v640(
                td.text, td.font, td.letter_x, td.letter_y, td.alignment,
                td.x, td.y, td.text_size_x, td.text_size_y, td.outline, td.shadow, td.proportional, encoding,
            )
            bx0, by0, bx1, by1 = ib[0] * sx, ib[1] * sy, ib[2] * sx, ib[3] * sy
        else:
            continue
        if sid not in boxes:
            boxes[sid] = [bx0, by0, bx1, by1]
            kinds[sid] = "btn" if td.selectable else ("text" if td.font in (0, 1, 2, 3) else "obj")
        else:
            b = boxes[sid]
            b[0], b[1], b[2], b[3] = min(b[0], bx0), min(b[1], by0), max(b[2], bx1), max(b[3], by1)
            if td.selectable:
                kinds[sid] = "btn"

    dr = ImageDraw.Draw(img, "RGBA")
    fnt = _load_ui_ttf(11, bold=True)
    placed_tags: List[Tuple[int, int, int, int]] = []

    for sid, (bx0, by0, bx1, by1) in boxes.items():
        k = kinds[sid]
        col = (34, 197, 94, 210) if k == "btn" else ((56, 189, 248, 190) if k == "text" else (148, 163, 184, 140))
        dr.rectangle((int(bx0), int(by0), int(bx1), int(by1)), outline=col, width=1)
        tw = max(24, len(sid) * 6 + 6)
        th = 13
        tx = max(2, min(W - tw - 2, int(bx0)))
        ty = max(2, min(H - th - 2, int(by0) - th if by0 > th + 4 else int(by0) + 1))
        for _ in range(4):
            if any(not (tx + tw < px0 or tx > px1 or ty + th < py0 or ty > py1) for px0, py0, px1, py1 in placed_tags):
                ty = min(H - th - 2, ty + th + 2)
            else:
                break
        placed_tags.append((tx, ty, tx + tw, ty + th))
        dr.rectangle((tx, ty, tx + tw, ty + th), fill=(10, 13, 20, 215), outline=col, width=1)
        dr.text((tx + 3, ty + 1), sid, fill=(248, 250, 252, 255), font=fnt)

    if boxes:
        ux0 = max(0, int(min(b[0] for b in boxes.values())) - 32)
        uy0 = max(0, int(min(b[1] for b in boxes.values())) - 32)
        ux1 = min(W, int(max(b[2] for b in boxes.values())) + 32)
        uy1 = min(H, int(max(b[3] for b in boxes.values())) + 32)
        img = img.crop((ux0, uy0, ux1, uy1))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(out_path, compress_level=1)
    return out_path
