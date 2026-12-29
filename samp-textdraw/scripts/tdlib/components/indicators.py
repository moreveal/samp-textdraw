"""Indicator components (progress_bar, radial_arc, segmented_bar) with auto-generated SetValue / SetArc Pawn methods."""

import math
from typing import Any, Callable, Dict, List, Tuple

from ..geometry import (
    PawnMethodSpec,
    PrimitiveTD,
    parse_color,
    sample_gradient,
    usebox_params,
)
from ..tokens import resolve_color_token
from . import register_component


@register_component("progress_bar", min_w=16.0, min_h=3.0)
def expand_progress_bar(comp: Dict[str, Any], tokens: Dict[str, Any], sw: int, sh: int, ratio: float, next_name: Callable[[str], str]) -> Tuple[List[PrimitiveTD], List[PawnMethodSpec]]:
    """3-layer progress2-style bar: optional border (global) + track (global) + fill (player)."""
    cname = comp.get("id", "bar")
    x, y, w, h = float(comp["x"]), float(comp["y"]), float(comp["w"]), float(comp["h"])
    val = max(0.0, min(1.0, float(comp.get("value", 0.65))))
    track_col = parse_color(resolve_color_token(comp.get("track_color", "$border"), tokens))
    fill_col = parse_color(resolve_color_token(comp.get("fill_color", "$accent"), tokens))
    border_col = parse_color(resolve_color_token(comp["border_color"], tokens)) if "border_color" in comp else None
    track_scope = comp.get("track_scope", "global")
    fill_scope = comp.get("fill_scope", "player")
    use_sprite = bool(comp.get("use_sprite", h < 6.0))

    prims: List[PrimitiveTD] = []
    ix, iy, iw, ih = x, y, w, h
    if border_col is not None:
        bx_in, by_in = 1.2, 1.0  # progress2 inset constants
        if use_sprite:
            prims.append(PrimitiveTD(id_name=next_name(f"{cname}_BG"), scope=track_scope, x=round(x, 2), y=round(y, 2), text="LD_SPAC:white", font=4, text_size_x=round(w, 2), text_size_y=round(h, 2), color=border_col, source_id=cname))
        else:
            bx, by, bw, bly = usebox_params(x, y, w, h, sw, sh)
            prims.append(PrimitiveTD(id_name=next_name(f"{cname}_BG"), scope=track_scope, x=bx, y=by, text="_", font=1, letter_x=0.0, letter_y=bly, text_size_x=bw, color=0x00000000, use_box=1, box_color=border_col, bg_color=0x00000000, source_id=cname))
        ix, iy, iw, ih = x + bx_in, y + by_in, max(4.0, w - 2.0 * bx_in), max(2.0, h - 2.0 * by_in)

    track_id = next_name(f"{cname}_TRACK")
    fill_id = next_name(f"{cname}_FILL")
    fw_raw = max(1.0, iw * val)

    if use_sprite:
        prims.append(PrimitiveTD(id_name=track_id, scope=track_scope, x=round(ix, 2), y=round(iy, 2), text="LD_SPAC:white", font=4, text_size_x=round(iw, 2), text_size_y=round(ih, 2), color=track_col, source_id=cname))
        prims.append(PrimitiveTD(id_name=fill_id, scope=fill_scope, x=round(ix, 2), y=round(iy, 2), text="LD_SPAC:white", font=4, text_size_x=round(fw_raw, 2), text_size_y=round(ih, 2), color=fill_col, source_id=cname, is_visual_object=True))
    else:
        tx, ty, tw, tly = usebox_params(ix, iy, iw, ih, sw, sh)
        fx, _, fw, _ = usebox_params(ix, iy, max(2.0, fw_raw), ih, sw, sh)
        prims.append(PrimitiveTD(id_name=track_id, scope=track_scope, x=tx, y=ty, text="_", font=1, letter_x=0.0, letter_y=tly, text_size_x=tw, color=0x00000000, use_box=1, box_color=track_col, bg_color=0x00000000, source_id=cname))
        prims.append(PrimitiveTD(id_name=fill_id, scope=fill_scope, x=fx, y=ty, text="_", font=1, letter_x=0.0, letter_y=tly, text_size_x=fw, color=0x00000000, use_box=1, box_color=fill_col, bg_color=0x00000000, source_id=cname, is_visual_object=True))

    methods = []
    if fill_scope == "player":
        methods.append(PawnMethodSpec(kind="set_bar", name=cname, td_ids=[fill_id], params={"x": ix, "w": iw, "h": ih, "use_sprite": use_sprite}))
    return (prims, methods)


