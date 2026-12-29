"""Media & text components (text, sprite, model, card_row, raw)."""

import math
from typing import Any, Callable, Dict, List, Tuple

from ..geometry import (
    PawnMethodSpec,
    PrimitiveTD,
    measure_text_ink_v640,
    measure_text_v640,
    parse_color,
    resolve_model_rot_zoom,
)
from ..tokens import resolve_color_token, resolve_space_token, resolve_text_style
from . import register_component


@register_component("text", min_w=8.0, min_h=6.0)
def expand_text(comp: Dict[str, Any], tokens: Dict[str, Any], sw: int, sh: int, ratio: float, next_name: Callable[[str], str]) -> Tuple[List[PrimitiveTD], List[PawnMethodSpec]]:
    comp = resolve_text_style(comp, tokens)
    cname = comp.get("id", "txt")
    scope = comp.get("scope", "global")
    align = int(comp.get("alignment", 1))
    font = int(comp.get("font", 1))
    text = str(comp.get("text", ""))
    lx = float(comp.get("letter_x", 0.22))
    ly = float(comp.get("letter_y", 1.05))
    outline = int(comp.get("outline", 0))
    shadow = int(comp.get("shadow", 0))
    x = float(comp["x"])
    y = float(comp["y"])
    ib_raw = comp.get("inside_box")
    inside_box = tuple(float(v) for v in ib_raw) if ib_raw and len(ib_raw) == 4 else None
    inside_pad = float(comp.get("inside_pad", 0.0))
    meta: Dict[str, Any] = {"inside": comp["inside"]} if "inside" in comp else {}

    # Optional fit: "shrink" inside container
    if str(comp.get("fit", "")).lower() == "shrink" and inside_box is not None:
        avail_w = max(2.0, (inside_box[2] - inside_box[0]) - 2.0 * inside_pad)
        avail_h = max(2.0, (inside_box[3] - inside_box[1]) - 2.0 * inside_pad)
        ink = measure_text_ink_v640(text, font, lx, ly, align, 0.0, 0.0, 9999.0, 9999.0, outline, shadow)
        iw, ih = max(0.01, ink[2] - ink[0]), max(0.01, ink[3] - ink[1])
        if iw > avail_w or ih > avail_h:
            sc = min(avail_w / iw, avail_h / ih)
            lx = max(0.12, round(lx * sc, 3))
            ly = max(0.55, round(ly * sc, 3))
            ink2 = measure_text_ink_v640(text, font, lx, ly, align, 0.0, 0.0, 9999.0, 9999.0, outline, shadow)
            if (ink2[2] - ink2[0]) > avail_w + 0.5 or (ink2[3] - ink2[1]) > avail_h + 0.5:
                meta["fit_error"] = f"{cname}: не влезает даже при min letter_x=0.12 -> расширить контейнер или сократить текст"

    tid = next_name(cname)
    prim = PrimitiveTD(
        id_name=tid, scope=scope, x=round(x, 2), y=round(y, 2),
        text=text, font=font, alignment=align,
        letter_x=lx, letter_y=ly,
        text_size_x=float(comp.get("text_size_x", (x + float(comp["max_w"])) if "max_w" in comp and align == 1 else (620.0 if align == 1 else 0.0))),
        text_size_y=float(comp.get("text_size_y", float(comp["max_w"]) if "max_w" in comp and align == 2 else (300.0 if align == 2 else 0.0))),
        color=parse_color(resolve_color_token(comp.get("color", "$text"), tokens)),
        use_box=int(comp.get("use_box", 0)),
        box_color=parse_color(resolve_color_token(comp.get("box_color", "#00000000"), tokens)),
        bg_color=parse_color(resolve_color_token(comp.get("bg_color", "#000000CC"), tokens)),
        outline=outline, shadow=shadow,
        proportional=int(comp.get("proportional", 1)), selectable=int(comp.get("selectable", 0)),
        action=comp.get("action"), source_id=cname,
        inside_box=inside_box, inside_pad=inside_pad,
        allow_overlap=comp.get("allow_overlap", False),
        meta=meta,
    )
    methods = [PawnMethodSpec(kind="set_text", name=cname, td_ids=[tid], params={"scope": scope})] if scope == "player" else []
    return ([prim], methods)


