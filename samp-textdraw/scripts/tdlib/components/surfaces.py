"""Surface & silhouette components (panel, rounded_panel, chamfered_panel, capsule, corner_brackets, divider, gradient_panel, ornament_strip, diagonal_stripe)."""

from typing import Any, Callable, Dict, List, Tuple

from ..geometry import (
    PawnMethodSpec,
    PrimitiveTD,
    chit_compensated_rect,
    measure_text_ink_v640,
    parse_color,
    sample_gradient,
    usebox_params,
)
from ..tokens import resolve_color_token
from . import register_component


@register_component("panel", min_w=6.0, min_h=6.0)
def expand_panel(comp: Dict[str, Any], tokens: Dict[str, Any], sw: int, sh: int, ratio: float, next_name: Callable[[str], str]) -> Tuple[List[PrimitiveTD], List[PawnMethodSpec]]:
    cname = comp.get("id", "panel")
    scope = comp.get("scope", "global")
    x, y, w, h = float(comp["x"]), float(comp["y"]), float(comp["w"]), float(comp["h"])
    bx, by, bw, ly = usebox_params(x, y, w, h, sw, sh)
    col = parse_color(resolve_color_token(comp.get("color", "$card"), tokens))
    return ([PrimitiveTD(
        id_name=next_name(cname), scope=scope, x=bx, y=by, text="_", font=1, alignment=1,
        letter_x=0.0, letter_y=ly, text_size_x=bw, color=0x00000000, use_box=1,
        box_color=col, bg_color=0x00000000, source_id=cname,
    )], [])


@register_component("divider", min_w=1.0, min_h=1.0)
def expand_divider(comp: Dict[str, Any], tokens: Dict[str, Any], sw: int, sh: int, ratio: float, next_name: Callable[[str], str]) -> Tuple[List[PrimitiveTD], List[PawnMethodSpec]]:
    cname = comp.get("id", "divider")
    col = parse_color(resolve_color_token(comp.get("color", "$border"), tokens))
    return ([PrimitiveTD(
        id_name=next_name(cname), scope=comp.get("scope", "global"),
        x=round(float(comp["x"]), 2), y=round(float(comp["y"]), 2), text="LD_SPAC:white", font=4,
        text_size_x=round(float(comp["w"]), 2), text_size_y=round(float(comp["h"]), 2),
        color=col, bg_color=0x00000000, source_id=cname,
    )], [])


@register_component("rounded_panel", min_w=16.0, min_h=16.0)
def expand_rounded_panel(comp: Dict[str, Any], tokens: Dict[str, Any], sw: int, sh: int, ratio: float, next_name: Callable[[str], str]) -> Tuple[List[PrimitiveTD], List[PawnMethodSpec]]:
    cname = comp.get("id", "rounded")
    scope = comp.get("scope", "global")
    x, y, w, h = float(comp["x"]), float(comp["y"]), float(comp["w"]), float(comp["h"])
    rx = min(float(comp.get("radius", 8.0)), w * 0.45, (h * 0.45) / ratio)
    ry = rx * ratio
    col = parse_color(resolve_color_token(comp.get("color", "$surface"), tokens))
    ov = 0.25
    out: List[PrimitiveTD] = []
    # Compensate LD_BEAT:chit transparent padding so visible corner circles join flush at all resolutions
    for tag, vx, vy in (("TL", x, y), ("TR", x + w - 2 * rx, y), ("BL", x, y + h - 2 * ry), ("BR", x + w - 2 * rx, y + h - 2 * ry)):
        cx, cy, ts_x, ts_y = chit_compensated_rect(vx, vy, 2 * rx, 2 * ry)
        out.append(PrimitiveTD(
            id_name=next_name(f"{cname}_{tag}"), scope=scope, x=cx, y=cy,
            text="LD_BEAT:chit", font=4, text_size_x=ts_x, text_size_y=ts_y,
            color=col, bg_color=0x00000000, source_id=cname, is_circle=True,
        ))
    # Use Font 4 LD_SPAC:white for core rects so they scale identically to LD_BEAT:chit across 720p/1080p/1440p (zero UseBox drift!)
    out.append(PrimitiveTD(
        id_name=next_name(f"{cname}_H"), scope=scope, x=round(x, 2), y=round(y + ry - ov, 2),
        text="LD_SPAC:white", font=4, text_size_x=round(w, 2), text_size_y=round(max(1.0, h - 2 * ry + 2 * ov), 2),
        color=col, bg_color=0x00000000, source_id=cname,
    ))
    out.append(PrimitiveTD(
        id_name=next_name(f"{cname}_V"), scope=scope, x=round(x + rx - ov, 2), y=round(y, 2),
        text="LD_SPAC:white", font=4, text_size_x=round(max(1.0, w - 2 * rx + 2 * ov), 2), text_size_y=round(h, 2),
        color=col, bg_color=0x00000000, source_id=cname,
    ))
    return (out, [])


