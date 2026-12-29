"""Auto-layout engine (vstack, hstack, grid, spacer) + skeleton+slots resolver."""

import difflib
import json
import math
import re
from typing import Any, Dict, List, Set, Tuple

from .components import REGISTRY, expand_component
from .geometry import SKILL_ROOT, PawnMethodSpec, PrimitiveTD, measure_text_ink_v640
from .tokens import resolve_color_token, resolve_space_token, resolve_text_style

SKELETONS_DIR = SKILL_ROOT / "data" / "skeletons"


def load_skeleton(name: str) -> Dict[str, Any]:
    path = SKELETONS_DIR / f"{name}.json"
    if not path.exists():
        raise FileNotFoundError(f"Unknown skeleton '{name}' (expected {path})")
    return json.loads(path.read_text(encoding="utf-8"))


def _place_child(
    child: Dict[str, Any],
    cx: float,
    cy: float,
    cw: float,
    ch: float,
    ratio: float,
    tokens: Dict[str, Any],
) -> Dict[str, Any]:
    """Place a child component inside a layout cell, preserving square_16_9 for models/sprites."""
    placed = dict(child)
    ctype = placed.get("use") or placed.get("type", "raw")
    placed.setdefault("x", round(cx, 2))
    placed.setdefault("y", round(cy, 2))

    if ctype == "text":
        align = int(placed.get("alignment", 1))
        if align == 2:
            placed["x"] = round(cx + cw / 2.0, 2)
        elif align == 3:
            placed["x"] = round(cx + cw, 2)
        placed.setdefault("max_w", round(cw, 2))
        placed.setdefault("inside_box", [round(cx, 2), round(cy, 2), round(cx + cw, 2), round(cy + ch, 2)])
    elif ctype == "radial_arc":
        placed.setdefault("cx", round(cx + cw / 2.0, 2))
        placed.setdefault("cy", round(cy + ch / 2.0, 2))
        placed.setdefault("radius", round(min(cw, ch / ratio) * 0.42, 2))
    elif ctype == "divider":
        placed.setdefault("w", round(cw, 2))
        placed.setdefault("h", 1.2)
    elif ctype == "model" and placed.get("square_16_9", True):
        # Preserve exact visual 1:1 square on 16:9 inside cell
        fit_w = min(cw, ch / ratio)
        fit_h = fit_w * ratio
        if "w" not in placed:
            placed["w"] = round(fit_w, 2)
            placed["h"] = round(fit_h, 2)
            placed["x"] = round(cx + (cw - fit_w) / 2.0, 2)
            placed["y"] = round(cy + (ch - fit_h) / 2.0, 2)
        else:
            placed.setdefault("h", round(float(placed["w"]) * ratio, 2))
    elif ctype == "sprite" and placed.get("square_16_9", False):
        fit_w = min(cw, ch / ratio)
        fit_h = fit_w * ratio
        if "w" not in placed:
            placed["w"] = round(fit_w, 2)
            placed["h"] = round(fit_h, 2)
            placed["x"] = round(cx + (cw - fit_w) / 2.0, 2)
            placed["y"] = round(cy + (ch - fit_h) / 2.0, 2)
        else:
            placed.setdefault("h", round(float(placed["w"]) * ratio, 2))
    else:
        placed.setdefault("w", round(cw, 2))
        placed.setdefault("h", round(ch, 2))
    return placed