@register_component("text_run", min_w=8.0, min_h=8.0)
def expand_text_run(comp: Dict[str, Any], tokens: Dict[str, Any], sw: int, sh: int, ratio: float, next_name: Callable[[str], str]) -> Tuple[List[PrimitiveTD], List[PawnMethodSpec]]:
    """Per-character text run along a slope (`angle` deg) or `arc` (height_u), with optional `shadow_offset`."""
    comp = resolve_text_style(comp, tokens)
    cname = comp.get("id", "run")
    scope = comp.get("scope", "global")
    text = str(comp.get("text", ""))
    if not text:
        return ([], [])
    x0 = float(comp["x"])
    y0 = float(comp["y"])
    font = int(comp.get("font", 2))
    lx = float(comp.get("letter_x", 0.50))
    ly = float(comp.get("letter_y", 2.40))
    outline = int(comp.get("outline", 2))
    spacing = float(comp.get("spacing", 0.0))
    angle = float(comp.get("angle", 0.0))
    arc = float(comp.get("arc", 0.0))
    col = parse_color(resolve_color_token(comp.get("color", "$text"), tokens))
    bg_col = parse_color(resolve_color_token(comp.get("bg_color", "#000000FF"), tokens))
    sh_off = comp.get("shadow_offset")
    sh_col = parse_color(resolve_color_token(comp.get("shadow_color", "#3A404DFF"), tokens))
    align = int(comp.get("alignment", 2))

    # Measure each character advance from fonts.dat
    advs = [measure_text_v640(ch, font, lx, outline, 1)[0] + spacing for ch in text]
    total_w = sum(advs) - (spacing if advs else 0.0)
    start_x = x0 - total_w / 2.0 if align == 2 else (x0 - total_w if align == 3 else x0)
    tan_a = math.tan(math.radians(angle))

    coords: List[Tuple[str, float, float]] = []
    cur = 0.0
    for ch, adv in zip(text, advs):
        cx = start_x + cur + (adv - spacing) / 2.0
        t = ((cur + (adv - spacing) / 2.0) / max(1e-6, total_w)) * 2.0 - 1.0  # -1..+1
        dy_arc = -arc * (1.0 - t * t) if arc != 0.0 else 0.0
        dy_ang = (cx - x0) * tan_a if angle != 0.0 else 0.0
        coords.append((ch, cx, y0 + dy_arc + dy_ang))
        cur += adv

    prims: List[PrimitiveTD] = []
    # Optional offset shadow/3D extrusion layer first
    if sh_off and len(sh_off) == 2:
        dx_s, dy_s = float(sh_off[0]), float(sh_off[1])
        for i, (ch, cx, cy) in enumerate(coords):
            if ch == " ":
                continue
            prims.append(PrimitiveTD(
                id_name=next_name(f"{cname}_S{i}"), scope=scope,
                x=round(cx + dx_s, 2), y=round(cy + dy_s, 2), text=ch,
                font=font, alignment=2, letter_x=lx, letter_y=ly, text_size_y=80.0,
                color=sh_col, bg_color=bg_col, outline=outline,
                source_id=f"{cname}_sh", allow_overlap={"with": cname, "max": 1.0},
            ))

    for i, (ch, cx, cy) in enumerate(coords):
        if ch == " ":
            continue
        meta: Dict[str, Any] = {}
        if i == 0 and abs(angle) > 12.0:
            meta["warn_steep_angle"] = angle
        prims.append(PrimitiveTD(
            id_name=next_name(f"{cname}_{i}"), scope=scope,
            x=round(cx, 2), y=round(cy, 2), text=ch,
            font=font, alignment=2, letter_x=lx, letter_y=ly, text_size_y=80.0,
            color=col, bg_color=bg_col, outline=outline,
            source_id=cname, allow_overlap=comp.get("allow_overlap", False),
            meta=meta,
        ))
    return (prims, [])