@register_component("radial_arc", min_w=32.0, min_h=24.0)
def expand_radial_arc(comp: Dict[str, Any], tokens: Dict[str, Any], sw: int, sh: int, ratio: float, next_name: Callable[[str], str]) -> Tuple[List[PrimitiveTD], List[PawnMethodSpec]]:
    cname = comp.get("id", "arc")
    x, y = float(comp.get("x", 0.0)), float(comp.get("y", 0.0))
    w, h = float(comp.get("w", 80.0)), float(comp.get("h", 80.0))
    cx = float(comp.get("cx", x + w / 2.0))
    cy = float(comp.get("cy", y + h / 2.0))
    radius = float(comp.get("radius", min(w, h / ratio) * 0.42))
    start_deg = float(comp.get("start_angle", comp.get("start_deg", 180.0)))
    end_deg = float(comp.get("end_angle", comp.get("end_deg", 360.0)))
    segments = max(4, min(48, int(comp.get("segments", 18))))
    thickness = float(comp.get("thickness", comp.get("dot_size", 6.5)))
    style = comp.get("style", "chit")
    value = max(0.0, min(1.0, float(comp.get("value", 0.72))))
    inactive_col = parse_color(resolve_color_token(comp.get("inactive_color", "$border"), tokens))
    if "colors" in comp:
        stops = [parse_color(resolve_color_token(c, tokens)) for c in comp["colors"]]
    elif "active_color" in comp:
        ac = parse_color(resolve_color_token(comp["active_color"], tokens))
        stops = [ac, ac]
    else:
        stops = [
            parse_color(resolve_color_token(comp.get("color_start", "$success"), tokens)),
            parse_color(resolve_color_token(comp.get("color_end", "$danger"), tokens)),
        ]
    active_n = int(round(value * segments))
    arc_scope = comp.get("scope", "player")

    prims: List[PrimitiveTD] = []
    seg_ids: List[str] = []
    active_cols: List[int] = []
    for i in range(segments):
        t = i / max(1, segments - 1)
        rad = math.radians(start_deg + (end_deg - start_deg) * t)
        px = cx + radius * math.cos(rad)
        py = cy + (radius * ratio) * math.sin(rad)
        acol = sample_gradient(stops, t)
        cur_col = acol if i < active_n else inactive_col
        sid = next_name(f"{cname}_SEG{i}")
        seg_ids.append(sid)
        active_cols.append(acol)

        if style == "dots":
            lx, ly = round(thickness * 0.075, 3), round(thickness * 0.24, 3)
            prims.append(PrimitiveTD(
                id_name=sid, scope=arc_scope, x=round(px, 2), y=round(py - (9.0 * ly) * 0.62, 2),
                text=".", font=1, alignment=2, letter_x=lx, letter_y=ly, text_size_y=round(thickness * 2.0, 2),
                color=cur_col, bg_color=0x00000000, source_id=cname,
            ))
        else:
            dw, dh = thickness, thickness * ratio
            prims.append(PrimitiveTD(
                id_name=sid, scope=arc_scope, x=round(px - dw / 2.0, 2), y=round(py - dh / 2.0, 2),
                text="LD_BEAT:chit", font=4, text_size_x=round(dw, 2), text_size_y=round(dh, 2),
                color=cur_col, bg_color=0x00000000, source_id=cname, is_circle=True, is_visual_object=True,
            ))

    methods = []
    if arc_scope == "player":
        methods.append(PawnMethodSpec(kind="set_arc", name=cname, td_ids=seg_ids, params={"active_colors": active_cols, "inactive_color": inactive_col}))
    return (prims, methods)


@register_component("segmented_bar", min_w=24.0, min_h=6.0)
def expand_segmented_bar(comp: Dict[str, Any], tokens: Dict[str, Any], sw: int, sh: int, ratio: float, next_name: Callable[[str], str]) -> Tuple[List[PrimitiveTD], List[PawnMethodSpec]]:
    cname = comp.get("id", "segbar")
    x, y, w, h = float(comp["x"]), float(comp["y"]), float(comp["w"]), float(comp["h"])
    segs = max(3, min(24, int(comp.get("segments", 10))))
    gap_s = float(comp.get("gap", 2.0))
    val = max(0.0, min(1.0, float(comp.get("value", 0.7))))
    rising = bool(comp.get("rising", False))
    inactive_col = parse_color(resolve_color_token(comp.get("inactive_color", "$border"), tokens))
    stops = [parse_color(resolve_color_token(c, tokens)) for c in comp["colors"]] if "colors" in comp else [
        parse_color(resolve_color_token(comp.get("color_start", "$success"), tokens)),
        parse_color(resolve_color_token(comp.get("color_end", "$danger"), tokens)),
    ]
    seg_w = (w - gap_s * (segs - 1)) / segs
    active_n = int(round(val * segs))
    seg_scope = comp.get("scope", "player")
    prims: List[PrimitiveTD] = []
    seg_ids: List[str] = []
    active_cols: List[int] = []
    for i in range(segs):
        t = i / max(1, segs - 1)
        acol = sample_gradient(stops, t)
        col = acol if i < active_n else inactive_col
        sh_v = max(6.0, h * (0.45 + 0.55 * t)) if rising else max(6.0, h)
        bx, by, bw, ly = usebox_params(x + i * (seg_w + gap_s), y + (h - sh_v), seg_w, sh_v, sw, sh)
        sid = next_name(f"{cname}_B{i}")
        seg_ids.append(sid)
        active_cols.append(acol)
        prims.append(PrimitiveTD(
            id_name=sid, scope=seg_scope, x=bx, y=by, text="_", font=1, letter_x=0.0, letter_y=ly,
            text_size_x=bw, color=0x00000000, use_box=1, box_color=col, bg_color=0x00000000,
            source_id=cname, is_visual_object=True, meta={"vis_box": (x + i * (seg_w + gap_s), y + (h - sh_v), x + i * (seg_w + gap_s) + seg_w, y + h)},
        ))
    methods = []
    if seg_scope == "player":
        methods.append(PawnMethodSpec(kind="set_arc", name=cname, td_ids=seg_ids, params={"active_colors": active_cols, "inactive_color": inactive_col, "use_box": True}))
    return (prims, methods)