KNOWN_COMP_KEYS = {
    "use", "type", "id", "scope", "kind", "x", "y", "w", "h", "cx", "cy", "flex", "align_self",
    "padding", "gap", "cols", "children", "bg_color", "bg_style", "radius", "scale",
    "color", "text_color", "box_color", "fill_color", "track_color", "active_color",
    "inactive_color", "accent_color", "color_start", "color_end", "colors", "shadow_color",
    "text", "label", "title", "subtitle", "price", "text_style", "style", "font",
    "alignment", "letter_x", "letter_y", "text_size_x", "text_size_y", "max_w",
    "outline", "shadow", "proportional", "use_box", "selectable", "action", "fit",
    "sprite", "txd", "model", "view", "rot", "rot_offset", "zoom", "veh_colors", "square_16_9", "allow_flip", "note",
    "value", "segments", "start_angle", "end_angle", "start_deg", "end_deg", "thickness",
    "dot_size", "sloped", "use_sprite", "items", "cut", "steps", "direction", "arm", "thick",
    "count", "shape", "angle", "arc", "spacing", "shadow_offset", "allow_overlap",
    "in", "align", "valign", "below", "above", "right_of", "left_of",
    "align_left", "align_right", "align_center", "inside", "inside_box", "inside_pad",
    "border_color", "track_scope", "fill_scope", "active", "size", "inset", "mid_edges",
    "dx", "dy", "rising", "step", "strip_h", "strip_w",
}


def _check_unknown_keys(node: Dict[str, Any], layout_warnings: List[str]) -> None:
    cid = node.get("id") or node.get("use") or node.get("type") or "comp"
    for k in node.keys():
        if k.startswith("_"):
            continue
        if k not in KNOWN_COMP_KEYS:
            close = difflib.get_close_matches(k, KNOWN_COMP_KEYS, n=1, cutoff=0.6)
            hint = f" -> возможно, '{close[0]}'" if close else ""
            layout_warnings.append(f"{cid}: неизвестный ключ '{k}'{hint}")


