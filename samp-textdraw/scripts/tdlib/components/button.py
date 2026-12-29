"""Button component: Font 4 clickable surface + real-ink centered label + padding + fit:shrink + SetText Pawn API."""

from typing import Any, Callable, Dict, List, Tuple

from ..geometry import PawnMethodSpec, PrimitiveTD, measure_text_ink_v640, parse_color
from ..tokens import resolve_color_token, resolve_space_token, resolve_text_style
from . import register_component

MIN_FIT_LX = 0.12
MIN_FIT_LY = 0.55


@register_component("button", min_w=18.0, min_h=16.0)
def expand_button(
    comp: Dict[str, Any],
    tokens: Dict[str, Any],
    sw: int,
    sh: int,
    ratio: float,
    next_name: Callable[[str], str],
) -> Tuple[List[PrimitiveTD], List[PawnMethodSpec]]:
    comp = resolve_text_style(comp, tokens)
    cname = comp.get("id", "btn")
    scope = comp.get("scope", "player")
    x, y, w, h = float(comp["x"]), float(comp["y"]), float(comp["w"]), float(comp["h"])
    pad = resolve_space_token(comp.get("padding", "$sm"), tokens, 4.0)

    style = comp.get("style", "")
    if style == "accent":
        bg_tok, txt_tok = "$accent", "$accent_text"
    elif style == "danger":
        bg_tok, txt_tok = "$danger", "$text"
    else:
        bg_tok, txt_tok = "$secondary", "$text"

    bg = parse_color(resolve_color_token(comp.get("color", bg_tok), tokens))
    txt_col = parse_color(resolve_color_token(comp.get("text_color", txt_tok), tokens))
    label = str(comp.get("label", "Button"))
    font = int(comp.get("font", tokens["text"]["button"]["font"]))
    lx = float(comp.get("letter_x", tokens["text"]["button"]["size"][0]))
    ly = float(comp.get("letter_y", tokens["text"]["button"]["size"][1]))
    outline = int(comp.get("outline", 0))
    shadow = int(comp.get("shadow", 0))
    action = comp.get("action", cname)
    sprite = comp.get("sprite", "LD_SPAC:white")
    fit_mode = str(comp.get("fit", "")).lower()

    # Optional fit: "shrink" — scale down lx/ly proportionally to fit inside (w - 2*pad, h - 2*pad)
    fit_error: str = ""
    avail_w = max(2.0, w - 2.0 * pad)
    avail_h = max(2.0, h - 2.0 * pad)
    ink = measure_text_ink_v640(label, font, lx, ly, 2, 0.0, 0.0, 0.0, 9999.0, outline, shadow)
    ink_w = max(0.01, ink[2] - ink[0])
    ink_h = max(0.01, ink[3] - ink[1])

    if fit_mode == "shrink" and (ink_w > avail_w or ink_h > avail_h):
        scale = min(avail_w / ink_w, avail_h / ink_h)
        new_lx = max(MIN_FIT_LX, round(lx * scale, 3))
        new_ly = max(MIN_FIT_LY, round(ly * scale, 3))
        lx, ly = new_lx, new_ly
        ink = measure_text_ink_v640(label, font, lx, ly, 2, 0.0, 0.0, 0.0, 9999.0, outline, shadow)
        ink_w = ink[2] - ink[0]
        ink_h = ink[3] - ink[1]
        if ink_w > avail_w + 0.5 or ink_h > avail_h + 0.5:
            fit_error = (
                f"{cname}/label: не влезает даже при min letter_x={MIN_FIT_LX}/letter_y={MIN_FIT_LY} "
                f"(краска {ink_w:.1f}x{ink_h:.1f}u > {avail_w:.1f}x{avail_h:.1f}u) -> расширить w или сократить текст"
            )

    # Center the VISIBLE INK inside the button box!
    ink_cx = (ink[0] + ink[2]) / 2.0
    ink_cy = (ink[1] + ink[3]) / 2.0
    label_x = (x + w / 2.0) - ink_cx
    label_y = (y + h / 2.0) - ink_cy

    btn_id = next_name(f"{cname}_BTN")
    lbl_id = next_name(f"{cname}_LBL")
    lbl_meta: Dict[str, Any] = {"role": "label"}
    if fit_error:
        lbl_meta["fit_error"] = fit_error

    # Transparent button (alpha == 0, e.g. over a capsule/rounded_panel):
    # make the label itself selectable with alignment=1 (left) so hover highlights only the text cleanly
    # (no solid Font 4 rectangle over rounded corners, and avoids SA:MP Align=2 HxH hitbox bug).
    if (bg & 0xFF) == 0:
        ink_l = measure_text_ink_v640(label, font, lx, ly, 1, 0.0, 0.0, 9999.0, 9999.0, outline, shadow)
        lbl_x_left = (x + w / 2.0) - (ink_l[0] + ink_l[2]) / 2.0
        lbl_y_left = (y + h / 2.0) - (ink_l[1] + ink_l[3]) / 2.0
        prims = [
            PrimitiveTD(
                id_name=lbl_id, scope=scope, x=round(lbl_x_left, 2), y=round(lbl_y_left, 2), text=label,
                font=font, alignment=1, letter_x=lx, letter_y=ly,
                text_size_x=round(x + w, 2),
                text_size_y=round(max(10.0, (y + h) - lbl_y_left), 2),
                color=txt_col, bg_color=parse_color(comp.get("bg_color", "#000000AA")),
                outline=outline, shadow=shadow, selectable=1, action=action, source_id=cname,
                inside_box=(x, y, x + w, y + h), inside_pad=pad,
                allow_overlap=comp.get("allow_overlap", False), meta=lbl_meta,
            ),
        ]
    else:
        prims = [
            PrimitiveTD(
                id_name=btn_id, scope=scope, x=round(x, 2), y=round(y, 2), text=sprite, font=4,
                text_size_x=round(w, 2), text_size_y=round(h, 2), color=bg, selectable=1,
                action=action, source_id=cname, is_circle=(sprite.lower() == "ld_beat:chit"),
                meta={"padding": pad},
            ),
            PrimitiveTD(
                id_name=lbl_id, scope=scope, x=round(label_x, 2), y=round(label_y, 2), text=label,
                font=font, alignment=2, letter_x=lx, letter_y=ly, text_size_y=round(max(8.0, w - 2.0), 2),
                color=txt_col, bg_color=parse_color(comp.get("bg_color", "#000000AA")),
                outline=outline, shadow=shadow, selectable=0, source_id=cname,
                inside_box=(x, y, x + w, y + h), inside_pad=pad,
                allow_overlap=comp.get("allow_overlap", False), meta=lbl_meta,
            ),
        ]
    methods = [
        PawnMethodSpec(kind="set_text", name=cname, td_ids=[lbl_id], params={"scope": scope}),
        PawnMethodSpec(kind="set_color", name=cname, td_ids=[lbl_id], params={"scope": scope}),
        PawnMethodSpec(kind="set_color", name=cname, td_ids=[btn_id], params={"scope": scope, "bg": True}),
    ] if scope == "player" else []
    return (prims, methods)
