"""Exact SA:MP 0.3.7-R5 & GTA:SA 1.0 US TextDraw geometry, fonts.dat widths, SanLtd encoding, and PrimitiveTD model."""

import json
import math
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

SKILL_ROOT = Path(__file__).resolve().parent.parent.parent
R5_DATA_PATH = SKILL_ROOT / "data" / "engine" / "r5.json"

ASPECT_16_9_RATIO = (16.0 / 9.0) / (640.0 / 448.0)  # 1.2444444...
# Exact visible circle fraction inside GTA:SA 64x64 LD_BEAT:chit texture (43/64 = 0.671875; 10.5px transparent padding per side)
CHIT_VIS_RATIO = 43.0 / 64.0


def chit_compensated_rect(vx: float, vy: float, vw: float, vh: float) -> Tuple[float, float, float, float]:
    """Return (td_x, td_y, text_size_x, text_size_y) so the VISIBLE circle of LD_BEAT:chit fills [vx..vx+vw] x [vy..vy+vh]."""
    ts_x = vw / CHIT_VIS_RATIO
    ts_y = vh / CHIT_VIS_RATIO
    return (
        round(vx - (ts_x - vw) * 0.5, 2),
        round(vy - (ts_y - vh) * 0.5, 2),
        round(ts_x, 2),
        round(ts_y, 2),
    )


RES_TABLE = {
    "720p": {"16:9": (1280, 720), "4:3": (960, 720)},
    "1080p": {"16:9": (1920, 1080), "4:3": (1440, 1080)},
    "1440p": {"16:9": (2560, 1440), "4:3": (1920, 1440)},
}


def _parse_custom_fonts_dat(dat_path: Path) -> Optional[Dict[str, Any]]:
    try:
        lines = dat_path.read_text(encoding="latin-1", errors="ignore").splitlines()
    except OSError:
        return None
    cur_font: Optional[int] = None
    props: Dict[int, List[int]] = {0: [], 1: []}
    unprop: Dict[int, int] = {0: 27, 1: 20}
    for raw in lines:
        s = raw.strip()
        if not s or s.startswith("#") or s.startswith(";"):
            continue
        if s.upper().startswith("[FONT_ID"):
            parts = s.strip("[]").split()
            cur_font = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else None
            continue
        if cur_font in (0, 1):
            if s.upper().startswith("UNPROP"):
                parts = s.split()
                if len(parts) > 1 and parts[1].isdigit():
                    unprop[cur_font] = int(parts[1])
            elif s[0].isdigit():
                for tok in s.split():
                    if tok.isdigit() and len(props[cur_font]) < 208:
                        props[cur_font].append(int(tok))
    if len(props[0]) < 128 or len(props[1]) < 128:
        return None
    return {"props": props, "unprop": unprop}


def load_r5_data() -> Dict[str, Any]:
    data = json.loads(R5_DATA_PATH.read_text(encoding="utf-8"))
    custom_dat = SKILL_ROOT / "assets" / "fonts" / "fonts.dat"
    if custom_dat.exists():
        parsed = _parse_custom_fonts_dat(custom_dat)
        if parsed:
            f = data["fonts"]
            f["meta"]["source"] = f"custom {custom_dat.name}"
            f["meta"]["unprop"]["0"] = parsed["unprop"][0]
            f["meta"]["unprop"]["2"] = parsed["unprop"][0]
            f["meta"]["unprop"]["1"] = parsed["unprop"][1]
            f["meta"]["unprop"]["3"] = parsed["unprop"][1]
            for entry in f["bytes"].values():
                for fi, tex in ((0, 0), (1, 1), (2, 0), (3, 1)):
                    g = entry[f"f{fi}"][0]
                    if 0 <= g < len(parsed["props"][tex]):
                        entry[f"f{fi}"][1] = parsed["props"][tex][g]
    return data