@register_component("capsule", min_w=16.0, min_h=10.0)
def expand_capsule(comp: Dict[str, Any], tokens: Dict[str, Any], sw: int, sh: int, ratio: float, next_name: Callable[[str], str]) -> Tuple[List[PrimitiveTD], List[PawnMethodSpec]]:
    cname = comp.get("id", "capsule")
    scope = comp.get("scope", "global")
    x, y, w, h = float(comp["x"]), float(comp["y"]), float(comp["w"]), float(comp["h"])
    col = parse_color(resolve_color_token(comp.get("color", "$card"), tokens))
    rx = min(w / 2.0, (h / 2.0) / ratio)
    ov = 0.25
    lx, ly, lts_x, lts_y = chit_compensated_rect(x, y, 2 * rx, h)
    rx_p, ry_p, rts_x, rts_y = chit_compensated_rect(x + w - 2 * rx, y, 2 * rx, h)
    meta = {"warn_capsule_tall": (round(w, 1), round(h, 1))} if (h > 42.0 or w < h * 1.8) else {}
    out = [
        PrimitiveTD(id_name=next_name(f"{cname}_L"), scope=scope, x=lx, y=ly, text="LD_BEAT:chit", font=4, text_size_x=lts_x, text_size_y=lts_y, color=col, source_id=cname, is_circle=True),
        PrimitiveTD(id_name=next_name(f"{cname}_R"), scope=scope, x=rx_p, y=ry_p, text="LD_BEAT:chit", font=4, text_size_x=rts_x, text_size_y=rts_y, color=col, source_id=cname, is_circle=True),
        PrimitiveTD(
            id_name=next_name(f"{cname}_CORE"), scope=scope, x=round(x + rx - ov, 2), y=round(y, 2),
            text="LD_SPAC:white", font=4, text_size_x=round(max(1.0, w - 2 * rx + 2 * ov), 2), text_size_y=round(h, 2),
            color=col, bg_color=0x00000000, source_id=cname, meta=meta,
        ),
    ]
    return (out, [])


@register_component("chamfered_panel", min_w=20.0, min_h=16.0)
def expand_chamfered(comp: Dict[str, Any], tokens: Dict[str, Any], sw: int, sh: int, ratio: float, next_name: Callable[[str], str]) -> Tuple[List[PrimitiveTD], List[PawnMethodSpec]]:
    cname = comp.get("id", "chamfer")
    scope = comp.get("scope", "global")
    x, y, w, h = float(comp["x"]), float(comp["y"]), float(comp["w"]), float(comp["h"])
    cut = float(comp.get("cut", 8.0))
    cut_y = cut * ratio
    col = parse_color(resolve_color_token(comp.get("color", "$surface"), tokens))
    steps = max(2, min(4, int(comp.get("steps", 3))))
    out: List[PrimitiveTD] = []
    for s in range(steps):
        inset = cut * (steps - 1 - s) / max(1, steps - 1)
        sy_off = cut_y * s / steps
        sh_v = max(6.0, h - 2 * sy_off)
        bx, by, bw, ly = usebox_params(x + inset, y + sy_off, max(4.0, w - 2 * inset), sh_v, sw, sh)
        out.append(PrimitiveTD(
            id_name=next_name(f"{cname}_CH{s}"), scope=scope, x=bx, y=by, text="_", font=1,
            letter_x=0.0, letter_y=ly, text_size_x=bw, color=0x00000000, use_box=1,
            box_color=col, bg_color=0x00000000, source_id=cname,
        ))
    return (out, [])


