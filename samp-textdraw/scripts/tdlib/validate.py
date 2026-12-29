"""Pure primitive SA:MP 0.3.7-R5 validator with real atlas ink bounds, padding checks,
pair-wise allow_overlap limits, screen bounds, and honest 1080p UseBox drift detection.
"""

import colorsys
from typing import Any, Dict, List, Optional, Tuple

from .geometry import (
    KNOWN_TXDS,
    R5,
    PrimitiveTD,
    compute_hitbox_px,
    measure_text_ink_v640,
    measure_text_v640,
    overlap_fraction,
    rects_overlap,
    rgba_tuple,
    to_game_bytes,
    usebox_actual_height,
    wrap_text_lines,
)

LIMITS = R5["limits"]
MAX_PAWN_IDENT = 31
# Starter minimum readable size for Font 5 preview models at 720p (~48x38px); calibrate against in-game screenshots.
MIN_MODEL_SIZE_U = 24.0


def _rel_luminance(rgba: Tuple[int, int, int, int]) -> float:
    def _lin(c: int) -> float:
        s = c / 255.0
        return s / 12.92 if s <= 0.03928 else ((s + 0.055) / 1.055) ** 2.4

    return 0.2126 * _lin(rgba[0]) + 0.7152 * _lin(rgba[1]) + 0.0722 * _lin(rgba[2])


def _contrast_ratio(fg: Tuple[int, int, int, int], bg: Tuple[int, int, int, int]) -> float:
    l1, l2 = _rel_luminance(fg), _rel_luminance(bg)
    return (max(l1, l2) + 0.05) / (min(l1, l2) + 0.05)


def _suggest_contrast_hex(
    fg: Tuple[int, int, int, int],
    bg: Tuple[int, int, int, int],
    target: float = 4.5,
) -> str:
    """Keep fg's hue/saturation via colorsys.rgb_to_hls and shift lightness until contrast >= target."""
    h, _l, s = colorsys.rgb_to_hls(fg[0] / 255.0, fg[1] / 255.0, fg[2] / 255.0)
    bg_lum = _rel_luminance(bg)
    # Search lighter on dark backgrounds, darker on light backgrounds
    steps = [i / 20.0 for i in range(11, 21)] if bg_lum < 0.25 else [i / 20.0 for i in range(9, -1, -1)]
    best = (248, 250, 252) if bg_lum < 0.25 else (15, 23, 42)
    best_cr = _contrast_ratio((*best, 255), bg)
    for lv in steps:
        r, g, b = colorsys.hls_to_rgb(h, lv, min(s, 0.75))
        cand = (int(round(r * 255)), int(round(g * 255)), int(round(b * 255)))
        cr = _contrast_ratio((*cand, 255), bg)
        if cr >= target:
            return f"#{cand[0]:02X}{cand[1]:02X}{cand[2]:02X}{fg[3]:02X}"
        if cr > best_cr:
            best, best_cr = cand, cr
    return f"#{best[0]:02X}{best[1]:02X}{best[2]:02X}{fg[3]:02X}"


def _tag(td: PrimitiveTD) -> str:
    base = td.source_id or td.id_name
    role = td.meta.get("role")
    return f"{base}/{role}" if role else base


def _allow_limit_for(spec: Any, other_id: str) -> Optional[float]:
    """Return max allowed overlap fraction [0..1] against `other_id`, or None if not allowed.
    Blanket `True` is intentionally NOT allowed (triggers a warning and does not silence overlaps).
    """
    if not spec or spec is True:
        return None
    rules = spec if isinstance(spec, list) else [spec]
    for r in rules:
        if isinstance(r, dict) and r.get("with") == other_id:
            return float(r.get("max", 1.0))
    return None


def _check_overlap_rule(td1: PrimitiveTD, td2: PrimitiveTD, frac: float) -> Tuple[bool, Optional[float]]:
    """Return (is_allowed, exceeded_limit_if_any)."""
    id1 = td1.source_id or td1.id_name
    id2 = td2.source_id or td2.id_name
    lim1 = _allow_limit_for(td1.allow_overlap, id2)
    lim2 = _allow_limit_for(td2.allow_overlap, id1)
    lims = [x for x in (lim1, lim2) if x is not None]
    if not lims:
        return (False, None)
    lim = max(lims)
    return (frac <= lim + 1e-6, lim)