def _layout_children(
    node: Dict[str, Any],
    tokens: Dict[str, Any],
    ratio: float,
    layout_warnings: List[str],
) -> List[Dict[str, Any]]:
    """Recursively flatten group / vstack / hstack / grid containers into positioned leaf components."""
    _check_unknown_keys(node, layout_warnings)
    ctype = node.get("use") or node.get("type", "raw")
    if ctype == "spacer":
        return []

    if ctype == "group":
        gid = str(node.get("id") or "group")
        gkind = str(node.get("kind") or "").lower()
        gx = float(node.get("x", 0.0))
        gy = float(node.get("y", 0.0))
        sc = float(node.get("scale", 1.0))
        out_g: List[Dict[str, Any]] = []
        for ch in node.get("children", []):
            c = dict(ch)
            c.setdefault("_group_id", gid)
            if gkind:
                c.setdefault("_group_kind", gkind)
            if "x" in c:
                c["x"] = round(gx + float(c["x"]) * sc, 2)
            if "y" in c:
                c["y"] = round(gy + float(c["y"]) * sc, 2)
            for k in ("w", "h", "max_w", "radius", "spacing", "arc", "dot_size", "cut", "arm", "thick"):
                if k in c:
                    c[k] = round(float(c[k]) * sc, 2)
            for k in ("padding", "gap"):
                if k in c:
                    c[k] = round(resolve_space_token(c[k], tokens, 4.0) * sc, 2)
            for k in ("letter_x", "letter_y"):
                if k in c:
                    c[k] = round(float(c[k]) * sc, 3)
            if "shadow_offset" in c and isinstance(c["shadow_offset"], list) and len(c["shadow_offset"]) == 2:
                c["shadow_offset"] = [round(float(c["shadow_offset"][0]) * sc, 2), round(float(c["shadow_offset"][1]) * sc, 2)]
            out_g.extend(_layout_children(c, tokens, ratio, layout_warnings))
        return out_g

    if ctype not in ("vstack", "hstack", "grid"):
        return [node]

    cid = node.get("id", ctype)
    x = float(node.get("x", 0.0))
    y = float(node.get("y", 0.0))
    w = float(node.get("w", 100.0))
    h = float(node.get("h", 100.0))
    pad = resolve_space_token(node.get("padding", 0.0), tokens, 0.0)
    gap = resolve_space_token(node.get("gap", "$md"), tokens, 6.0)
    children = node.get("children", [])
    out: List[Dict[str, Any]] = []

    if node.get("bg_color") or node.get("bg_style"):
        bg_comp: Dict[str, Any] = {
            "use": "rounded_panel" if float(node.get("radius", 0)) > 0 else "panel",
            "id": f"{cid}_bg",
            "scope": node.get("scope", "global"),
            "x": x,
            "y": y,
            "w": w,
            "h": h,
            "color": node.get("bg_color", resolve_color_token(node.get("bg_style"), tokens, "surface")),
        }
        if float(node.get("radius", 0)) > 0:
            bg_comp["radius"] = float(node["radius"])
        out.append(bg_comp)

    if not children:
        return out

    ix, iy = x + pad, y + pad
    iw, ih = max(1.0, w - 2.0 * pad), max(1.0, h - 2.0 * pad)

    if ctype == "vstack":
        fixed_h = sum(float(c["h"]) for c in children if "h" in c)
        gaps_h = gap * max(0, len(children) - 1)
        if fixed_h + gaps_h > ih + 0.5:
            over = round(fixed_h + gaps_h - ih, 1)
            layout_warnings.append(f"{cid}: переполнение vstack на +{over}u (дети {fixed_h + gaps_h:.1f}u > {ih:.1f}u) -> увеличить h на +{over} или уменьшить gap")
        flex_total = sum(float(c.get("flex", 1.0)) for c in children if "h" not in c)
        avail = max(0.0, ih - fixed_h - gaps_h)
        cur_y = iy
        for ch in children:
            ch_h = float(ch["h"]) if "h" in ch else (avail * float(ch.get("flex", 1.0)) / max(1e-6, flex_total))
            ch_w = float(ch["w"]) if "w" in ch else iw
            align_x = ch.get("align_self", "start")
            ch_x = ix + (iw - ch_w) / 2.0 if align_x == "center" else (ix + iw - ch_w if align_x == "end" else ix)
            placed = _place_child(ch, ch_x, cur_y, ch_w, ch_h, ratio, tokens)
            out.extend(_layout_children(placed, tokens, ratio, layout_warnings))
            cur_y += ch_h + gap

    elif ctype == "hstack":
        fixed_w = sum(float(c["w"]) for c in children if "w" in c)
        gaps_w = gap * max(0, len(children) - 1)
        if fixed_w + gaps_w > iw + 0.5:
            over = round(fixed_w + gaps_w - iw, 1)
            layout_warnings.append(f"{cid}: переполнение hstack на +{over}u (дети {fixed_w + gaps_w:.1f}u > {iw:.1f}u) -> увеличить w на +{over} или уменьшить gap")
        flex_total = sum(float(c.get("flex", 1.0)) for c in children if "w" not in c)
        avail = max(0.0, iw - fixed_w - gaps_w)
        cur_x = ix
        for ch in children:
            ch_w = float(ch["w"]) if "w" in ch else (avail * float(ch.get("flex", 1.0)) / max(1e-6, flex_total))
            ch_h = float(ch["h"]) if "h" in ch else ih
            placed = _place_child(ch, cur_x, iy, ch_w, ch_h, ratio, tokens)
            out.extend(_layout_children(placed, tokens, ratio, layout_warnings))
            cur_x += ch_w + gap

    elif ctype == "grid":
        cols = max(1, int(node.get("cols", 2)))
        rows = max(1, math.ceil(len(children) / cols))
        cell_w = (iw - gap * (cols - 1)) / cols
        cell_h = (ih - gap * (rows - 1)) / rows
        if cell_w < 8.0 or cell_h < 8.0:
            layout_warnings.append(f"{cid}: переполнение grid (ячейка {cell_w:.1f}x{cell_h:.1f}u < 8u) -> уменьшить cols или увеличить размер")
        for idx, ch in enumerate(children):
            r, c = divmod(idx, cols)
            cx = ix + c * (cell_w + gap)
            cy = iy + r * (cell_h + gap)
            placed = _place_child(ch, cx, cy, cell_w, cell_h, ratio, tokens)
            out.extend(_layout_children(placed, tokens, ratio, layout_warnings))

    return out