R5 = load_r5_data()
FONT_WIDTHS = R5["fonts"]
SANLTD_MAP: Dict[str, int] = R5["cyrillic"]["sanltd_map"]
KNOWN_TXDS: set = {
    item["sprite"].lower()
    for sec in ("shapes_and_ui", "hud_icons")
    for item in R5["txd"].get(sec, [])
}
_SPRITES_CAT_PATH = SKILL_ROOT / "data" / "sprites_catalog.json"
if _SPRITES_CAT_PATH.exists():
    try:
        KNOWN_TXDS.update(str(e["sprite"]).lower() for e in json.loads(_SPRITES_CAT_PATH.read_text(encoding="utf-8")))
    except Exception:
        pass

MODEL_VIEW_PRESETS: Dict[str, Tuple[float, float, float]] = {
    "iso": (-15.0, 0.0, -35.0),
    "iso_left": (-15.0, 0.0, -35.0),
    "iso_right": (-15.0, 0.0, 35.0),
    "vehicle": (-15.0, 0.0, -45.0),
    "skin": (0.0, 0.0, -20.0),
    "front": (0.0, 0.0, 0.0),
    "back": (0.0, 0.0, 180.0),
    "side_left": (0.0, 0.0, -90.0),
    "side_right": (0.0, 0.0, 90.0),
    "top": (-75.0, 0.0, 0.0),
}

_MODELS_INDEX_BY_ID: Optional[Dict[int, Dict[str, Any]]] = None


def _get_models_index() -> Dict[int, Dict[str, Any]]:
    global _MODELS_INDEX_BY_ID
    if _MODELS_INDEX_BY_ID is None:
        idx_path = SKILL_ROOT / "data" / "models_index.json"
        if idx_path.exists():
            items = json.loads(idx_path.read_text(encoding="utf-8"))
            _MODELS_INDEX_BY_ID = {int(it["id"]): it for it in items}
        else:
            _MODELS_INDEX_BY_ID = {}
    return _MODELS_INDEX_BY_ID


def resolve_model_rot_zoom(spec: Dict[str, Any], model_id: int) -> Tuple[Tuple[float, float, float], float]:
    """Resolve (rx, ry, rz) and zoom using explicit rot -> view preset -> models_index -> smart ID default, plus optional rot_offset."""
    idx_entry = _get_models_index().get(model_id)
    if "rot" in spec and spec["rot"] is not None:
        r = spec["rot"]
        rot = (float(r[0]), float(r[1]), float(r[2]))
    elif "view" in spec and str(spec["view"]).lower() in MODEL_VIEW_PRESETS:
        rot = MODEL_VIEW_PRESETS[str(spec["view"]).lower()]
    elif idx_entry and "rot" in idx_entry:
        r = idx_entry["rot"]
        rot = (float(r[0]), float(r[1]), float(r[2]))
    elif 0 <= model_id <= 311:
        rot = MODEL_VIEW_PRESETS["skin"]
    elif 400 <= model_id <= 611:
        rot = MODEL_VIEW_PRESETS["vehicle"]
    else:
        rot = MODEL_VIEW_PRESETS["iso"]

    if "rot_offset" in spec and spec["rot_offset"] is not None:
        off = spec["rot_offset"]
        rot = (rot[0] + float(off[0]), rot[1] + float(off[1]), rot[2] + float(off[2]))

    if "zoom" in spec and spec["zoom"] is not None:
        zoom = float(spec["zoom"])
    elif idx_entry and "zoom" in idx_entry:
        zoom = float(idx_entry["zoom"])
    else:
        zoom = 1.0 if (0 <= model_id <= 611) else 0.95

    return ((round(rot[0], 2), round(rot[1], 2), round(rot[2], 2)), round(zoom, 3))