@register_component("sprite", min_w=4.0, min_h=4.0)
def expand_sprite(comp: Dict[str, Any], tokens: Dict[str, Any], sw: int, sh: int, ratio: float, next_name: Callable[[str], str]) -> Tuple[List[PrimitiveTD], List[PawnMethodSpec]]:
    cname = comp.get("id", "sprite")
    x, y, w = float(comp["x"]), float(comp["y"]), float(comp["w"])
    h = float(comp["h"]) if "h" in comp else (w * ratio if comp.get("square_16_9", False) else w)
    sp = str(comp["sprite"])
    return ([PrimitiveTD(
        id_name=next_name(cname), scope=comp.get("scope", "global"),
        x=round(x, 2), y=round(y, 2), text=sp, font=4,
        text_size_x=round(w, 2), text_size_y=round(h, 2),
        color=parse_color(resolve_color_token(comp.get("color", "#FFFFFFFF"), tokens)),
        selectable=int(comp.get("selectable", 0)), action=comp.get("action"),
        source_id=cname, is_circle=(sp.lower() == "ld_beat:chit"),
        meta={"comp_type": "sprite"},
    )], [])


@register_component("model", min_w=16.0, min_h=16.0)
def expand_model(comp: Dict[str, Any], tokens: Dict[str, Any], sw: int, sh: int, ratio: float, next_name: Callable[[str], str]) -> Tuple[List[PrimitiveTD], List[PawnMethodSpec]]:
    cname = comp.get("id", "model")
    scope = comp.get("scope", "player")
    x, y, w = float(comp["x"]), float(comp["y"]), float(comp["w"])
    h = float(comp["h"]) if "h" in comp else (w * ratio if comp.get("square_16_9", True) else w)
    mid = int(comp["model"])
    rot, zoom = resolve_model_rot_zoom(comp, mid)
    vc = comp.get("veh_colors")
    tid = next_name(cname)
    prim = PrimitiveTD(
        id_name=tid, scope=scope,
        x=round(x, 2), y=round(y, 2), text="_", font=5,
        text_size_x=round(w, 2), text_size_y=round(h, 2),
        color=parse_color(resolve_color_token(comp.get("color", "#FFFFFFFF"), tokens)),
        bg_color=parse_color(resolve_color_token(comp.get("bg_color", "#00000000"), tokens)),
        selectable=int(comp.get("selectable", 0)), model=mid,
        rot=rot, zoom=zoom,
        veh_colors=(int(vc[0]), int(vc[1])) if vc else None, action=comp.get("action"),
        source_id=cname, is_visual_object=True,
        allow_overlap=comp.get("allow_overlap", False),
        meta={"comp_type": "model", "model_label": comp.get("label", f"Model {mid}"), "allow_flip": bool(comp.get("allow_flip", False))},
    )
    methods = [
        PawnMethodSpec(kind="set_model", name=cname, td_ids=[tid], params={"rot": rot, "zoom": zoom}),
        PawnMethodSpec(kind="set_model_rot", name=cname, td_ids=[tid], params={"rot": rot, "zoom": zoom}),
        PawnMethodSpec(kind="set_color", name=cname, td_ids=[tid], params={"scope": scope}),
    ] if scope == "player" else []
    return ([prim], methods)