def validate_primitives(
    global_prims: List[PrimitiveTD],
    player_prims: List[PrimitiveTD],
    animations: List[Dict[str, Any]],
    comp_warnings: List[str],
    encoding: str = "sanltd",
    screen_w: int = 1280,
    screen_h: int = 720,
    prefix: str = "UI",
    hover_color: Optional[int] = None,
) -> Tuple[List[str], List[str], Dict[str, Any]]:
    errors: List[str] = []
    warnings: List[str] = []
    for cw in comp_warnings:
        if cw.startswith("ERR:"):
            errors.append(cw[4:])
        else:
            warnings.append(cw)
    all_tds = global_prims + player_prims

    if len(global_prims) > LIMITS["global_td"]:
        errors.append(f"global: {len(global_prims)}/{LIMITS['global_td']} TD -> сократить элементы")
    if len(player_prims) > LIMITS["player_td"]:
        errors.append(f"player: {len(player_prims)}/{LIMITS['player_td']} TD -> перенести статику в global")

    font4_slots = sum(1 for td in all_tds if td.font == 4)
    font45_slots = sum(1 for td in all_tds if td.font in (4, 5))
    if font45_slots > LIMITS["shared_font45_slots"]:
        over = font45_slots - LIMITS["shared_font45_slots"]
        errors.append(f"slots: {font45_slots}/200 Font 4/5 (+{over}) -> заменить статичные Font 4 на panel (UseBox)")
    elif font45_slots > 150:
        warnings.append(f"slots: {font45_slots}/200 Font 4/5 -> оставить запас >= 50")
    if font4_slots > 100:
        warnings.append(f"sprites: {font4_slots}/100 Font 4 (лимит open.mp на 1 экран) -> заменить часть спрайтов на UseBox")

    ratio = (screen_w / screen_h) / (640.0 / 448.0)
    selectable_rects: List[Tuple[str, PrimitiveTD, Tuple[int, int, int, int]]] = []
    text_boxes_v: List[Tuple[str, float, float, float, float, PrimitiveTD]] = []
    visual_objs_v: List[Tuple[str, float, float, float, float, PrimitiveTD]] = []
    panel_boxes_v: List[Tuple[str, float, float, float, float]] = []
    usebox_1080_ids: List[str] = []
    blanket_overlap_warned: set = set()
    surface_bg_by_source: Dict[str, Tuple[int, int, int, int]] = {}
    issues_by_id: Dict[str, List[str]] = {}

    def _add_warn(cid_key: str, msg: str) -> None:
        warnings.append(msg)
        issues_by_id.setdefault(cid_key, []).append(msg)

    def _add_err(cid_key: str, msg: str) -> None:
        errors.append(msg)
        issues_by_id.setdefault(cid_key, []).append(msg)

    for td in all_tds:
        if td.source_id and (td.font == 4 or td.use_box == 1):
            col = rgba_tuple(td.box_color if td.use_box else td.color)
            if col[3] >= 120:
                surface_bg_by_source[td.source_id] = col

    for td in all_tds:
        cid = _tag(td)
        base_id = td.source_id or td.id_name

        if td.meta.get("fit_error"):
            _add_err(base_id, str(td.meta["fit_error"]))

        if td.allow_overlap is True and base_id not in blanket_overlap_warned:
            blanket_overlap_warned.add(base_id)
            _add_warn(base_id, f'{cid}: allow_overlap: true запрещён -> указать {{"with": "<id>", "max": 0.15}}')

        enum_len = 2 + len(td.id_name)
        if enum_len > MAX_PAWN_IDENT:
            _add_warn(base_id, f"{cid}: Pawn-имя {enum_len} > {MAX_PAWN_IDENT} -> сократить id или prefix '{prefix}'")

        if not (0 <= td.font <= 5):
            _add_err(base_id, f"{cid}: font={td.font} вне 0..5 (>16 крашит клиент) -> задать 0..5")
        if td.alignment not in (1, 2, 3):
            _add_err(base_id, f"{cid}: alignment={td.alignment} вне 1..3 -> задать 1, 2 или 3")

        raw_bytes = to_game_bytes(td.text, mode=encoding)
        byte_len = len(raw_bytes)
        if byte_len == 0:
            _add_err(base_id, f"{cid}: пустая строка '' крашит SA:MP 0.3.7 -> заменить на '_' или ' '")
        if byte_len > LIMITS["rpc_string_bytes"]:
            _add_err(base_id, f"{cid}: текст {byte_len} байт > 799 -> сократить на {byte_len - 799}")
        if td.text.count("~") % 2 != 0:
            _add_err(base_id, f"{cid}: непарная '~' -> закрыть или убрать")
        if byte_len > 255 and "~" in td.text[255:]:
            _add_err(base_id, f"{cid}: '~'-тег после 255-го байта крашит клиент (open.mp) -> убрать теги после 255 или сократить текст")
        elif "~k~" in td.text.lower() and byte_len > 255:
            _add_err(base_id, f"{cid}: '~k~' при длине {byte_len} > 255 -> сократить")

        if td.font in (0, 1, 2, 3):
            if td.text not in ("_", ".") and (td.letter_x <= 0.0 or td.letter_y <= 0.0):
                _add_err(base_id, f"{cid}: letter_x={td.letter_x}, letter_y={td.letter_y} <= 0 -> задать > 0")
            elif td.use_box == 1 and td.letter_y <= 0.0:
                _add_err(base_id, f"{cid}: UseBox letter_y={td.letter_y} <= 0 -> задать > 0")
            if td.text not in ("_", "."):
                if "|" in td.text:
                    _add_warn(base_id, f"{cid}: '|' рисуется как '°' -> заменить на '/' или '-'")
                if "_" in td.text:
                    _add_warn(base_id, f"{cid}: '_' невидим в fonts.txd -> заменить на пробел")

        # Honest 1080p/1440p UseBox height drift (grouped into 1 summary line) + UseBox screen-bounds check
        if td.font in (0, 1, 2, 3) and td.use_box == 1:
            sx_u, sy_u = screen_w / 640.0, screen_h / 448.0
            px0 = td.x - 4.0 / sx_u
            px1 = td.text_size_x + 4.0 / sx_u
            py0 = td.y - 4.0 / sy_u
            py1 = td.y + 4.0 / sy_u + 9.0 * td.letter_y
            if px1 - px0 >= 30.0 and py1 - py0 >= 16.0:
                panel_boxes_v.append((base_id, px0, py0, px1, py1))
            if px0 < -0.5 or py0 < -0.5 or px1 > 640.5 or py1 > 448.5:
                _add_warn(base_id, f"{cid}: панель за краем экрана ({px0:.1f}..{px1:.1f}, {py0:.1f}..{py1:.1f}) -> вернуть в 0..640 x 0..448")
            if screen_h != 720:
                h720 = usebox_actual_height(td.letter_y, 1, 720)
                hcur = usebox_actual_height(td.letter_y, 1, screen_h)
                diff_h = hcur - h720
                if abs(diff_h) >= 1.2 and (h720 <= 24.0 or abs(diff_h) / max(1.0, h720) >= 0.08):
                    if base_id not in usebox_1080_ids:
                        usebox_1080_ids.append(base_id)

        if td.font == 4:
            if ":" not in td.text:
                _add_err(base_id, f"{cid}: Font 4 '{td.text}' без ':' -> указать 'archive:texture'")
            elif not td.text.isascii() or any(ch.isspace() for ch in td.text):
                _add_err(base_id, f"{cid}: Font 4 '{td.text}' должен быть ASCII 'txd:texture' без пробелов")
            elif td.text.lower() not in KNOWN_TXDS:
                _add_warn(base_id, f"{cid}: TXD '{td.text}' не в каталоге -> проверить в игре")

        if td.font == 5:
            if td.model is None or not (0 <= td.model <= 19999):
                _add_err(base_id, f"{cid}: model={td.model} вне 0..19999 -> задать валидный ID модели")
            elif td.model == 0:
                _add_warn(base_id, f"{cid}: model #0 (CJ) модульный в GTA:SA (без единого DFF) -> выбрать скин 1..311")
            if td.text_size_x <= 0 or td.text_size_y <= 0:
                _add_warn(base_id, f"{cid}: размер модели {td.text_size_x:.1f}x{td.text_size_y:.1f} -> задать w>0, h>0")
            else:
                if min(td.text_size_x, td.text_size_y) < MIN_MODEL_SIZE_U:
                    _add_warn(
                        base_id,
                        f"{cid}: модель #{td.model} слишком мелкая ({td.text_size_x:.1f}x{td.text_size_y:.1f}u < {MIN_MODEL_SIZE_U:.0f}u) -> увеличить w >= {MIN_MODEL_SIZE_U:.0f} или заменить на спрайт/текст",
                    )
                scr_aspect = (td.text_size_x * (screen_w / 640.0)) / max(1e-6, td.text_size_y * (screen_h / 448.0))
                if not (0.85 <= scr_aspect <= 1.18):
                    _add_warn(base_id, f"{cid}: аспект модели {scr_aspect:.2f} != 1.0 -> h: {round(td.text_size_x * ratio, 1)}")
            if td.zoom <= 0.0:
                _add_err(base_id, f"{cid}: zoom={td.zoom} <= 0 -> задать 0.5..2.0")
            elif td.zoom < 0.25 or td.zoom > 4.0:
                _add_warn(base_id, f"{cid}: экстремальный zoom={td.zoom} -> обычно 0.6..1.8")
            rx, ry, rz = td.rot
            if (abs(rx) > 90.0 or abs(ry) > 90.0) and not td.meta.get("allow_flip"):
                _add_warn(base_id, f"{cid}: модель перевёрнута rot=({rx:.0f},{ry:.0f},{rz:.0f}) -> проверить pitch/roll или указать allow_flip: true")
            if 400 <= td.model <= 611 and (rx == 0.0 and ry == 0.0 and rz == 0.0):
                _add_warn(base_id, f"{cid}: авто #{td.model} rot=(0,0,0) -> view:'vehicle'")
            if td.veh_colors is not None:
                c1, c2 = td.veh_colors
                if not (-1 <= c1 <= 127) or not (-1 <= c2 <= 127):
                    _add_err(base_id, f"{cid}: veh_colors=({c1},{c2}) вне 0..127 (OOB в gta:0x4C838D) -> задать 0..127 или -1")

        if td.font in (0, 1, 2, 3) and td.alignment == 3 and td.use_box == 1:
            _add_err(base_id, f"{cid}: Alignment=3 + UseBox=1 (баг R5) -> убрать UseBox или alignment: 1")

        if td.selectable == 1:
            if td.font in (0, 1, 2, 3) and td.alignment == 2:
                _add_err(base_id, f"{cid}: кликабельный Font 0..3 Align=2 (квадрат HxH) -> use:'button'")
            if td.font in (0, 1, 2, 3) and td.alignment == 3:
                _add_err(base_id, f"{cid}: кликабельный Font 0..3 Align=3 (баг R5) -> use:'button'")
            if td.font in (4, 5) and (td.text_size_x <= 0 or td.text_size_y <= 0):
                _add_err(base_id, f"{cid}: кликабельный Font 4/5 TextSize <= 0 (PtInRect всегда FALSE) -> задать w>0, h>0")
            if td.font == 4 and (td.color & 0xFF) < 32:
                _add_warn(base_id, f"{cid}: кликабельный Font 4 с альфой {td.color & 0xFF} при hover получит полную альфу hover_color (samp:0x100B3090)")
            rect = compute_hitbox_px(td, screen_w, screen_h)
            if rect:
                selectable_rects.append((cid, td, rect))

        # Screen-bounds & parent-bounds check for Font 4/5
        if td.font in (4, 5) and td.text_size_x > 0 and td.text_size_y > 0:
            x0, y0, x1, y1 = td.x, td.y, td.x + td.text_size_x, td.y + td.text_size_y
            if x0 < 0 or y0 < 0 or x1 > 640.0 or y1 > 448.0:
                _add_warn(base_id, f"{cid}: выход за экран ({x0:.1f}..{x1:.1f}, {y0:.1f}..{y1:.1f}) -> вернуть в 0..640 x 0..448")
            if td.inside_box:
                bx0, by0, bx1, by1 = td.inside_box
                pad = td.inside_pad
                if x0 < bx0 + pad - 0.5 or x1 > bx1 - pad + 0.5 or y0 < by0 + pad - 0.5 or y1 > by1 - pad + 0.5:
                    _add_warn(base_id, f"{cid}: объект выходит за padding={pad:.1f}u родителя -> уменьшить w/h или сдвинуть")
            if td.is_visual_object:
                visual_objs_v.append((cid, x0, y0, x1, y1, td))
            if td.font == 5 and td.model is not None:
                try:
                    from .dff3d import measure_rt_margins
                    rtm = measure_rt_margins(td.model, td.rot, td.zoom, td.veh_colors, size=256, allow_network=False)
                except ImportError:
                    rtm = None
                if rtm is not None and rtm["min"] < 16:
                    bad_sides = ",".join(s for s in ("left", "right", "top", "bottom") if rtm[s] < 16)
                    sug_z = round(td.zoom * (1.25 if rtm["min"] <= 2 else 1.20), 2)
                    if rtm["min"] <= 2:
                        _add_warn(base_id, f"{cid} (model #{td.model}): обрезано по краю 256x256 RT ({bad_sides}: {rtm['min']}px) -> zoom {sug_z} и увеличить w")
                    else:
                        _add_warn(base_id, f"{cid} (model #{td.model}): близко к краю 256x256 RT ({bad_sides}: {rtm['min']}px < 16px, риск среза в игре) -> zoom {sug_z} и увеличить w")

        # Real ink bounds check for Font 0..3 text
        if td.font in (0, 1, 2, 3) and td.text not in ("", "_", "."):
            if td.outline > 0 and td.shadow > 0:
                _add_warn(base_id, f"{cid}: outline={td.outline} и shadow={td.shadow} взаимоисключают друг друга в GTA:SA (остаётся последний вызов)")
            # open.mp recommended text proportion ~1:4 (letter_x : letter_y) for small/body text
            if td.letter_x > 0.0 and td.letter_y <= 1.6:
                text_ar = td.letter_y / td.letter_x
                if text_ar < 2.4 or text_ar > 6.5:
                    _add_warn(base_id, f"{cid}: пропорция шрифта 1:{text_ar:.1f} (норма open.mp ~1:4) -> letter_y {round(td.letter_x * 4.0, 2)}")

            bg_col = surface_bg_by_source.get(td.source_id)
            if bg_col is not None and td.outline == 0:
                fg_rgba = rgba_tuple(td.color)
                cr = _contrast_ratio(fg_rgba, bg_col)
                if cr < 3.0:
                    sug = _suggest_contrast_hex(fg_rgba, bg_col, target=4.5)
                    _add_warn(base_id, f"{cid}: контраст {cr:.1f}:1 (<3.0) -> text_color '{sug}' или outline: 1")
            if hover_color is not None and td.meta.get("role") == "label" and td.outline == 0:
                h_rgba = rgba_tuple(hover_color)
                if h_rgba[3] >= 128:
                    fg_rgba = rgba_tuple(td.color)
                    hcr = _contrast_ratio(fg_rgba, h_rgba)
                    if hcr < 2.2:
                        sug = _suggest_contrast_hex(fg_rgba, h_rgba, target=4.5)
                        _add_warn(base_id, f"{cid}: при hover текст сольётся с hover_color (контраст {hcr:.1f}:1) -> text_color '{sug}' или outline: 1")

            wrapped = wrap_text_lines(
                td.text, td.font, td.letter_x, td.alignment,
                td.x, td.text_size_x, td.text_size_y, td.outline, td.proportional, encoding,
            )
            hard_lines = td.text.replace("~N~", "~n~").split("~n~")
            if len(wrapped) > len(hard_lines):
                raw_w = max(measure_text_v640(hl, td.font, td.letter_x, td.outline, td.proportional, encoding)[0] for hl in hard_lines)
                cur_w = (td.text_size_x - td.x) if td.alignment == 1 else (td.text_size_y if td.alignment == 2 else td.x)
                need_dx = max(4.0, round(raw_w - cur_w + 4.0, 1))
                _add_warn(base_id, f"{cid}: перенос {len(hard_lines)}->{len(wrapped)} стр. -> расширить w на +{need_dx} или уменьшить letter_x")

            tx0, ty0, tx1, ty1 = measure_text_ink_v640(
                td.text, td.font, td.letter_x, td.letter_y, td.alignment,
                td.x, td.y, td.text_size_x, td.text_size_y, td.outline, td.shadow, td.proportional, encoding,
            )
            text_boxes_v.append((cid, tx0, ty0, tx1, ty1, td))

            # Screen bounds check on real ink
            if tx0 < 2.0 or ty0 < 2.0 or tx1 > 638.0 or ty1 > 446.0:
                dx_fix = (4.0 - tx0) if tx0 < 2.0 else ((636.0 - tx1) if tx1 > 638.0 else 0.0)
                dy_fix = (4.0 - ty0) if ty0 < 2.0 else ((444.0 - ty1) if ty1 > 446.0 else 0.0)
                _add_warn(base_id, f"{cid}: текст у края/вне экрана ({tx0:.1f}..{tx1:.1f}, {ty0:.1f}..{ty1:.1f}) -> сдвинуть x {dx_fix:+.1f}, y {dy_fix:+.1f}")

            # Parent padding & symmetry check on real ink
            if td.inside_box:
                bx0, by0, bx1, by1 = td.inside_box
                pad = td.inside_pad
                m_l, m_r = tx0 - bx0, bx1 - tx1
                m_t, m_b = ty0 - by0, by1 - ty1
                bw = max(1.0, bx1 - bx0)
                ink_w = max(1.0, tx1 - tx0)
                sug_lx = round(td.letter_x * (max(2.0, bw - 2.0 * max(pad, 2.0)) / ink_w), 2)
                if pad > 0.0:
                    if m_l < pad - 0.3 or m_r < pad - 0.3:
                        side = "слева" if m_l <= m_r else "справа"
                        val = min(m_l, m_r)
                        _add_warn(base_id, f"{cid}: {side} {val:.1f}u (нужно {pad:.0f}) -> letter_x {sug_lx}")
                    elif m_t < pad - 0.3 or m_b < pad - 0.3:
                        side = "сверху" if m_t <= m_b else "снизу"
                        val = min(m_t, m_b)
                        _add_warn(base_id, f"{cid}: {side} {val:.1f}u (нужно {pad:.0f}) -> уменьшить letter_y или увеличить h")
                    elif td.alignment == 2 and (abs(m_l - m_r) > 1.0 or abs(m_t - m_b) > 1.0):
                        _add_warn(base_id, f"{cid}: перекос отступов L:{m_l:.1f} R:{m_r:.1f} T:{m_t:.1f} B:{m_b:.1f} -> перецентрировать по краске")
                else:
                    if m_l < -1.0 or m_r < -1.0 or m_t < -1.0 or m_b < -1.0:
                        _add_warn(base_id, f"{cid}: выход за контейнер ({min(m_l,m_r,m_t,m_b):.1f}u) -> letter_x {sug_lx}")

    # Overlapping selectable hitboxes
    sx, sy = screen_w / 640.0, screen_h / 448.0
    for i in range(len(selectable_rects)):
        for j in range(i + 1, len(selectable_rects)):
            n1, td1, r1 = selectable_rects[i]
            n2, td2, r2 = selectable_rects[j]
            if rects_overlap(r1, r2):
                ox_u = (min(r1[2], r2[2]) - max(r1[0], r2[0])) / sx
                oy_u = (min(r1[3], r2[3]) - max(r1[1], r2[1])) / sy
                hint = f"сдвинуть {n2} x +{ox_u + 4:.1f}" if ox_u <= oy_u else f"сдвинуть {n2} y +{oy_u + 4:.1f}"
                _add_err(td2.source_id or td2.id_name, f"{n1} & {n2}: пересечение хитбоксов -> {hint}")

    # Text-on-text overlap with percentage & pair-wise allow_overlap limit
    for i in range(len(text_boxes_v)):
        for j in range(i + 1, len(text_boxes_v)):
            n1, x1a, y1a, x1b, y1b, td1 = text_boxes_v[i]
            n2, x2a, y2a, x2b, y2b, td2 = text_boxes_v[j]
            if td1.source_id and td1.source_id == td2.source_id:
                continue  # Same component (e.g. text_run letters)
            frac = overlap_fraction((x1a, y1a, x1b, y1b), (x2a, y2a, x2b, y2b))
            if frac > 0.0:
                allowed, lim = _check_overlap_rule(td1, td2, frac)
                if not allowed:
                    dy = round(y1b - y2a + 4.0, 1)
                    lim_s = f" > max {int(lim * 100)}%" if lim is not None else ""
                    _add_warn(
                        td2.source_id or td2.id_name,
                        f"{n1} & {n2}: перекрытие {int(round(frac * 100))}%{lim_s} -> сдвинуть {n2} y +{dy}",
                    )

    # Text-to-visual-object overlap / clearance (< 4.0u)
    min_gap = 4.0
    for tn, tx0, ty0, tx1, ty1, ttd in text_boxes_v:
        for vn, vx0, vy0, vx1, vy1, vtd in visual_objs_v:
            if ttd.source_id and ttd.source_id == vtd.source_id:
                continue
            frac = overlap_fraction((tx0, ty0, tx1, ty1), (vx0, vy0, vx1, vy1))
            if frac > 0.0:
                allowed, lim = _check_overlap_rule(ttd, vtd, frac)
                if not allowed:
                    move_y = round((vy0 - ty1) - min_gap, 1) if (ty0 + ty1) / 2 < (vy0 + vy1) / 2 else round((vy1 - ty0) + min_gap, 1)
                    lim_s = f" > max {int(lim * 100)}%" if lim is not None else ""
                    _add_warn(
                        ttd.source_id or ttd.id_name,
                        f"{tn} & {vn}: перекрытие {int(round(frac * 100))}%{lim_s} -> сдвинуть {tn} y {move_y:+.1f}",
                    )
            else:
                dx = max(0.0, max(vx0 - tx1, tx0 - vx1))
                dy = max(0.0, max(vy0 - ty1, ty0 - vy1))
                if max(dx, dy) < min_gap and (dx == 0.0 or dy == 0.0):
                    allowed, _ = _check_overlap_rule(ttd, vtd, 0.0)
                    if not allowed:
                        gap = max(dx, dy)
                        need = round(min_gap - gap, 1)
                        if dy > 0:
                            sign = -need if ty1 <= vy0 else need
                            _add_warn(ttd.source_id or ttd.id_name, f"{tn}: зазор {gap:.1f}u до {vn} (нужно 4) -> y {sign:+.1f}")
                        else:
                            sign = -need if tx1 <= vx0 else need
                            _add_warn(ttd.source_id or ttd.id_name, f"{tn}: зазор {gap:.1f}u до {vn} (нужно 4) -> x {sign:+.1f}")

    # Grouped 1080p UseBox drift warning (1 concise line instead of N duplicates)
    if usebox_1080_ids:
        preview_ids = ", ".join(usebox_1080_ids[:6]) + (f" (+{len(usebox_1080_ids) - 6})" if len(usebox_1080_ids) > 6 else "")
        warnings.append(
            f"1080p UseBox: {len(usebox_1080_ids)} эл. сжимаются на -1.7u ({preview_ids}) -> заменить критичные стыки на divider"
        )

    # Free-standing text (without `in`) sticking out of an enclosing panel
    for tn, tx0, ty0, tx1, ty1, ttd in text_boxes_v:
        if ttd.inside_box is not None:
            continue
        tcx, tcy = (tx0 + tx1) / 2.0, (ty0 + ty1) / 2.0
        for pid, px0, py0, px1, py1 in panel_boxes_v:
            if pid == ttd.source_id:
                continue
            # Text center or top-left is inside the panel, and it sticks out past panel edges
            starts_in = (px0 <= tx0 <= px1 and py0 <= ty0 <= py1) or (px0 <= tcx <= px1 and py0 <= tcy <= py1)
            sticks_out = tx0 < px0 - 1.0 or tx1 > px1 + 1.0 or ty0 < py0 - 1.0 or ty1 > py1 + 1.0
            if starts_in and sticks_out:
                _add_warn(
                    ttd.source_id or ttd.id_name,
                    f'{tn}: выходит за край панели {pid} -> добавить "in": "{pid}" или уменьшить letter_x',
                )
                break

    # Z-order / Layer validation (exact SA:MP pool order: global 0..2047 < player 2048..2303; samp:0x100B31A0)
    sx_u, sy_u = screen_w / 640.0, screen_h / 448.0
    immediate_layers: List[Tuple[int, str, str, Tuple[float, float, float, float], bool, bool, PrimitiveTD]] = []
    for pool_idx, td in enumerate(all_tds):
        sid = td.source_id or td.id_name
        if td.font in (0, 1, 2, 3) and td.use_box == 1:
            bx0 = td.x - 4.0 / sx_u
            bx1 = td.text_size_x + 4.0 / sx_u
            by0 = td.y - 4.0 / sy_u
            by1 = td.y + 4.0 / sy_u + 9.0 * td.letter_y
            is_opaque_rect = rgba_tuple(td.box_color)[3] >= 240
            immediate_layers.append((pool_idx, sid, td.scope, (bx0, by0, bx1, by1), is_opaque_rect, False, td))
        elif td.font in (4, 5) and td.text_size_x > 0 and td.text_size_y > 0:
            bx0, by0, bx1, by1 = td.x, td.y, td.x + td.text_size_x, td.y + td.text_size_y
            is_opaque_rect = (td.font == 4 and td.text.lower() == "ld_spac:white" and rgba_tuple(td.color)[3] >= 240)
            is_fg = td.is_visual_object or td.selectable == 1 or td.font == 5 or (td.font == 4 and td.text.lower() != "ld_spac:white")
            immediate_layers.append((pool_idx, sid, td.scope, (bx0, by0, bx1, by1), is_opaque_rect, is_fg, td))

    z_warned_pairs: set = set()
    for i in range(len(immediate_layers)):
        idx1, sid1, sc1, box1, _op1, is_fg1, td1 = immediate_layers[i]
        if not is_fg1:
            continue
        a1 = max(1e-6, (box1[2] - box1[0]) * (box1[3] - box1[1]))
        for j in range(i + 1, len(immediate_layers)):
            idx2, sid2, sc2, box2, op2, _is_fg2, td2 = immediate_layers[j]
            if not op2 or sid1 == sid2:
                continue
            pair_key = (sid1, sid2)
            if pair_key in z_warned_pairs:
                continue
            ix0, iy0 = max(box1[0], box2[0]), max(box1[1], box2[1])
            ix1, iy1 = min(box1[2], box2[2]), min(box1[3], box2[3])
            if ix1 <= ix0 or iy1 <= iy0:
                continue
            covered = ((ix1 - ix0) * (iy1 - iy0)) / a1
            if covered < 0.85:
                continue
            allowed, _ = _check_overlap_rule(td1, td2, covered)
            if allowed:
                continue
            z_warned_pairs.add(pair_key)
            pct = int(round(covered * 100))
            if sc1 == "global" and sc2 == "player":
                _add_warn(
                    sid2,
                    f"z-order: player '{sid2}' перекрывает global '{sid1}' на {pct}% (player всегда выше global) -> перенести '{sid2}' в global или '{sid1}' в player",
                )
            else:
                _add_warn(
                    sid2,
                    f"z-order: '{sid2}' полностью перекрывает '{sid1}' ({pct}%) -> объявить '{sid2}' раньше в JSON",
                )

    # Track original JSON declaration order via primitive index in resolved list (before global/player split)
    # Check 3: Font 4/5 element declared AFTER an overlapping Font 0..3 text (author tried to draw sprite/divider OVER text,
    # which is impossible in GTA:SA because CFont flushes after all Font 4/5 at gta:0x53EBB1!)
    for tn, tx0, ty0, tx1, ty1, ttd in text_boxes_v:
        t_sid = ttd.source_id or ttd.id_name
        t_order = ttd.meta.get("decl_order", -1)
        if t_order < 0:
            continue
        for _pidx, sid2, _sc2, box2, _op2, _fg2, td2 in immediate_layers:
            if td2.font not in (4, 5) or sid2 == t_sid:
                continue
            o_order = td2.meta.get("decl_order", -1)
            if o_order <= t_order:
                continue
            ix0, iy0 = max(tx0, box2[0]), max(ty0, box2[1])
            ix1, iy1 = min(tx1, box2[2]), min(ty1, box2[3])
            if ix1 <= ix0 or iy1 <= iy0:
                continue
            allowed, _ = _check_overlap_rule(ttd, td2, overlap_fraction((tx0, ty0, tx1, ty1), box2))
            if allowed:
                continue
            _add_warn(
                sid2,
                f"z-order: '{sid2}' (Font {td2.font}) объявлен после текста '{tn}', но в GTA:SA CFont всегда рисуется ПОВЕРХ Font 4/5 (gta:0x53EBB1)",
            )

    # Mixed icon types in the same horizontal row or vertical column (Font 5 models + Font 4 flat sprites)
    icon_items: List[Tuple[str, str, float, float, float, float, float, float, float]] = []
    for td in all_tds:
        ctype_m = td.meta.get("comp_type")
        if td.font == 5 and td.text_size_x > 0 and td.text_size_y > 0:
            x0, y0 = td.x, td.y
            x1, y1 = td.x + td.text_size_x, td.y + td.text_size_y
            icon_items.append(("model", _tag(td), (x0 + x1) / 2.0, (y0 + y1) / 2.0, x0, y0, x1, y1, max(td.text_size_x, td.text_size_y)))
        elif (
            ctype_m == "sprite"
            and td.font == 4
            and td.text.lower() != "ld_spac:white"
            and not (td.text.lower() == "ld_beat:chit" and max(td.text_size_x, td.text_size_y) < 18.0)
            and 14.0 <= max(td.text_size_x, td.text_size_y) <= 72.0
        ):
            x0, y0 = td.x, td.y
            x1, y1 = td.x + td.text_size_x, td.y + td.text_size_y
            icon_items.append(("sprite", _tag(td), (x0 + x1) / 2.0, (y0 + y1) / 2.0, x0, y0, x1, y1, max(td.text_size_x, td.text_size_y)))

    mixed_warned: set = set()
    for i in range(len(icon_items)):
        k1, id1, cx1, cy1, x1a, y1a, x1b, y1b, sz1 = icon_items[i]
        for j in range(i + 1, len(icon_items)):
            k2, id2, cx2, cy2, x2a, y2a, x2b, y2b, sz2 = icon_items[j]
            if k1 == k2:
                continue
            # Ignore overlapping composite layers (e.g. sprite badge behind a model)
            if overlap_fraction((x1a, y1a, x1b, y1b), (x2a, y2a, x2b, y2b)) > 0.15:
                continue
            # Icons in the same row/column have comparable dimensions
            if max(sz1, sz2) / max(1.0, min(sz1, sz2)) > 2.0:
                continue
            dx_c, dy_c = abs(cx1 - cx2), abs(cy1 - cy2)
            same_row = dy_c <= 14.0 and 18.0 <= dx_c <= 140.0
            same_col = dx_c <= 14.0 and 18.0 <= dy_c <= 70.0
            if same_row or same_col:
                axis = "row" if same_row else "col"
                m_id, s_id = (id1, id2) if k1 == "model" else (id2, id1)
                key = (axis, m_id)
                if key not in mixed_warned:
                    mixed_warned.add(key)
                    _add_warn(
                        m_id,
                        f"mixed icons ({axis}): модель '{m_id}' и спрайт '{s_id}' в одном ряду -> использовать один тип (все модели или все спрайты)",
                    )

    # Animations targeting global TDs (AnimTick only works on player TDs)
    player_ids = {td.source_id for td in player_prims if td.source_id} | {td.id_name for td in player_prims}
    global_ids = {td.source_id for td in global_prims if td.source_id} | {td.id_name for td in global_prims}
    for anim in animations:
        target = str(anim.get("target", ""))
        if not player_prims:
            warnings.append(f"anim({target or 'all'}): в экране нет player TD, AnimTick не скомпилируется -> задать scope: 'player'")
        elif target and target not in player_ids and target in global_ids:
            warnings.append(f"anim({target}): анимация на global TD не поддерживается -> сменить scope '{target}' на 'player'")

    if len(animations) > 8:
        warnings.append(f"animations: {len(animations)} (>8) -> сократить до <=8")

    stats = {
        "global_count": len(global_prims),
        "player_count": len(player_prims),
        "total_count": len(all_tds),
        "font45_slots": font45_slots,
        "selectable_count": len(selectable_rects),
        "errors": len(errors),
        "warnings": len(warnings),
        "problem_ids": sorted(issues_by_id.keys()),
    }
    return errors, warnings, stats