@dataclass
class PrimitiveTD:
    """Lowest-level SA:MP 0.3.7-R5 TextDraw primitive. Validator, renderer, and Pawn emitter ONLY see this."""

    id_name: str
    scope: str  # "global" or "player"
    x: float
    y: float
    text: str
    font: int = 1
    alignment: int = 1
    letter_x: float = 0.25
    letter_y: float = 1.0
    text_size_x: float = 0.0
    text_size_y: float = 0.0
    color: int = 0xFFFFFFFF
    use_box: int = 0
    box_color: int = 0x00000000
    bg_color: int = 0x000000FF
    outline: int = 0
    shadow: int = 0
    proportional: int = 1
    selectable: int = 0
    model: int = 0
    rot: Tuple[float, float, float] = (0.0, 0.0, 0.0)
    zoom: float = 1.0
    veh_colors: Optional[Tuple[int, int]] = None
    action: Optional[str] = None
    source_id: str = ""
    inside_box: Optional[Tuple[float, float, float, float]] = None
    is_circle: bool = False
    is_visual_object: bool = False  # True for radial_arc dots, progress_bar fills, models
    allow_overlap: Any = False  # False, True, {"with": id, "max": 0.15}, or list of such dicts
    inside_pad: float = 0.0
    meta: Dict[str, Any] = field(default_factory=dict)


@dataclass
class PawnMethodSpec:
    """Declarative Pawn API method emitted by a component (SetText, SetBar, SetArc, etc.)."""

    kind: str  # "set_text", "set_bar", "set_arc"
    name: str
    td_ids: List[str]
    params: Dict[str, Any] = field(default_factory=dict)


def parse_color(val: Any, default: int = 0xFFFFFFFF) -> int:
    if val is None:
        return default
    if isinstance(val, int):
        return val & 0xFFFFFFFF
    s = str(val).strip()
    if s.startswith("#"):
        s = s[1:]
    elif s.lower().startswith("0x"):
        s = s[2:]
    if len(s) == 6:
        s += "FF"
    return int(s, 16) & 0xFFFFFFFF


def rgba_tuple(color: int) -> Tuple[int, int, int, int]:
    return ((color >> 24) & 0xFF, (color >> 16) & 0xFF, (color >> 8) & 0xFF, color & 0xFF)


def format_pawn_hex(color: int) -> str:
    return f"0x{color:08X}"


def lerp_color(c1: int, c2: int, t: float) -> int:
    t = max(0.0, min(1.0, t))
    r1, g1, b1, a1 = rgba_tuple(c1)
    r2, g2, b2, a2 = rgba_tuple(c2)
    return (
        ((int(round(r1 + (r2 - r1) * t)) & 0xFF) << 24)
        | ((int(round(g1 + (g2 - g1) * t)) & 0xFF) << 16)
        | ((int(round(b1 + (b2 - b1) * t)) & 0xFF) << 8)
        | (int(round(a1 + (a2 - a1) * t)) & 0xFF)
    )


def sample_gradient(colors: List[int], t: float) -> int:
    if not colors:
        return 0xFFFFFFFF
    if len(colors) == 1:
        return colors[0]
    t = max(0.0, min(1.0, t))
    scaled = t * (len(colors) - 1)
    idx = min(len(colors) - 2, int(scaled))
    return lerp_color(colors[idx], colors[idx + 1], scaled - idx)


def to_game_bytes(text: str, mode: str = "sanltd") -> List[int]:
    if mode == "rustext":
        mode = "sanltd"
    out: List[int] = []
    in_tilde = False
    for ch in text:
        if ch == "~":
            in_tilde = not in_tilde
            out.append(ord("~"))
            continue
        if in_tilde:
            code = ord(ch)
            out.append(code if code < 128 else ord("?"))
            continue
        if mode == "sanltd" and ch in SANLTD_MAP:
            out.append(SANLTD_MAP[ch])
        else:
            code = ord(ch)
            if 32 <= code <= 126:
                out.append(code)
            elif ch in ("—", "–"):
                out.append(ord("-"))
            elif ch in ("«", "»", "“", "”"):
                out.append(ord('"'))
            elif ch == "№":
                out.append(ord("#"))
            else:
                out.append(ord("?"))
    return out


def to_pawn_literal(text: str, mode: str = "sanltd") -> str:
    if mode == "rustext":
        escaped = text.replace("\\", "\\\\").replace('"', '\\"')
        return f'"{escaped}"'
    parts: List[str] = []
    for b in to_game_bytes(text, mode="sanltd"):
        if b == ord("\\"):
            parts.append("\\\\")
        elif b == ord('"'):
            parts.append('\\"')
        elif 32 <= b <= 126:
            parts.append(chr(b))
        else:
            parts.append(f"\\x{b:02X};")
    return '"' + "".join(parts) + '"'