@register_component("card_row", min_w=60.0, min_h=32.0)
def expand_card_row(comp: Dict[str, Any], tokens: Dict[str, Any], sw: int, sh: int, ratio: float, next_name: Callable[[str], str]) -> Tuple[List[PrimitiveTD], List[PawnMethodSpec]]:
    """High-level horizontal row of N selectable item cards (e.g. dock shop / inventory strip)."""
    cname = comp.get("id", "cards")
    x, y, w, h = float(comp["x"]), float(comp["y"]), float(comp["w"]), float(comp["h"])
    items = comp.get("items", 4)
    if isinstance(items, int):
        item_list = [{"label": f"ЛОТ {i+1}", "price": f"${(i+1)*250}"} for i in range(items)]
    else:
        item_list = list(items)
    n = max(1, len(item_list))
    gap = resolve_space_token(comp.get("gap", "$md"), tokens, 8.0)
    cw = (w - gap * (n - 1)) / n
    card_col = parse_color(resolve_color_token(comp.get("color", "$card"), tokens))
    txt_col = parse_color(resolve_color_token(comp.get("text_color", "$text"), tokens))
    acc_col = parse_color(resolve_color_token(comp.get("accent_color", "$accent"), tokens))

    prims: List[PrimitiveTD] = []
    methods: List[PawnMethodSpec] = []
    for i, it in enumerate(item_list):
        cx = x + i * (cw + gap)
        bid = next_name(f"{cname}_{i}_BTN")
        lid = next_name(f"{cname}_{i}_LBL")
        pid = next_name(f"{cname}_{i}_SUB")
        prims.append(PrimitiveTD(
            id_name=bid, scope="player", x=round(cx, 2), y=round(y, 2), text="LD_SPAC:white", font=4,
            text_size_x=round(cw, 2), text_size_y=round(h, 2), color=card_col, selectable=1,
            action=it.get("action", f"{cname}_{i}"), source_id=f"{cname}_{i}",
        ))
        if "model" in it:
            mw = min(cw - 8.0, (h * 0.52) / ratio)
            mh = mw * ratio
            mid = int(it["model"])
            mrot, mzoom = resolve_model_rot_zoom(it, mid)
            prims.append(PrimitiveTD(
                id_name=next_name(f"{cname}_{i}_MDL"), scope="player",
                x=round(cx + (cw - mw) / 2.0, 2), y=round(y + 4.0, 2), text="_", font=5,
                text_size_x=round(mw, 2), text_size_y=round(mh, 2), color=0xFFFFFFFF, bg_color=0x00000000,
                model=mid, rot=mrot, zoom=mzoom,
                source_id=f"{cname}_{i}", is_visual_object=True,
            ))
        prims.append(PrimitiveTD(
            id_name=lid, scope="player", x=round(cx + cw / 2.0, 2), y=round(y + h - 22.0, 2),
            text=str(it.get("label") or it.get("title") or f"ЛОТ {i+1}"), font=1, alignment=2, letter_x=0.17, letter_y=0.82,
            text_size_y=round(cw - 6.0, 2), color=txt_col, bg_color=0x000000AA,
            source_id=f"{cname}_{i}", inside_box=(cx, y, cx + cw, y + h),
        ))
        if "price" in it:
            prims.append(PrimitiveTD(
                id_name=pid, scope="player", x=round(cx + cw / 2.0, 2), y=round(y + h - 11.5, 2),
                text=str(it["price"]), font=1, alignment=2, letter_x=0.15, letter_y=0.74,
                text_size_y=round(cw - 6.0, 2), color=acc_col, bg_color=0x000000AA,
                source_id=f"{cname}_{i}", inside_box=(cx, y, cx + cw, y + h),
            ))
        methods.append(PawnMethodSpec(kind="set_text", name=f"{cname}_{i}", td_ids=[lid], params={"scope": "player"}))
    return (prims, methods)


@register_component("raw", min_w=1.0, min_h=1.0)
def expand_raw(comp: Dict[str, Any], tokens: Dict[str, Any], sw: int, sh: int, ratio: float, next_name: Callable[[str], str]) -> Tuple[List[PrimitiveTD], List[PawnMethodSpec]]:
    cname = comp.get("id", "raw")
    rot = comp.get("rot", [0.0, 0.0, 0.0])
    vc = comp.get("veh_colors")
    return ([PrimitiveTD(
        id_name=next_name(cname), scope=comp.get("scope", "global"),
        x=float(comp["x"]), y=float(comp["y"]), text=str(comp.get("text", "_")),
        font=int(comp.get("font", 1)), alignment=int(comp.get("alignment", 1)),
        letter_x=float(comp.get("letter_x", 0.25)), letter_y=float(comp.get("letter_y", 1.0)),
        text_size_x=float(comp.get("text_size_x", 0.0)), text_size_y=float(comp.get("text_size_y", 0.0)),
        color=parse_color(resolve_color_token(comp.get("color", "#FFFFFFFF"), tokens)),
        use_box=int(comp.get("use_box", 0)),
        box_color=parse_color(resolve_color_token(comp.get("box_color", "#00000000"), tokens)),
        bg_color=parse_color(resolve_color_token(comp.get("bg_color", "#000000FF"), tokens)),
        outline=int(comp.get("outline", 0)), shadow=int(comp.get("shadow", 0)),
        proportional=int(comp.get("proportional", 1)), selectable=int(comp.get("selectable", 0)),
        model=int(comp.get("model", 0)), rot=(float(rot[0]), float(rot[1]), float(rot[2])),
        zoom=float(comp.get("zoom", 1.0)), veh_colors=(int(vc[0]), int(vc[1])) if vc else None,
        action=comp.get("action"), source_id=cname, is_circle=(str(comp.get("text", "")).lower() == "ld_beat:chit"),
    )], [])