def _resolve_relative_positions(
    comps: List[Dict[str, Any]],
    tokens: Dict[str, Any],
    layout_errors: List[str],
) -> List[Dict[str, Any]]:
    """Resolve relative constraints (`in`, `below`, `above`, `right_of`, `left_of`, `align_left/right/center`) using real ink bounds."""
    rects: Dict[str, Tuple[float, float, float, float, float]] = {}  # id -> (x, y, w, h, pad)
    all_declared_ids = {str(c.get("id")) for c in comps if c.get("id")}
    out: List[Dict[str, Any]] = []

    def _missing_ref(cid: str, rel_key: str, target_id: str) -> None:
        if target_id in all_declared_ids:
            layout_errors.append(f"{cid}: '{rel_key}: {target_id}' ссылается на элемент ниже -> перенести '{target_id}' выше")
        else:
            close = difflib.get_close_matches(target_id, list(all_declared_ids), n=1, cutoff=0.5)
            hint = f" (возможно, '{close[0]}')" if close else ""
            layout_errors.append(f"{cid}: '{rel_key}: {target_id}' не найден{hint} -> исправить id")

    for raw in comps:
        c = dict(raw)
        ctype = c.get("use") or c.get("type", "raw")
        cid = c.get("id") or ctype

        # Compute ink-based intrinsic size for text if needed
        def _text_ink_origin() -> Tuple[float, float, float, float]:
            tc = resolve_text_style(c, tokens)
            return measure_text_ink_v640(
                str(tc.get("text", "")),
                int(tc.get("font", 1)),
                float(tc.get("letter_x", 0.22)),
                float(tc.get("letter_y", 1.05)),
                int(tc.get("alignment", 1)),
                0.0,
                0.0,
                9999.0,
                9999.0,
                int(tc.get("outline", 0)),
                int(tc.get("shadow", 0)),
            )

        # 1. Placement inside a parent (`in`: parent_id, `align`, `valign`)
        parent_id = c.get("in")
        if parent_id:
            if parent_id not in rects:
                _missing_ref(cid, "in", str(parent_id))
            else:
                px, py, pw, ph, ppad = rects[parent_id]
                pad = resolve_space_token(c.get("padding"), tokens, ppad) if "padding" in c else ppad
                align = str(c.get("align", "center")).lower()
                valign = str(c.get("valign", "middle")).lower()
                c["inside_box"] = [round(px, 2), round(py, 2), round(px + pw, 2), round(py + ph, 2)]
                c["inside_pad"] = pad
                if ctype == "text":
                    ink = _text_ink_origin()
                    iw, ih = ink[2] - ink[0], ink[3] - ink[1]
                    target_x0 = (px + pad) if align == "left" else ((px + pw - pad - iw) if align == "right" else (px + (pw - iw) / 2.0))
                    target_y0 = (py + pad) if valign == "top" else ((py + ph - pad - ih) if valign == "bottom" else (py + (ph - ih) / 2.0))
                    c["x"] = round(target_x0 - ink[0], 2)
                    c["y"] = round(target_y0 - ink[1], 2)
                else:
                    cw = float(c.get("w", pw - 2 * pad))
                    ch = float(c.get("h", ph - 2 * pad))
                    c["x"] = round((px + pad) if align == "left" else ((px + pw - pad - cw) if align == "right" else (px + (pw - cw) / 2.0)), 2)
                    c["y"] = round((py + pad) if valign == "top" else ((py + ph - pad - ch) if valign == "bottom" else (py + (ph - ch) / 2.0)), 2)

        # 2. Relative to a sibling (`below`, `above`, `right_of`, `left_of`, `align_left/right/center`)
        rel_gap = resolve_space_token(c.get("gap", "$sm"), tokens, 4.0)
        for rk in ("below", "above", "right_of", "left_of", "align_left", "align_right", "align_center"):
            if rk in c and c[rk] not in rects:
                _missing_ref(cid, rk, str(c[rk]))

        if "below" in c and c["below"] in rects:
            rx, ry, rw, rh, _ = rects[c["below"]]
            if ctype == "text":
                ink = _text_ink_origin()
                c["y"] = round(ry + rh + rel_gap - ink[1], 2)
            else:
                c["y"] = round(ry + rh + rel_gap, 2)
            c.setdefault("x", rx)
        if "above" in c and c["above"] in rects:
            rx, ry, rw, rh, _ = rects[c["above"]]
            if ctype == "text":
                ink = _text_ink_origin()
                c["y"] = round(ry - rel_gap - ink[3], 2)
            else:
                c["y"] = round(ry - rel_gap - float(c.get("h", 16.0)), 2)
            c.setdefault("x", rx)
        if "right_of" in c and c["right_of"] in rects:
            rx, ry, rw, rh, _ = rects[c["right_of"]]
            c["x"] = round(rx + rw + rel_gap, 2)
            c.setdefault("y", ry)
        if "left_of" in c and c["left_of"] in rects:
            rx, ry, rw, rh, _ = rects[c["left_of"]]
            c["x"] = round(rx - rel_gap - float(c.get("w", 20.0)), 2)
            c.setdefault("y", ry)

        if "align_left" in c and c["align_left"] in rects:
            rx, _, _, _, _ = rects[c["align_left"]]
            if ctype == "text":
                ink = _text_ink_origin()
                c["x"] = round(rx - ink[0], 2)
            else:
                c["x"] = round(rx, 2)
        if "align_right" in c and c["align_right"] in rects:
            rx, _, rw, _, _ = rects[c["align_right"]]
            if ctype == "text":
                ink = _text_ink_origin()
                c["x"] = round(rx + rw - ink[2], 2)
            else:
                c["x"] = round(rx + rw - float(c.get("w", 0.0)), 2)
        if "align_center" in c and c["align_center"] in rects:
            rx, _, rw, _, _ = rects[c["align_center"]]
            if ctype == "text":
                ink = _text_ink_origin()
                c["x"] = round(rx + rw / 2.0 - (ink[0] + ink[2]) / 2.0, 2)
            else:
                c["x"] = round(rx + (rw - float(c.get("w", 0.0))) / 2.0, 2)

        # Safe fallback coordinates so bad relative refs never crash with KeyError
        c.setdefault("x", 0.0)
        c.setdefault("y", 0.0)

        # Record rect for downstream siblings/children
        if c.get("id"):
            if ctype == "text":
                tc = resolve_text_style(c, tokens)
                ink = measure_text_ink_v640(
                    str(tc.get("text", "")), int(tc.get("font", 1)),
                    float(tc.get("letter_x", 0.22)), float(tc.get("letter_y", 1.05)),
                    int(tc.get("alignment", 1)), float(c["x"]), float(c["y"]),
                    9999.0, 9999.0, int(tc.get("outline", 0)), int(tc.get("shadow", 0)),
                )
                rects[c["id"]] = (ink[0], ink[1], max(1.0, ink[2] - ink[0]), max(1.0, ink[3] - ink[1]), 0.0)
            else:
                pad_v = resolve_space_token(c.get("padding", "$sm"), tokens, 4.0) if ctype in ("button", "panel", "rounded_panel", "chamfered_panel") else 0.0
                rects[c["id"]] = (float(c["x"]), float(c["y"]), float(c.get("w", 20.0)), float(c.get("h", 16.0)), pad_v)
        out.append(c)

    return out