def usebox_params(x: float, y: float, w: float, h: float, screen_w: int = 1280, screen_h: int = 720) -> Tuple[float, float, float, float]:
    """Compute exact (pos_x, pos_y, text_size_x, letter_y) for a 1-line UseBox='_' matching (x,y,w,h) at (screen_w,screen_h)."""
    sx = screen_w / 640.0
    sy = screen_h / 448.0
    pad_x = 4.0 / sx
    pad_y = 4.0 / sy
    ly = max(0.05, (h - 2.0 * pad_y) / 9.0)
    return (round(x + pad_x, 2), round(y + pad_y, 2), round(x + w - pad_x, 2), round(ly, 3))


def usebox_actual_height(letter_y: float, nlines: int, screen_h: int) -> float:
    """Actual UseBox visual height in 448-virtual units at a given real screen height."""
    sy = screen_h / 448.0
    return (8.0 / sy) + 9.0 * letter_y * max(1, nlines)


TILDE_SPECIAL_TAGS = {"u", "d", "<", ">", "]"}
TILDE_SPECIAL_WIDTH = 18.0


def measure_text_v640(
    text: str,
    font: int,
    letter_x: float,
    outline: int = 0,
    proportional: int = 1,
    encoding: str = "sanltd",
) -> List[float]:
    if font not in (0, 1, 2, 3):
        return [0.0]
    game_bytes = to_game_bytes(text, mode=encoding)
    unprop = FONT_WIDTHS["meta"]["unprop"][str(font)]
    table = FONT_WIDTHS["bytes"]
    fkey = f"f{font}"

    lines: List[float] = []
    cur_w = 0.0
    i = 0
    n = len(game_bytes)
    while i < n:
        b = game_bytes[i]
        if b == ord("~"):
            end = i + 1
            while end < n and game_bytes[end] != ord("~"):
                end += 1
            tag = bytes(game_bytes[i + 1 : end]).decode("ascii", errors="ignore").lower()
            if tag == "n":
                lines.append(cur_w)
                cur_w = 0.0
            elif tag in TILDE_SPECIAL_TAGS:
                cur_w += (TILDE_SPECIAL_WIDTH + (outline if outline > 0 else 0)) * letter_x
            i = end + 1 if end < n else n
            continue
        if proportional:
            entry = table.get(f"{b:02X}")
            w_raw = entry[fkey][1] if entry else unprop
        else:
            w_raw = unprop
        cur_w += (w_raw + (outline if outline > 0 else 0)) * letter_x
        i += 1
    lines.append(cur_w)
    return lines


def wrap_text_lines(
    text: str,
    font: int,
    letter_x: float,
    alignment: int,
    x: float,
    text_size_x: float,
    text_size_y: float,
    outline: int = 0,
    proportional: int = 1,
    encoding: str = "sanltd",
) -> List[str]:
    if font not in (0, 1, 2, 3) or text in ("", "_", "."):
        return [text]
    if alignment == 1 and text_size_x > 0:
        wrap_w = max(0.0, text_size_x - x)
    elif alignment == 2 and text_size_y > 0:
        wrap_w = text_size_y
    elif alignment == 3 and x > 0:
        wrap_w = x
    else:
        wrap_w = 1e9

    out_lines: List[str] = []
    for hline in text.replace("~N~", "~n~").split("~n~"):
        if not hline:
            out_lines.append("")
            continue
        words = hline.split(" ")
        cur = words[0]
        for w in words[1:]:
            cand = f"{cur} {w}"
            if measure_text_v640(cand, font, letter_x, outline, proportional, encoding)[0] <= wrap_w:
                cur = cand
            else:
                out_lines.append(cur)
                cur = w
        out_lines.append(cur)
    return out_lines