@register_component("corner_brackets", min_w=24.0, min_h=24.0)
def expand_brackets(comp: Dict[str, Any], tokens: Dict[str, Any], sw: int, sh: int, ratio: float, next_name: Callable[[str], str]) -> Tuple[List[PrimitiveTD], List[PawnMethodSpec]]:
    cname = comp.get("id", "brackets")
    scope = comp.get("scope", "global")
    x, y, w, h = float(comp["x"]), float(comp["y"]), float(comp["w"]), float(comp["h"])
    arm = float(comp.get("arm", 12.0))
    arm_y = arm * ratio
    t = float(comp.get("thickness", 1.6))
    col = parse_color(resolve_color_token(comp.get("color", "$accent"), tokens))
    specs = [
        ("TL_H", x, y, arm, t), ("TL_V", x, y, t, arm_y),
        ("TR_H", x + w - arm, y, arm, t), ("TR_V", x + w - t, y, t, arm_y),
        ("BL_H", x, y + h - t, arm, t), ("BL_V", x, y + h - arm_y, t, arm_y),
        ("BR_H", x + w - arm, y + h - t, arm, t), ("BR_V", x + w - t, y + h - arm_y, t, arm_y),
    ]
    return ([
        PrimitiveTD(id_name=next_name(f"{cname}_{k}"), scope=scope, x=round(lx, 2), y=round(ly_p, 2), text="LD_SPAC:white", font=4, text_size_x=round(lw_v, 2), text_size_y=round(lh_v, 2), color=col, source_id=cname)
        for k, lx, ly_p, lw_v, lh_v in specs
    ], [])


@register_component("gradient_panel", min_w=12.0, min_h=6.0)
def expand_gradient(comp: Dict[str, Any], tokens: Dict[str, Any], sw: int, sh: int, ratio: float, next_name: Callable[[str], str]) -> Tuple[List[PrimitiveTD], List[PawnMethodSpec]]:
    cname = comp.get("id", "grad")
    scope = comp.get("scope", "global")
    x, y, w, h = float(comp["x"]), float(comp["y"]), float(comp["w"]), float(comp["h"])
    direction = comp.get("direction", "horizontal")
    steps = max(2, min(32, int(comp.get("steps", 10))))
    stops = [parse_color(resolve_color_token(c, tokens)) for c in comp["colors"]] if "colors" in comp else [
        parse_color(resolve_color_token(comp.get("color_start", "$accent"), tokens)),
        parse_color(resolve_color_token(comp.get("color_end", "$card"), tokens)),
    ]
    out: List[PrimitiveTD] = []
    for s in range(steps):
        col = sample_gradient(stops, s / max(1, steps - 1))
        if direction == "vertical":
            sh_v = h / steps
            bx, by, bw, ly = usebox_params(x, y + s * sh_v, w, sh_v + 0.3, sw, sh)
        else:
            sw_v = w / steps
            bx, by, bw, ly = usebox_params(x + s * sw_v, y, sw_v + 0.3, h, sw, sh)
        out.append(PrimitiveTD(
            id_name=next_name(f"{cname}_S{s}"), scope=scope, x=bx, y=by, text="_", font=1,
            letter_x=0.0, letter_y=ly, text_size_x=bw, color=0x00000000, use_box=1,
            box_color=col, bg_color=0x00000000, source_id=cname,
        ))
    return (out, [])