def _expand_skeleton_slots(
    screen: Dict[str, Any],
    tokens: Dict[str, Any],
) -> List[Dict[str, Any]]:
    """Convert high-level skeleton + slots declaration into positioned components."""
    skel_name = screen.get("skeleton")
    if not skel_name:
        return []
    skel = load_skeleton(skel_name)
    out: List[Dict[str, Any]] = []

    # Optional frame background from skeleton (unless frame: false or islands)
    frame = skel.get("frame")
    if frame and screen.get("frame", True) is not False:
        silhouette = screen.get("silhouette", "panel")
        frame_comp: Dict[str, Any] = {
            "use": silhouette if silhouette in ("panel", "rounded_panel", "chamfered_panel", "capsule", "corner_brackets") else "panel",
            "id": "frame",
            "scope": "global",
            "x": frame["x"],
            "y": frame["y"],
            "w": frame["w"],
            "h": frame["h"],
            "color": screen.get("frame_color", "$surface"),
        }
        if silhouette == "rounded_panel":
            frame_comp["radius"] = float(screen.get("radius", 6.0))
        elif silhouette == "chamfered_panel":
            frame_comp["cut"] = float(screen.get("cut", 10.0))
            frame_comp["steps"] = int(screen.get("steps", 3))
        out.append(frame_comp)

        accent_pos = screen.get("accent_position", "top_bar")
        if screen.get("accent_bar", True) and accent_pos != "none":
            if accent_pos == "left_strip":
                out.append({
                    "use": "panel", "id": "accent", "scope": "global",
                    "x": frame["x"], "y": frame["y"], "w": 6.0, "h": frame["h"], "color": "$accent",
                })
            elif accent_pos == "corner_brackets":
                out.append({
                    "use": "corner_brackets", "id": "accent", "scope": "global",
                    "x": frame["x"], "y": frame["y"], "w": frame["w"], "h": frame["h"],
                    "arm": 14.0, "thick": 2.0, "color": "$accent",
                })
            elif accent_pos == "badge_pill":
                out.append({
                    "use": "capsule", "id": "accent", "scope": "global",
                    "x": frame["x"] + frame["w"] - 56.0, "y": frame["y"] - 8.0, "w": 48.0, "h": 14.0, "color": "$accent",
                })
            else:  # top_bar
                out.append({
                    "use": "panel", "id": "accent", "scope": "global",
                    "x": frame["x"], "y": frame["y"], "w": frame["w"], "h": 6.0, "color": "$accent",
                })

    # Expand user-supplied slots into skeleton slot rects
    skel_slots = skel.get("slots", {})
    user_slots = screen.get("slots", {})
    for slot_name, spec in user_slots.items():
        if slot_name not in skel_slots:
            raise ValueError(f"Unknown slot '{slot_name}' for skeleton '{skel_name}' (valid: {list(skel_slots.keys())})")
        rect = skel_slots[slot_name]
        items = spec if isinstance(spec, list) else [spec]
        for idx, item in enumerate(items):
            comp = dict(item)
            comp.setdefault("id", f"{slot_name}_{idx}" if len(items) > 1 else slot_name)
            comp.setdefault("x", rect["x"])
            comp.setdefault("y", rect["y"])
            comp.setdefault("w", rect["w"])
            comp.setdefault("h", rect["h"])
            out.append(comp)

    return out