def compute_hitbox_px(td: PrimitiveTD, screen_w: int, screen_h: int) -> Optional[Tuple[int, int, int, int]]:
    sx = screen_w / 640.0
    sy = screen_h / 448.0
    T = math.trunc
    if td.font in (4, 5):
        x, y = td.x * sx, td.y * sy
        w, h = td.text_size_x * sx, td.text_size_y * sy
        return (T(x), T(y), T(x) + T(w), T(y) + T(h))
    if td.text == "":
        return None
    x, y = td.x * sx, td.y * sy
    w, h = td.text_size_x * sx, td.text_size_y * sx
    if td.alignment == 2:
        left = T(x - h / 2.0)
        return (left, T(y), left + T(h), T(y + h))
    if td.alignment == 3:
        return (T(2.0 * x - w), T(y), T(x), T(y + h))
    return (T(x), T(y), T(w), T(y + h))


def rects_overlap(a: Tuple[int, int, int, int], b: Tuple[int, int, int, int]) -> bool:
    if a[2] <= a[0] or a[3] <= a[1] or b[2] <= b[0] or b[3] <= b[1]:
        return False
    return not (a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1])


def overlap_fraction(
    a: Tuple[float, float, float, float],
    b: Tuple[float, float, float, float],
) -> float:
    """Return intersection area divided by min(area_a, area_b) in [0.0, 1.0]."""
    ix0 = max(a[0], b[0])
    iy0 = max(a[1], b[1])
    ix1 = min(a[2], b[2])
    iy1 = min(a[3], b[3])
    if ix1 <= ix0 or iy1 <= iy0:
        return 0.0
    inter = (ix1 - ix0) * (iy1 - iy0)
    area_a = max(1e-6, (a[2] - a[0]) * (a[3] - a[1]))
    area_b = max(1e-6, (b[2] - b[0]) * (b[3] - b[1]))
    return inter / min(area_a, area_b)


_INK_METRICS_CACHE: Optional[Dict[str, List[Optional[List[float]]]]] = None
_INK_CACHE_PATH = SKILL_ROOT / "cache" / "ink_metrics.json"


def get_glyph_ink_metrics() -> Dict[str, List[Optional[List[float]]]]:
    """Compute/load per-glyph ink bbox (ix0, iy0, ix1, iy1) in cell units [0..32] x [0..20] for tex 0 and tex 1."""
    global _INK_METRICS_CACHE
    if _INK_METRICS_CACHE is not None:
        return _INK_METRICS_CACHE

    p0 = SKILL_ROOT / "assets" / "fonts" / "font2.png"
    p1 = SKILL_ROOT / "assets" / "fonts" / "font1.png"
    if _INK_CACHE_PATH.exists():
        try:
            cached = json.loads(_INK_CACHE_PATH.read_text(encoding="utf-8"))
            mt0 = p0.stat().st_mtime if p0.exists() else 0.0
            mt1 = p1.stat().st_mtime if p1.exists() else 0.0
            if cached.get("mtimes") == [mt0, mt1]:
                _INK_METRICS_CACHE = cached["tex"]
                return _INK_METRICS_CACHE
        except Exception:
            pass

    from PIL import Image

    out: Dict[str, List[Optional[List[float]]]] = {"0": [None] * 208, "1": [None] * 208}
    for key, path in (("0", p0), ("1", p1)):
        if not path.exists():
            continue
        img = Image.open(path).convert("RGBA")
        alpha = img.split()[3]
        w, h = img.size
        cw = w / 16.0
        std_h = h / 12.8
        for g in range(1, 208):
            row, col = divmod(g, 16)
            x0 = int(round(col * cw))
            x1 = int(round((col + 1) * cw))
            y0 = int(round(row * std_h))
            y1 = h if row >= 12 else int(round((row + 1) * std_h))
            bb = alpha.crop((x0, y0, x1, y1)).point(lambda p: 255 if p > 18 else 0).getbbox()
            if bb:
                out[key][g] = [
                    round(bb[0] / cw * 32.0, 3),
                    round(bb[1] / std_h * 20.0, 3),
                    round(bb[2] / cw * 32.0, 3),
                    round(bb[3] / std_h * 20.0, 3),
                ]
    try:
        _INK_CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)
        _INK_CACHE_PATH.write_text(
            json.dumps({"mtimes": [p0.stat().st_mtime if p0.exists() else 0.0, p1.stat().st_mtime if p1.exists() else 0.0], "tex": out}),
            encoding="utf-8",
        )
    except OSError:
        pass
    _INK_METRICS_CACHE = out
    return out