@register_component("ornament_strip", min_w=10.0, min_h=4.0)
def expand_ornament(comp: Dict[str, Any], tokens: Dict[str, Any], sw: int, sh: int, ratio: float, next_name: Callable[[str], str]) -> Tuple[List[PrimitiveTD], List[PawnMethodSpec]]:
    cname = comp.get("id", "orn")
    scope = comp.get("scope", "global")
    x, y = float(comp["x"]), float(comp["y"])
    count = max(2, min(16, int(comp.get("count", 6))))
    size = float(comp.get("size", 5.0))
    step = float(comp.get("step", size * 2.0))
    shape = comp.get("shape", "circle")
    col = parse_color(resolve_color_token(comp.get("color", "$border"), tokens))
    sp = "LD_BEAT:chit" if shape == "circle" else "LD_SPAC:white"
    return ([
        PrimitiveTD(id_name=next_name(f"{cname}_O{i}"), scope=scope, x=round(x + i * step, 2), y=round(y, 2), text=sp, font=4, text_size_x=round(size, 2), text_size_y=round(size * ratio, 2), color=col, source_id=cname, is_circle=(shape == "circle"))
        for i in range(count)
    ], [])


@register_component("diagonal_stripe", min_w=10.0, min_h=6.0)
def expand_diagonal(comp: Dict[str, Any], tokens: Dict[str, Any], sw: int, sh: int, ratio: float, next_name: Callable[[str], str]) -> Tuple[List[PrimitiveTD], List[PawnMethodSpec]]:
    cname = comp.get("id", "diag")
    scope = comp.get("scope", "global")
    x, y = float(comp["x"]), float(comp["y"])
    steps = max(3, min(12, int(comp.get("steps", 6))))
    dx, dy = float(comp.get("dx", 4.0)), float(comp.get("dy", 4.0))
    sw_v, sh_v = float(comp.get("strip_w", 6.0)), float(comp.get("strip_h", 2.4))
    col = parse_color(resolve_color_token(comp.get("color", "$accent"), tokens))
    return ([
        PrimitiveTD(id_name=next_name(f"{cname}_D{i}"), scope=scope, x=round(x + i * dx, 2), y=round(y + i * dy, 2), text="LD_SPAC:white", font=4, text_size_x=round(sw_v, 2), text_size_y=round(sh_v, 2), color=col, source_id=cname)
        for i in range(steps)
    ], [])


@register_component("badge", min_w=24.0, min_h=12.0)
def expand_badge(comp: Dict[str, Any], tokens: Dict[str, Any], sw: int, sh: int, ratio: float, next_name: Callable[[str], str]) -> Tuple[List[PrimitiveTD], List[PawnMethodSpec]]:
    """Compact pill badge with ink-centered label."""
    cname = comp.get("id", "badge")
    scope = comp.get("scope", "global")
    x, y, w, h = float(comp["x"]), float(comp["y"]), float(comp["w"]), float(comp["h"])
    col = parse_color(resolve_color_token(comp.get("color", "$accent"), tokens))
    tcol = parse_color(resolve_color_token(comp.get("text_color", "$accent_text"), tokens))
    label = str(comp.get("label", "NEW"))
    font = int(comp.get("font", 1))
    lx = float(comp.get("letter_x", 0.17))
    ly = float(comp.get("letter_y", 0.72))
    rx = min(w / 2.0, (h / 2.0) / ratio)
    ink = measure_text_ink_v640(label, font, lx, ly, 2, 0.0, 0.0, 0.0, 9999.0, 0, 0)
    lbl_x = (x + w / 2.0) - (ink[0] + ink[2]) / 2.0
    lbl_y = (y + h / 2.0) - (ink[1] + ink[3]) / 2.0
    lid = next_name(f"{cname}_LBL")
    lx_p, ly_p, lts_x, lts_y = chit_compensated_rect(x, y, 2 * rx, h)
    rx_p, ry_p, rts_x, rts_y = chit_compensated_rect(x + w - 2 * rx, y, 2 * rx, h)
    prims = [
        PrimitiveTD(id_name=next_name(f"{cname}_L"), scope=scope, x=lx_p, y=ly_p, text="LD_BEAT:chit", font=4, text_size_x=lts_x, text_size_y=lts_y, color=col, source_id=cname, is_circle=True),
        PrimitiveTD(id_name=next_name(f"{cname}_R"), scope=scope, x=rx_p, y=ry_p, text="LD_BEAT:chit", font=4, text_size_x=rts_x, text_size_y=rts_y, color=col, source_id=cname, is_circle=True),
        PrimitiveTD(id_name=next_name(f"{cname}_M"), scope=scope, x=round(x + rx - 0.25, 2), y=round(y, 2), text="LD_SPAC:white", font=4, text_size_x=round(max(2.0, w - 2 * rx + 0.5), 2), text_size_y=round(h, 2), color=col, source_id=cname),
        PrimitiveTD(id_name=lid, scope=scope, x=round(lbl_x, 2), y=round(lbl_y, 2), text=label, font=font, alignment=2, letter_x=lx, letter_y=ly, text_size_y=round(w - 4.0, 2), color=tcol, bg_color=0x00000088, source_id=cname, inside_box=(x, y, x + w, y + h), inside_pad=3.0),
    ]
    methods = [PawnMethodSpec(kind="set_text", name=cname, td_ids=[lid], params={"scope": scope})] if scope == "player" else []
    return (prims, methods)