_LAYOUT_TYPES = {"vstack", "hstack", "grid", "group", "spacer"}
_NUM_FIELDS = {
    "x", "y", "w", "h", "cx", "cy", "letter_x", "letter_y", "zoom", "radius", "scale",
    "value", "angle", "arc", "spacing", "outline", "shadow", "alignment", "font", "model",
    "count", "active", "segments", "steps", "text_size_x", "text_size_y", "max_w",
    "dot_size", "cut", "arm", "thick", "thickness", "size", "inset", "cols", "flex",
    "start_angle", "end_angle", "start_deg", "end_deg", "dx", "dy", "step", "strip_h", "strip_w",
}
_COLOR_FIELDS = {
    "color", "text_color", "bg_color", "box_color", "fill_color", "track_color",
    "border_color", "active_color", "inactive_color", "accent_color", "shadow_color",
    "color_start", "color_end",
}
_HEX_RE = re.compile(r"^(#[0-9A-Fa-f]{6}([0-9A-Fa-f]{2})?|0[xX][0-9A-Fa-f]{6,8})$")
_PREFIX_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")


def _is_finite_num(v: Any) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v))


def _validate_node_schema(
    node: Any,
    seen_ids: Set[str],
    layout_errors: List[str],
) -> bool:
    """Validate component types, colors, vectors, and IDs before expansion. Returns True if safe to expand."""
    if not isinstance(node, dict):
        layout_errors.append(f"компонент должен быть объектом, получено {type(node).__name__}")
        return False
    cid = str(node.get("id") or node.get("use") or node.get("type") or "comp")
    raw_id = node.get("id")
    if raw_id is not None:
        if not isinstance(raw_id, str) or not raw_id.strip():
            layout_errors.append(f"{cid}: 'id' должен быть непустой строкой")
            return False
        if raw_id in seen_ids:
            layout_errors.append(f"{raw_id}: дублирующийся id компонента")
            return False
        seen_ids.add(raw_id)

    ctype = node.get("use") or node.get("type")
    if ctype is not None:
        if not isinstance(ctype, str) or (ctype not in REGISTRY and ctype not in _LAYOUT_TYPES):
            close = difflib.get_close_matches(str(ctype), list(REGISTRY.keys()) + list(_LAYOUT_TYPES), n=1, cutoff=0.6)
            hint = f" -> возможно, '{close[0]}'" if close else ""
            layout_errors.append(f"{cid}: неизвестный компонент use='{ctype}'{hint}")
            return False

    ok = True
    for k in _NUM_FIELDS:
        if k in node and node[k] is not None and not _is_finite_num(node[k]):
            layout_errors.append(f"{cid}.{k}: ожидалось конечное число, получено {node[k]!r}")
            ok = False

    for rk in ("rot", "rot_offset"):
        if rk in node and node[rk] is not None:
            rv = node[rk]
            if not isinstance(rv, list) or len(rv) != 3 or not all(_is_finite_num(x) for x in rv):
                layout_errors.append(f"{cid}.{rk}: ожидался список из 3 чисел [rx, ry, rz], получено {rv!r}")
                ok = False

    if "veh_colors" in node and node["veh_colors"] is not None:
        vc = node["veh_colors"]
        if not isinstance(vc, list) or len(vc) != 2 or not all(isinstance(x, int) and not isinstance(x, bool) for x in vc):
            layout_errors.append(f"{cid}.veh_colors: ожидался список из 2 целых чисел [c1, c2], получено {vc!r}")
            ok = False

    for ck in _COLOR_FIELDS:
        if ck in node:
            cv = node[ck]
            if cv is None:
                layout_errors.append(f"{cid}.{ck}: цвет не может быть null (ожидается '#RRGGBBAA' или '$token')")
                ok = False
            elif isinstance(cv, str):
                s = cv.strip()
                if not s.startswith("$") and not _HEX_RE.match(s):
                    layout_errors.append(f"{cid}.{ck}: невалидный цвет '{cv}' (ожидается '#RRGGBB[AA]' или '$token')")
                    ok = False
            elif not isinstance(cv, int) or isinstance(cv, bool):
                layout_errors.append(f"{cid}.{ck}: невалидный тип цвета {type(cv).__name__}")
                ok = False

    if "children" in node:
        ch = node["children"]
        if not isinstance(ch, list):
            layout_errors.append(f"{cid}.children: ожидался список, получено {type(ch).__name__}")
            ok = False
        else:
            for sub in ch:
                if not _validate_node_schema(sub, seen_ids, layout_errors):
                    ok = False
    return ok