def measure_text_ink_v640(
    text: str,
    font: int,
    letter_x: float,
    letter_y: float,
    alignment: int = 1,
    x: float = 0.0,
    y: float = 0.0,
    text_size_x: float = 640.0,
    text_size_y: float = 300.0,
    outline: int = 0,
    shadow: int = 0,
    proportional: int = 1,
    encoding: str = "sanltd",
) -> Tuple[float, float, float, float]:
    """Return exact visible ink bounds (left, top, right, bottom) in 640x448 units, including outline/shadow."""
    if font not in (0, 1, 2, 3) or text in ("", "_", "."):
        return (x, y, x, y)

    wlines = wrap_text_lines(text, font, letter_x, alignment, x, text_size_x, text_size_y, outline, proportional, encoding)
    metrics = get_glyph_ink_metrics()
    tex_key = "0" if font in (0, 2) else "1"
    ink_tbl = metrics.get(tex_key, [])
    table = FONT_WIDTHS["bytes"]
    unprop = FONT_WIDTHS["meta"]["unprop"][str(font)]
    fkey = f"f{font}"

    min_x, min_y = 1e9, 1e9
    max_x, max_y = -1e9, -1e9
    line_h = 9.0 * letter_y

    for li, line in enumerate(wlines):
        # Strip tilde tags for glyph measurement
        raw_bytes = to_game_bytes(line, mode=encoding)
        glyphs: List[Tuple[int, float]] = []
        total_w = 0.0
        i = 0
        n = len(raw_bytes)
        while i < n:
            b = raw_bytes[i]
            if b == ord("~"):
                end = i + 1
                while end < n and raw_bytes[end] != ord("~"):
                    end += 1
                tag = bytes(raw_bytes[i + 1 : end]).decode("ascii", errors="ignore").lower()
                if tag in TILDE_SPECIAL_TAGS:
                    adv = (TILDE_SPECIAL_WIDTH + (outline if outline > 0 else 0)) * letter_x
                    glyphs.append((-1, adv))
                    total_w += adv
                i = end + 1 if end < n else n
                continue
            entry = table.get(f"{b:02X}")
            g = entry[fkey][0] if entry else 0
            w_raw = (entry[fkey][1] if entry else unprop) if proportional else unprop
            adv = (w_raw + (outline if outline > 0 else 0)) * letter_x
            glyphs.append((g, adv))
            total_w += adv
            i += 1

        cur_x = (x - total_w / 2.0) if alignment == 2 else ((x - total_w) if alignment == 3 else x)
        ly_top = y + li * line_h

        for g, adv in glyphs:
            if g != 0:
                bb = ink_tbl[g] if (0 < g < len(ink_tbl)) else None
                if bb is not None:
                    gx0 = cur_x + bb[0] * letter_x
                    gy0 = ly_top + bb[1] * (letter_y * 0.5)
                    gx1 = cur_x + bb[2] * letter_x
                    gy1 = ly_top + bb[3] * (letter_y * 0.5)
                else:
                    # Fallback for special ~u~/~d~/~<~/~>~/~]~ symbols or absent atlas PNG
                    gx0, gy0 = cur_x, ly_top + 2.0 * letter_y
                    gx1, gy1 = cur_x + adv, ly_top + (9.0 * letter_y)
                min_x = min(min_x, gx0)
                min_y = min(min_y, gy0)
                max_x = max(max_x, gx1)
                max_y = max(max_y, gy1)
            cur_x += adv

    if min_x > max_x:
        return (x, y, x, y)

    # Expand by outline (all 4 sides) or shadow (right + bottom)
    if outline > 0:
        min_x -= outline
        min_y -= outline
        max_x += outline
        max_y += outline
    elif shadow > 0:
        max_x += shadow
        max_y += shadow

    return (round(min_x, 2), round(min_y, 2), round(max_x, 2), round(max_y, 2))