@register_component("pips", min_w=12.0, min_h=4.0)
def expand_pips(comp: Dict[str, Any], tokens: Dict[str, Any], sw: int, sh: int, ratio: float, next_name: Callable[[str], str]) -> Tuple[List[PrimitiveTD], List[PawnMethodSpec]]:
    """Row of small indicator dots (steps, signal bars, pages)."""
    cname = comp.get("id", "pips")
    scope = comp.get("scope", "global")
    x, y = float(comp["x"]), float(comp["y"])
    count = max(2, min(12, int(comp.get("count", 5))))
    active = max(0, min(count, int(comp.get("active", 3))))
    size = float(comp.get("size", 4.0))
    gap = float(comp.get("gap", 3.0))
    ac = parse_color(resolve_color_token(comp.get("active_color", "$accent"), tokens))
    ic = parse_color(resolve_color_token(comp.get("inactive_color", "$track"), tokens))
    return ([
        PrimitiveTD(id_name=next_name(f"{cname}_{i}"), scope=scope, x=round(x + i * (size + gap), 2), y=round(y, 2), text="LD_BEAT:chit", font=4, text_size_x=round(size, 2), text_size_y=round(size * ratio, 2), color=(ac if i < active else ic), source_id=cname, is_circle=True)
        for i in range(count)
    ], [])


@register_component("rivets", min_w=16.0, min_h=12.0)
def expand_rivets(comp: Dict[str, Any], tokens: Dict[str, Any], sw: int, sh: int, ratio: float, next_name: Callable[[str], str]) -> Tuple[List[PrimitiveTD], List[PawnMethodSpec]]:
    """4 corner (or 6 with mid_edges=true) rivets/eyelets inside a panel/banner."""
    cname = comp.get("id", "rivets")
    scope = comp.get("scope", "global")
    x, y, w, h = float(comp["x"]), float(comp["y"]), float(comp["w"]), float(comp["h"])
    inset = float(comp.get("inset", 4.0))
    sz = float(comp.get("size", 3.2))
    sz_y = sz * ratio
    col = parse_color(resolve_color_token(comp.get("color", "$border"), tokens))
    pts = [
        (x + inset, y + inset),
        (x + w - inset - sz, y + inset),
        (x + inset, y + h - inset - sz_y),
        (x + w - inset - sz, y + h - inset - sz_y),
    ]
    if comp.get("mid_edges", False):
        mx = x + (w - sz) / 2.0
        pts.extend([(mx, y + inset), (mx, y + h - inset - sz_y)])
    return ([
        PrimitiveTD(id_name=next_name(f"{cname}_{i}"), scope=scope, x=round(px, 2), y=round(py, 2), text="LD_BEAT:chit", font=4, text_size_x=round(sz, 2), text_size_y=round(sz_y, 2), color=col, source_id=cname, is_circle=True)
        for i, (px, py) in enumerate(pts)
    ], [])