def resolve_screen(
    screen: Dict[str, Any],
    tokens: Dict[str, Any],
    screen_w: int = 1280,
    screen_h: int = 720,
) -> Tuple[List[PrimitiveTD], List[PrimitiveTD], List[PawnMethodSpec], List[str]]:
    """Expand a full screen JSON (skeleton+slots and/or components) into PrimitiveTD[] + PawnMethodSpec[]."""
    ratio = (screen_w / screen_h) / (640.0 / 448.0)
    layout_warnings: List[str] = []
    layout_errors: List[str] = []

    raw_prefix = screen.get("prefix")
    if raw_prefix is not None:
        if not isinstance(raw_prefix, str) or not _PREFIX_RE.match(raw_prefix):
            layout_errors.append(f"prefix '{raw_prefix}' должен быть валидным Pawn-идентификатором [A-Za-z_][A-Za-z0-9_]*")

    prefix = str(raw_prefix or screen.get("screen") or screen.get("name") or "UI").upper()
    prefix = "".join(c if c.isalnum() or c == "_" else "_" for c in prefix)

    raw_nodes: List[Dict[str, Any]] = []
    has_slots = bool(screen.get("skeleton") and screen.get("slots"))
    if has_slots:
        raw_nodes.extend(_expand_skeleton_slots(screen, tokens))

    comps_val = screen.get("components")
    if comps_val is not None:
        if not isinstance(comps_val, list):
            layout_errors.append(f"'components' должен быть списком, получено {type(comps_val).__name__}")
        else:
            raw_nodes.extend(comps_val)
    elif not has_slots:
        layout_errors.append("экран не содержит ни 'components', ни 'skeleton'+'slots'")

    seen_ids: Set[str] = set()
    valid_nodes: List[Dict[str, Any]] = []
    for node in raw_nodes:
        if _validate_node_schema(node, seen_ids, layout_errors):
            valid_nodes.append(node)

    flat_comps: List[Dict[str, Any]] = []
    for node in valid_nodes:
        flat_comps.extend(_layout_children(node, tokens, ratio, layout_warnings))
    flat_comps = _resolve_relative_positions(flat_comps, tokens, layout_errors)

    used_names: Dict[str, int] = {}

    def next_name(base: str) -> str:
        clean = "".join(c if c.isalnum() or c == "_" else "_" for c in base).upper()
        n = used_names.get(clean, 0)
        used_names[clean] = n + 1
        return f"TD_{prefix}_{clean}" if n == 0 else f"TD_{prefix}_{clean}_{n}"

    global_prims: List[PrimitiveTD] = []
    player_prims: List[PrimitiveTD] = []
    methods: List[PawnMethodSpec] = []
    warnings: List[str] = list(layout_warnings) + [f"ERR:{e}" for e in layout_errors]

    max_prim_object = 12
    group_prim_counts: Dict[str, int] = {}
    group_comp_types: Dict[str, Set[str]] = {}
    group_kinds: Dict[str, str] = {}

    for decl_idx, comp in enumerate(flat_comps):
        gid = comp.get("_group_id")
        if gid:
            group_comp_types.setdefault(gid, set()).add(str(comp.get("use") or comp.get("type") or "raw"))
            if comp.get("_group_kind"):
                group_kinds[gid] = str(comp["_group_kind"])
        prims, comp_methods = expand_component(comp, tokens, screen_w, screen_h, ratio, next_name)
        if gid:
            group_prim_counts[gid] = group_prim_counts.get(gid, 0) + len(prims)
        for p in prims:
            p.meta["decl_order"] = decl_idx
            if p.meta.get("warn_thin_usebox"):
                warnings.append(
                    f"{p.source_id or p.id_name}: UseBox h={p.meta['warn_thin_usebox']} < 6.0 (искажается на 1080p) -> использовать divider или h >= 6"
                )
            if p.meta.get("warn_capsule_tall"):
                cw_v, ch_v = p.meta["warn_capsule_tall"]
                warnings.append(
                    f"{p.source_id or p.id_name}: capsule ({cw_v}x{ch_v}) слишком высокая (нужно h <= 42 и w >= 1.8*h) -> использовать rounded_panel или chamfered_panel"
                )
            if p.meta.get("warn_steep_angle"):
                warnings.append(
                    f"{p.source_id or p.id_name}: наклон {p.meta['warn_steep_angle']:.0f}° > 12° -> буквы не поворачиваются, получится лесенка"
                )
            if p.scope == "player":
                player_prims.append(p)
            else:
                global_prims.append(p)
        methods.extend(comp_methods)

    for gid, pcount in group_prim_counts.items():
        gkind = group_kinds.get(gid, "")
        gtypes = group_comp_types.get(gid, set())
        is_prim_obj = gkind in ("icon", "emblem", "logo") or (not (gtypes & {"button", "model", "card_row"}))
        if is_prim_obj and pcount > max_prim_object:
            warnings.append(
                f"group '{gid}': {pcount} примитивов (> {max_prim_object}) -> упростить силуэт или заменить на модель/спрайт"
            )

    return global_prims, player_prims, methods, warnings
