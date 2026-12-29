#!/usr/bin/env python3
"""Comprehensive test suite for samp-textdraw:
1. Geometry unit tests (model squareness in grid/vstack, CFont wrap, UseBox 720p/1080p/1440p, ~n~ color persistence, exact PIL bounds)
2. Positive screen evals (dock_shop, islands_hud, radial_wheel, autolayout_inventory) -> 0 errors, valid Pawn, renders 720p & 1080p
3. Negative R5 traps eval (r5_negative_traps.json) -> must catch all critical R5 errors
4. Diversity test -> 4 consecutive plans never repeat >= 3/4 traits
5. Optional pawncc compile check if installed
"""

import json
import sys
import tempfile
from pathlib import Path

EVALS_DIR = Path(__file__).resolve().parent
SKILL_ROOT = EVALS_DIR.parent
SCRIPTS_DIR = SKILL_ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

from tdlib.dff3d import (
    clear_render_cache,
    fetch_texture_rgba,
    get_missing_textures,
    get_model_bounds,
    get_network_request_count,
    render_dff_preview,
    reset_network_counter,
)
from tdlib.director import generate_plan
from tdlib.templates import make_starter_screen
from tdlib.geometry import (
    ASPECT_16_9_RATIO,
    RES_TABLE,
    usebox_actual_height,
    usebox_params,
    wrap_text_lines,
)
from tdlib.layout import resolve_screen
from tdlib.pawn import compile_pawn, run_pawncc_check
from tdlib.render import _get_atlas_glyph, exact_rect_coords, load_font_atlases, parse_line_segments, render_primitives
from tdlib.tokens import load_tokens
from tdlib.validate import validate_primitives


def test_geometry() -> None:
    # 1. Exact PIL rectangle bounds (no +1px inflation)
    rc = exact_rect_coords(10.0, 20.0, 30.0, 38.0)
    assert rc == (10, 20, 29, 37), f"Expected (10,20,29,37), got {rc}"
    assert (rc[2] - rc[0] + 1, rc[3] - rc[1] + 1) == (20, 18)

    # 2. UseBox height differs honestly across 720p / 1080p / 1440p
    _, _, _, ly = usebox_params(100, 100, 200, 20.0, 1280, 720)
    h720 = usebox_actual_height(ly, 1, 720)
    h1080 = usebox_actual_height(ly, 1, 1080)
    h1440 = usebox_actual_height(ly, 1, 1440)
    assert abs(h720 - 20.0) < 0.05, f"720p UseBox expected 20.0, got {h720}"
    assert h1080 < h720 and h1440 < h1080, f"Expected shrinking UseBox at higher res: {h720}, {h1080}, {h1440}"

    # 3. CFont word wrapping splits narrow line
    wrapped = wrap_text_lines("Удерживайте натяжение в зеленой зоне", 1, 0.25, 1, 100.0, 180.0, 0.0)
    assert len(wrapped) >= 2, f"Expected wrap >= 2 lines, got {wrapped}"

    # 4. ~n~ color persistence across lines (exact CHudColours ~r~ = #B4191D, gta:0xBAB22C)
    base_col = (245, 245, 245, 255)
    segs1, col_after = parse_line_segments("Первая ~r~красная", base_col)
    segs2, _ = parse_line_segments("вторая строка", col_after)
    assert segs2[0][1] == (180, 25, 29, 255), f"Color did not persist across ~n~: {segs2}"

    # 5. Model squareness inside grid & vstack (never squished!)
    tokens = load_tokens("industrial_graphite")
    grid_screen = {
        "screen": "grid_model_test",
        "components": [
            {
                "type": "grid",
                "x": 100,
                "y": 100,
                "w": 300,
                "h": 120,
                "cols": 3,
                "gap": 6,
                "children": [
                    {"use": "model", "id": "m1", "model": 524},
                    {"use": "model", "id": "m2", "model": 524},
                    {"use": "model", "id": "m3", "model": 524},
                ],
            }
        ],
    }
    g, p, _, _ = resolve_screen(grid_screen, tokens, 1280, 720)
    models = [td for td in g + p if td.font == 5]
    assert len(models) == 3
    for m in models:
        actual_ratio = m.text_size_y / m.text_size_x
        assert abs(actual_ratio - ASPECT_16_9_RATIO) < 0.03, (
            f"Model {m.id_name} squished! {m.text_size_x}x{m.text_size_y} (ratio {actual_ratio:.3f} != {ASPECT_16_9_RATIO:.3f})"
        )
    # 6. Font atlas row 9 (A, g=155) vs row 12 (M, g=203) must have identical rendered height & baseline
    atlases = load_font_atlases()
    if 0 in atlases:
        ga = _get_atlas_glyph(0, 155, 32, 17, (255, 255, 255, 255))
        gm = _get_atlas_glyph(0, 203, 32, 17, (255, 255, 255, 255))
        ba, bm = ga.getbbox(), gm.getbbox()
        assert abs((ba[3] - ba[1]) - (bm[3] - bm[1])) <= 1, f"Row 9 vs Row 12 glyph height mismatch: {ba} vs {bm}"
        assert abs(ba[1] - bm[1]) <= 1, f"Row 9 vs Row 12 baseline mismatch: {ba} vs {bm}"
    print("[PASS] Geometry tests (PIL bounds, UseBox 720p/1080p/1440p, CFont wrap, ~n~ color, model squareness, atlas UV)")


def test_positive_screens(include_dir: Path | None = None) -> tuple[bool, str]:
    screens = ["dock_shop.json", "islands_hud.json", "radial_wheel.json", "usebox_calibration.json"]
    pawncc_ran = False
    inc_label_used = ""

    with tempfile.TemporaryDirectory() as tmp:
        out_dir = Path(tmp)
        last_inc_code = ""
        for fname in screens:
            path = EVALS_DIR / fname
            if not path.exists():
                continue
            screen = json.loads(path.read_text(encoding="utf-8"))
            tokens = load_tokens(screen.get("theme"))
            for res in ("720p", "1080p"):
                w, h = RES_TABLE[res]["16:9"]
                g, p, methods, cw = resolve_screen(screen, tokens, w, h)
                errs, warns, stats = validate_primitives(g, p, screen.get("animations", []), cw, screen.get("encoding", "sanltd"), w, h)
                assert len(errs) == 0, f"{fname} [{res}] failed with errors: {errs}"
                render_primitives(
                    g, p, out_dir / f"{path.stem}_{res}_preview.png", out_dir / f"{path.stem}_{res}_debug.png", stats, "16:9", res, "night"
                )
                if res == "720p":
                    inc_code = compile_pawn(screen, g, p, methods, use_runtime=True)
                    last_inc_code = inc_code
                    inc_path = out_dir / f"{path.stem}.gen.inc"
                    inc_path.write_text(inc_code, encoding="utf-8")
                    assert "InitGlobal()" in inc_code and "Show(playerid)" in inc_code
                    rc, out_txt, inc_label = run_pawncc_check(inc_path, inc_code, include_dir=include_dir)
                    if rc is not None:
                        pawncc_ran = True
                        inc_label_used = inc_label
                        assert rc == 0, f"pawncc failed on {fname} [{inc_label}]:\n{out_txt}"
            print(f"[PASS] Screen eval: {fname} (0 errors at 720p & 1080p, Pawn OK)")

        # Also compile all screens in project ui/screens/*.json if present
        ui_screens_dir = SKILL_ROOT.parent / "ui" / "screens"
        if ui_screens_dir.exists() and pawncc_ran:
            ui_count = 0
            for spath in sorted(ui_screens_dir.glob("*.json")):
                sc = json.loads(spath.read_text(encoding="utf-8"))
                tok = load_tokens(sc.get("theme"))
                w, h = RES_TABLE["720p"].get(sc.get("aspect", "16:9"), (1280, 720))
                g, p, methods, cw = resolve_screen(sc, tok, w, h)
                inc_code = compile_pawn(sc, g, p, methods, use_runtime=True)
                inc_path = out_dir / f"{spath.stem}.gen.inc"
                inc_path.write_text(inc_code, encoding="utf-8")
                rc, out_txt, inc_label = run_pawncc_check(inc_path, inc_code, include_dir=include_dir)
                assert rc == 0, f"pawncc failed on ui/screens/{spath.name} [{inc_label}]:\n{out_txt}"
                ui_count += 1
            if ui_count:
                print(f"[PASS] Project ui/screens pawncc check: {ui_count}/{ui_count} screens (0 errors, 0 warnings; {inc_label_used})")

        # Negative pawncc tests: broken .inc AND warning-emitting .inc MUST fail!
        if pawncc_ran and last_inc_code:
            broken_inc = out_dir / "broken_test.gen.inc"
            broken_code = last_inc_code.replace("ExitGlobal()\n{", "ExitGlobal()\n{\n    INTENTIONALLY_UNDEF_VAR = 1;")
            broken_inc.write_text(broken_code, encoding="utf-8")
            rc_b, out_b, _ = run_pawncc_check(broken_inc, broken_code, include_dir=include_dir)
            assert rc_b is not None and rc_b != 0, f"Negative pawncc test failed: broken .inc compiled!\n{out_b}"

            warn_inc = out_dir / "warn_test.gen.inc"
            warn_code = last_inc_code.replace("ExitGlobal()\n{", "ExitGlobal()\n{\n    new unused_var_for_test;")
            warn_inc.write_text(warn_code, encoding="utf-8")
            rc_w, out_w, _ = run_pawncc_check(warn_inc, warn_code, include_dir=include_dir)
            assert rc_w is not None and rc_w != 0, f"Negative pawncc warning test failed: warning passed with rc=0!\n{out_w}"
            print("[PASS] Negative pawncc tests: broken stock & warning-emitting stock both fail compilation")

    return pawncc_ran, inc_label_used


def test_regressions() -> None:
    # 1. capsule never selected for tall modal frame (seed=7) + tall capsule triggers warning
    plan7 = generate_plan(seed=7, skeleton="modal")
    assert plan7["silhouette"] != "capsule", f"modal seed=7 picked capsule: {plan7}"
    s7 = make_starter_screen(
        "modal_7", "modal", plan7["theme"], plan7["silhouette"], 7,
        indicator=plan7["indicator"], accent_position=plan7["accent_position"], density=plan7["density"],
    )
    g, p, _, cw = resolve_screen(s7, load_tokens(s7["theme"]), 1280, 720)
    errs, warns, _ = validate_primitives(g, p, [], cw, "sanltd", 1280, 720, prefix=s7["prefix"])
    assert len(errs) == 0, f"modal seed=7 starter had errors: {errs}"

    tall_cap = {"screen": "bad_cap", "components": [{"use": "capsule", "id": "big", "x": 100, "y": 50, "w": 300, "h": 240}]}
    g2, p2, _, cw2 = resolve_screen(tall_cap, load_tokens(), 1280, 720)
    _, w2, _ = validate_primitives(g2, p2, [], cw2, "sanltd", 1280, 720)
    assert any("capsule" in x for x in w2), f"Expected tall capsule warning, got {w2}"

    # 2. Legacy `name` field produces unique Pawn prefix (not UI_Show)
    legacy = {"name": "LegacyShop", "components": [{"use": "text", "id": "t", "x": 100, "y": 100, "text": "HI"}]}
    gl, pl, ml, _ = resolve_screen(legacy, load_tokens(), 1280, 720)
    inc_leg = compile_pawn(legacy, gl, pl, ml)
    assert "LegacyShop_Show(playerid)" in inc_leg and "UI_Show" not in inc_leg

    # 3. HUD isolation: islands / layer:hud never registers in TDUI modal registry or ESC
    hud_screen = json.loads((EVALS_DIR / "islands_hud.json").read_text(encoding="utf-8"))
    gh, ph, mh, _ = resolve_screen(hud_screen, load_tokens(hud_screen.get("theme")), 1280, 720)
    inc_hud = compile_pawn(hud_screen, gh, ph, mh)
    assert "TDUI_RegisterScreen" not in inc_hud and "TDUI_SetActive" not in inc_hud and "OnClickTD" not in inc_hud and "SelectTextDraw" not in inc_hud

    # 4. Animations emit 30 FPS AnimTick timer + KillTimer
    anim_screen = dict(hud_screen)
    anim_screen["animations"] = [{"type": "pulse", "target": "hp_bar", "period_ms": 900}]
    inc_anim = compile_pawn(anim_screen, gh, ph, mh)
    assert "HUD_AnimTick(playerid)" in inc_anim and "SetTimerEx" in inc_anim and "KillTimer" in inc_anim

    # 5. Director traits (indicator, accent_position, density) genuinely change starter output
    st_a = make_starter_screen("a", "modal", "cobalt_noir", "panel", 1, indicator="progress_bar", accent_position="top_bar", density="compact")
    st_b = make_starter_screen("b", "modal", "cobalt_noir", "panel", 1, indicator="segmented_bar", accent_position="left_strip", density="spacious")
    assert st_a["accent_position"] != st_b["accent_position"]
    assert st_a["slots"]["main"]["gap"] != st_b["slots"]["main"]["gap"]
    assert st_a["slots"]["main"]["children"][1]["use"] != st_b["slots"]["main"]["children"][1]["use"]

    # 6. Model rotation: view presets, index auto-rot, SetModelRot, spin animation, zoom<=0 error, upside-down warn
    m_screen = {
        "screen": "showroom",
        "prefix": "CAR",
        "components": [
            {"use": "model", "id": "hero", "x": 100, "y": 100, "w": 90, "model": 411},  # auto from models_index -> (-15, 0, -45), z=1.0
            {"use": "model", "id": "side", "x": 220, "y": 100, "w": 90, "model": 1240, "view": "side_right", "rot_offset": [0, 0, 10]},
        ],
        "animations": [{"type": "spin", "target": "hero", "speed_deg": 4.0}],
    }
    gm, pm, mm, cwm = resolve_screen(m_screen, load_tokens(), 1280, 720)
    assert pm[0].rot == (-15.0, 0.0, -45.0) and pm[0].zoom == 1.0, f"Auto-rot failed: {pm[0].rot}, {pm[0].zoom}"
    assert pm[1].rot == (0.0, 0.0, 100.0), f"View+offset failed: {pm[1].rot}"
    inc_m = compile_pawn(m_screen, gm, pm, mm)
    assert "CAR_SetModelRot_hero(" in inc_m and "PlayerTextDrawSetPreviewRot" in inc_m and "CAR_AnimTick(playerid)" in inc_m

    bad_m = {"screen": "badm", "components": [{"use": "model", "id": "m", "x": 100, "y": 100, "w": 80, "model": 411, "rot": [180, 0, 0], "zoom": 0.0}]}
    gb, pb, _, cwb = resolve_screen(bad_m, load_tokens(), 1280, 720)
    eb, wb, _ = validate_primitives(gb, pb, [], cwb, "sanltd", 1280, 720)
    assert any("zoom=" in e for e in eb), f"Expected zoom<=0 error, got {eb}"
    assert any("перевёрнута" in w for w in wb), f"Expected upside-down warn, got {wb}"

    # 7. Acceptance tests (all 5 MUST produce warnings!)
    tok = load_tokens("cobalt_noir")
    # 7a. Button with long label -> warning (and fit:shrink fixes or errors if impossible)
    btn_long = {"screen": "t_btn", "components": [{"use": "button", "id": "buy", "x": 100, "y": 100, "w": 60, "h": 24, "label": "ОЧЕНЬ ДЛИННАЯ КНОПКА КУПИТЬ"}]}
    g, p, _, cw = resolve_screen(btn_long, tok, 1280, 720)
    _, wb1, st1 = validate_primitives(g, p, [], cw, "sanltd", 1280, 720)
    assert any("buy/label" in w and "letter_x" in w for w in wb1), f"7a long button expected warning, got {wb1}"

    btn_shrink_fail = {"screen": "t_btn2", "components": [{"use": "button", "id": "buy", "x": 100, "y": 100, "w": 24, "h": 18, "label": "НЕВОЗМОЖНО ДЛИННЫЙ ТЕКСТ", "fit": "shrink"}]}
    g, p, _, cw = resolve_screen(btn_shrink_fail, tok, 1280, 720)
    eb2, _, _ = validate_primitives(g, p, [], cw, "sanltd", 1280, 720)
    assert any("не влезает" in e for e in eb2), f"7a fit:shrink impossible expected error, got {eb2}"

    # 7b. Text near/outside screen edge -> warning
    edge_txt = {"screen": "t_edge", "components": [{"use": "text", "id": "edge", "x": 615, "y": 20, "text": "ЗА КРАЕМ ЭКРАНА", "font": 2, "letter_x": 0.30, "letter_y": 1.3}]}
    g, p, _, cw = resolve_screen(edge_txt, tok, 1280, 720)
    _, wb_edge, _ = validate_primitives(g, p, [], cw, "sanltd", 1280, 720)
    assert any("края/вне экрана" in w for w in wb_edge), f"7b edge text expected warning, got {wb_edge}"

    # 7c. Overflowing vstack -> warning
    ov_stack = {
        "screen": "t_ov",
        "components": [{
            "use": "vstack", "id": "menu", "x": 100, "y": 100, "w": 160, "h": 40, "gap": 6,
            "children": [
                {"use": "button", "id": "b1", "h": 20, "label": "A", "action": "a"},
                {"use": "button", "id": "b2", "h": 20, "label": "B", "action": "b"},
                {"use": "button", "id": "b3", "h": 20, "label": "C", "action": "c"},
            ],
        }],
    }
    g, p, _, cw = resolve_screen(ov_stack, tok, 1280, 720)
    _, wb_ov, _ = validate_primitives(g, p, [], cw, "sanltd", 1280, 720)
    assert any("переполнение vstack" in w for w in wb_ov), f"7c overflowing vstack expected warning, got {wb_ov}"

    # 7d. RP overlapping МОЛДОВА exceeding pair-wise allow_overlap max -> warning
    rp_over = {
        "screen": "t_rp",
        "components": [
            {"use": "text", "id": "moldova", "x": 320, "y": 100, "text": "МОЛДОВА", "font": 2, "alignment": 2, "letter_x": 0.55, "letter_y": 2.6, "outline": 2},
            {"use": "text", "id": "rp", "x": 320, "y": 108, "text": "RP", "font": 3, "alignment": 2, "letter_x": 0.95, "letter_y": 3.2, "outline": 1, "allow_overlap": {"with": "moldova", "max": 0.10}},
        ],
    }
    g, p, _, cw = resolve_screen(rp_over, tok, 1280, 720)
    _, wb_rp, _ = validate_primitives(g, p, [], cw, "sanltd", 1280, 720)
    assert any("перекрытие" in w and "max 10%" in w for w in wb_rp), f"7d RP over МОЛДОВА expected overlap warning, got {wb_rp}"

    # 7e. Honest 1080p check on SAME coords as .inc -> UseBox drift warning
    box_1080 = {"screen": "t_1080", "components": [{"use": "panel", "id": "bar", "x": 100, "y": 100, "w": 200, "h": 14, "color": "$surface"}]}
    g, p, _, cw = resolve_screen(box_1080, tok, 1280, 720)
    _, wb_1080, _ = validate_primitives(g, p, [], [], "sanltd", 1920, 1080)
    assert any("1080p UseBox" in w for w in wb_1080), f"7e 1080p UseBox drift expected warning, got {wb_1080}"

    # 7f. Relative positioning (`in`, `below`, `align_left`) + `group` + `text_run` (>12 deg warn)
    rel_sc = {
        "screen": "t_rel",
        "components": [
            {"use": "group", "id": "grp", "x": 50, "y": 50, "scale": 1.0, "children": [
                {"use": "panel", "id": "card", "x": 0, "y": 0, "w": 160, "h": 60, "padding": 6, "color": "$surface"},
                {"use": "text", "id": "ttl", "in": "card", "align": "center", "valign": "middle", "text": "ЗАГОЛОВОК", "font": 2, "letter_x": 0.22, "letter_y": 1.0},
                {"use": "text", "id": "sub", "below": "ttl", "align_left": "ttl", "gap": 4, "text": "ПОДПИСЬ", "font": 1, "letter_x": 0.16, "letter_y": 0.8},
            ]},
            {"use": "text_run", "id": "steep", "x": 320, "y": 250, "text": "НАКЛОН", "angle": 18.0, "shadow_offset": [-1.5, 2.0]},
        ],
    }
    g, p, _, cw = resolve_screen(rel_sc, tok, 1280, 720)
    _, wb_rel, _ = validate_primitives(g, p, [], cw, "sanltd", 1280, 720)
    assert any("лесенка" in w for w in wb_rel), f"7f steep text_run expected staircase warning, got {wb_rel}"

    # 8. Audit regressions: blanket allow_overlap:true, bad relative refs (no KeyError), unknown keys,
    #    panel off-screen, text sticking out of panel without `in`, global anim, group scale max_w/padding, grouped 1080p
    blanket = {
        "screen": "t_blk",
        "components": [
            {"use": "text", "id": "a", "x": 100, "y": 100, "text": "FIRST", "font": 2, "letter_x": 0.4, "letter_y": 2.0},
            {"use": "text", "id": "b", "x": 102, "y": 102, "text": "SECOND", "font": 2, "letter_x": 0.4, "letter_y": 2.0, "allow_overlap": True},
        ],
    }
    g, p, _, cw = resolve_screen(blanket, tok, 1280, 720)
    _, w_blk, _ = validate_primitives(g, p, [], cw, "sanltd", 1280, 720)
    assert any("allow_overlap: true запрещён" in w for w in w_blk), f"Expected blanket allow_overlap warn, got {w_blk}"
    assert any("перекрытие" in w for w in w_blk), f"Blanket true must NOT silence overlap: {w_blk}"

    bad_refs = {
        "screen": "t_ref",
        "components": [
            {"use": "text", "id": "t1", "in": "missing_parent", "aling": "center", "leter_x": 0.2, "text": "X"},
            {"use": "text", "id": "t2", "below": "later_el", "text": "Y"},
            {"use": "panel", "id": "later_el", "x": 580, "y": 100, "w": 100, "h": 40, "color": "$surface"},
            {"use": "panel", "id": "card", "x": 100, "y": 200, "w": 60, "h": 30, "color": "$surface"},
            {"use": "text", "id": "stick", "x": 110, "y": 208, "text": "ОЧЕНЬ ДЛИННЫЙ ТЕКСТ БЕЗ IN", "font": 2, "letter_x": 0.25, "letter_y": 1.0},
        ],
        "animations": [{"type": "pulse", "target": "stick", "period_ms": 800}],
    }
    g, p, _, cw = resolve_screen(bad_refs, tok, 1280, 720)
    e_ref, w_ref, _ = validate_primitives(g, p, bad_refs["animations"], cw, "sanltd", 1280, 720)
    assert any("missing_parent" in e for e in e_ref) and any("объявлен" in e or "ниже" in e for e in e_ref), f"Bad ref errors missing: {e_ref}"
    assert any("aling" in w and "align" in w for w in w_ref), f"Unknown key aling not caught: {w_ref}"
    assert any("leter_x" in w and "letter_x" in w for w in w_ref), f"Unknown key leter_x not caught: {w_ref}"
    assert any("панель за краем экрана" in w for w in w_ref), f"Off-screen panel not caught: {w_ref}"
    assert any("выходит за край панели card" in w for w in w_ref), f"Text sticking out of panel not caught: {w_ref}"
    assert any("global TD" in w or "нет player TD" in w for w in w_ref), f"Global animation not caught: {w_ref}"

    grp_sc = {
        "screen": "t_grp",
        "components": [{
            "use": "group", "id": "g", "x": 100, "y": 100, "scale": 0.5,
            "children": [{"use": "button", "id": "b", "x": 0, "y": 0, "w": 100, "h": 40, "padding": 8, "label": "OK"}],
        }],
    }
    g, p, _, _ = resolve_screen(grp_sc, tok, 1280, 720)
    btn_lbl = [td for td in g + p if td.font in (1, 2)][0]
    assert abs(btn_lbl.inside_pad - 4.0) < 0.01, f"group scale did not scale padding: {btn_lbl.inside_pad}"

    multi_box = {"screen": "t_mb", "components": [
        {"use": "panel", "id": f"p{i}", "x": 100, "y": 50 + i * 20, "w": 100, "h": 14, "color": "$surface"} for i in range(5)
    ]}
    g, p, _, _ = resolve_screen(multi_box, tok, 1280, 720)
    _, w_mb, _ = validate_primitives(g, p, [], [], "sanltd", 1920, 1080)
    u1080 = [w for w in w_mb if "1080p UseBox" in w]
    assert len(u1080) == 1 and "5 эл." in u1080[0], f"Expected 1 grouped 1080p warning, got {u1080}"

    print("[PASS] Regressions + 5 Acceptance + 8 Audit checks")


def test_negative_traps() -> None:
    path = EVALS_DIR / "r5_negative_traps.json"
    if not path.exists():
        print("[SKIP] r5_negative_traps.json not found")
        return
    screen = json.loads(path.read_text(encoding="utf-8"))
    tokens = load_tokens()
    g, p, _, cw = resolve_screen(screen, tokens, 1280, 720)
    errs, warns, _ = validate_primitives(g, p, [], cw, "sanltd", 1280, 720)
    assert len(errs) >= 4, f"Expected >= 4 R5 trap errors, got {len(errs)}: {errs}"
    print(f"[PASS] Negative R5 traps eval: caught {len(errs)} error(s) and {len(warns)} warning(s)")


def test_diversity() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        hist = Path(tmp) / "history.json"
        plans = []
        for s in (101, 202, 303, 404):
            pl = generate_plan(seed=s, history_path=hist, record=True)
            plans.append(pl)
        keys = ("skeleton", "silhouette", "indicator", "accent_position")
        for i in range(len(plans)):
            for j in range(i + 1, len(plans)):
                matches = sum(1 for k in keys if plans[i][k] == plans[j][k])
                assert matches < 3, f"Plans {i} and {j} too similar ({matches}/4): {plans[i]} vs {plans[j]}"
    print("[PASS] Diversity anti-repetition test (4 consecutive plans all < 3/4 trait overlap)")


def test_dff_textures() -> None:
    """Stage 2 acceptance: UV + Z-buffer textured models (1084 & 411), 0 network requests on cached rebuild, no >6000 tri decimation."""
    # Verify 1084 (wheel) and 411 (Infernus) render with cached textures and 0 network requests on repeat
    clear_render_cache()
    reset_network_counter()
    for mid, rot, vc in [(1084, (0.0, 0.0, 90.0), None), (411, (-15.0, 0.0, -45.0), (3, 1))]:
        b = get_model_bounds(mid, allow_network=False)
        if b is None:
            print(f"[SKIP] DFF cache empty for #{mid} (run `td.py models {mid} --fetch` online once)")
            return
        img = render_dff_preview(mid, rot, zoom=1.0, veh_colors=vc, size=128, allow_network=False)
        assert img is not None, f"Failed to render cached model #{mid}"
        import numpy as np
        arr = np.asarray(img)
        opaque = int((arr[:, :, 3] > 0).sum())
        assert opaque > 500, f"Model #{mid} rendered too few opaque pixels: {opaque}"
        # Check axis recommendation: 1084 wheel -> X thinnest -> (0,0,90); 411 vehicle -> (-15,0,-45) + 4 wheels cloned!
        if mid == 1084:
            assert b["thinnest_axis"] == "X" and b["recommended_rot"] == (0.0, 0.0, 90.0), f"1084 axis mismatch: {b}"
        if mid == 411:
            assert b["recommended_rot"] == (-15.0, 0.0, -45.0), f"411 vehicle should recommend 3/4 view, got {b}"
            assert b["tris"] > 3000, f"411 vehicle missing cloned wheels (tris={b['tris']})"
        assert get_missing_textures(mid) == [], f"Expected all cached textures for #{mid}, missing: {get_missing_textures(mid)}"

    # Second pass with allow_network=True MUST make 0 network requests (everything served from disk cache)
    clear_render_cache()
    reset_network_counter()
    for mid, rot, vc in [(1084, (0.0, 0.0, 90.0), None), (411, (-15.0, 0.0, -45.0), (3, 1))]:
        img = render_dff_preview(mid, rot, zoom=1.0, veh_colors=vc, size=128, allow_network=True)
        assert img is not None
    assert get_network_request_count() == 0, f"Repeat render made {get_network_request_count()} network requests!"

    # Missing texture returns None gracefully (offline)
    assert fetch_texture_rgba(["nonexistent_txd_xyz"], "missing_tex_abc", allow_network=False) is None

    # Ensure dff3d.py has no triangle decimation cap
    dff_src = (SCRIPTS_DIR / "tdlib" / "dff3d.py").read_text(encoding="utf-8")
    assert "len(order) > 6000" not in dff_src, "Triangle decimation cap still present in dff3d.py!"
    # Skin orientation check: all cached ped DFFs (special, standard, 0.3.7 custom) must stand upright along Z
    for skin_id in (294, 280, 300):
        sb = get_model_bounds(skin_id, allow_network=False)
        if sb is not None:
            assert sb["size"][2] > 1.5 and sb["size"][2] > sb["size"][0] and sb["size"][2] > sb["size"][1], (
                f"Skin #{skin_id} is not upright along Z: size={sb['size']}"
            )
            assert sb["recommended_rot"] == (0.0, 0.0, -20.0), f"Skin #{skin_id} bad rec rot: {sb['recommended_rot']}"
    # Font 5 RT edge clip guard: #2214 at zoom=0.86 must warn about RT margin < 16px, while zoom=1.12 passes cleanly
    if get_model_bounds(2214, allow_network=False) is not None:
        clip_sc = {"screen": "t_rtclip", "components": [{"use": "model", "id": "m_clip", "x": 200, "y": 100, "w": 96, "model": 2214, "rot": [-28, 10, -148], "zoom": 0.86}]}
        gc, pc, _, cwc = resolve_screen(clip_sc, load_tokens(), 1280, 720)
        _, wc, _ = validate_primitives(gc, pc, [], cwc, "sanltd", 1280, 720)
        assert any("256x256 RT" in w for w in wc), f"Expected RT clip warning for #2214 zoom=0.86, got {wc}"
        ok_sc = {"screen": "t_rtok", "components": [{"use": "model", "id": "m_ok", "x": 200, "y": 100, "w": 118, "model": 2214, "rot": [-28, 10, -148], "zoom": 1.35}]}
        go, po, _, cwo = resolve_screen(ok_sc, load_tokens(), 1280, 720)
        _, wo, _ = validate_primitives(go, po, [], cwo, "sanltd", 1280, 720)
        assert not any("256x256 RT" in w for w in wo), f"Unexpected RT clip warning for #2214 zoom=1.35: {wo}"
    # Stage 3 + Sprites + SetModel/SetVisible/Hover-contrast checks
    from tdlib.render import render_model_angles_sheet
    from tdlib.sprites import get_sprite_image, get_sprite_net_counter, render_sprites_sheet, reset_sprite_net_counter
    with tempfile.TemporaryDirectory() as tmp:
        ang_p = render_model_angles_sheet(1084, Path(tmp) / "ang1084.png", allow_network=False)
        assert ang_p is not None and ang_p.exists() and ang_p.stat().st_size > 5000, "8-angle sheet failed for #1084"
        # Cached sprite must load with 0 network requests even when allow_network=True
        reset_sprite_net_counter()
        sp_up = get_sprite_image("LD_BEAT:up", allow_network=True)
        if sp_up is not None:
            assert get_sprite_net_counter() == 0, f"Cached sprite made {get_sprite_net_counter()} network requests!"
            sh_p = render_sprites_sheet(["LD_BEAT:chit", "LD_BEAT:up", "LD_SPAC:white"], Path(tmp) / "spr.png", allow_network=False)
            assert sh_p is not None and sh_p.exists() and sh_p.stat().st_size > 2000

    # Check SetModel_, SetVisible_, hover_color contrast warning, --annotate, and inspect --hover
    from tdlib.render import render_annotated_preview, render_inspect_sheet
    hov_sc = {
        "screen": "hov_test",
        "prefix": "HOV",
        "hover_color": "#1DB954FF",
        "components": [
            {"use": "button", "id": "b1", "x": 100, "y": 100, "w": 80, "h": 24, "label": "PLAY", "color": "#1A1E24FF", "text_color": "#1DB954FF", "action": "play"},
            {"use": "model", "id": "m1", "x": 200, "y": 100, "w": 60, "model": 1084},
        ],
    }
    gh, ph, mh, cwh = resolve_screen(hov_sc, load_tokens(), 1280, 720)
    _, wh, st_h = validate_primitives(gh, ph, [], cwh, "sanltd", 1280, 720, hover_color=0x1DB954FF)
    assert any("hover_color" in w for w in wh), f"Expected hover contrast warning, got {wh}"
    inc_h = compile_pawn(hov_sc, gh, ph, mh)
    assert "HOV_SetModel_m1(" in inc_h and "HOV_SetVisible_b1(" in inc_h and "HOV_SetVisible_m1(" in inc_h
    with tempfile.TemporaryDirectory() as tmp:
        ann_p = render_annotated_preview(gh, ph, Path(tmp) / "ann.png", st_h)
        assert ann_p.exists() and ann_p.stat().st_size > 2000
        hov_p = render_inspect_sheet(gh, ph, ["b1"], Path(tmp) / "hov.png", st_h, hover_color=0x1DB954FF)
        assert hov_p is not None and hov_p.exists() and hov_p.stat().st_size > 2000

    m_idx = json.loads((SKILL_ROOT / "data" / "models_index.json").read_text(encoding="utf-8"))
    assert all(it.get("verified") in ("preview_only", "in_game") for it in m_idx), "models_index missing verified field"
    spr_cat = json.loads((SKILL_ROOT / "data" / "sprites_catalog.json").read_text(encoding="utf-8"))
    assert len(spr_cat) >= 400, f"Expected >= 400 sprites in sprites_catalog.json, got {len(spr_cat)}"
    # open.mp crash & limit guards: empty string, tilde after 255 bytes, font > 5, bad alignment, letter_x <= 0, model < 0, >100 sprites
    from tdlib.geometry import PrimitiveTD
    omp_traps = [
        PrimitiveTD(id_name="T_EMPTY", scope="global", x=10, y=10, text="", font=1, letter_x=0.2, letter_y=1.0),
        PrimitiveTD(id_name="T_TILDE255", scope="global", x=10, y=30, text=("A" * 260) + "~r~CRASH", font=1, letter_x=0.2, letter_y=1.0),
        PrimitiveTD(id_name="T_BADFONT", scope="global", x=10, y=50, text="HI", font=17, letter_x=0.2, letter_y=1.0),
        PrimitiveTD(id_name="T_BADALIGN", scope="global", x=10, y=70, text="HI", font=1, alignment=0, letter_x=0.2, letter_y=1.0),
        PrimitiveTD(id_name="T_BADLX", scope="global", x=10, y=90, text="HI", font=1, letter_x=0.0, letter_y=1.0),
        PrimitiveTD(id_name="T_BADF4", scope="global", x=10, y=110, text="LD_SPAC: белый", font=4, text_size_x=10, text_size_y=10),
        PrimitiveTD(id_name="T_BADMOD", scope="global", x=10, y=130, text="_", font=5, model=-1, text_size_x=40, text_size_y=50),
    ]
    e_omp, _, _ = validate_primitives(omp_traps, [], [], [], "sanltd", 1280, 720)
    for needle in ("пустая строка", "255-го байта", "вне 0..5", "alignment=0", "letter_x=0.0", "ASCII", "вне 0..19999"):
        assert any(needle in e for e in e_omp), f"open.mp trap '{needle}' not caught! got: {e_omp}"
    spr_101 = [PrimitiveTD(id_name=f"S{i}", scope="global", x=10 + (i % 20) * 10, y=10 + (i // 20) * 10, text="LD_SPAC:white", font=4, text_size_x=5, text_size_y=5) for i in range(101)]
    _, w_spr, _ = validate_primitives(spr_101, [], [], [], "sanltd", 1280, 720)
    assert any("101/100 Font 4" in w for w in w_spr), f"Expected >100 Font 4 sprite warning, got {w_spr}"

    # GameText special arrow/symbol tags (~u~ ~d~ ~<~ ~>~ ~]~) measurement & render
    from tdlib.geometry import measure_text_v640
    from tdlib.render import render_primitives
    w_plain = measure_text_v640("PREV", 1, 0.25, 0, 1, "sanltd")[0]
    w_arrow = measure_text_v640("~<~ PREV ~>~", 1, 0.25, 0, 1, "sanltd")[0]
    assert w_arrow > w_plain + 6.0, f"Arrow tags ~<~/~>~ not measured: plain={w_plain}, arrow={w_arrow}"
    with tempfile.TemporaryDirectory() as tmp:
        td_tags = [PrimitiveTD(id_name="GT_TAGS", scope="global", x=100, y=100, text="~u~ ~d~ ~<~ ~>~ ~]~", font=1, letter_x=0.25, letter_y=1.0, outline=1)]
        p_tag, _, _ = render_primitives(td_tags, [], Path(tmp) / "tags.png", None, {"global_count": 1, "player_count": 0, "font45_slots": 0})
        assert p_tag.exists() and p_tag.stat().st_size > 2000

    # Input schema & type safety fuzz tests (must return structured errors, never crash)
    tok_f = load_tokens()
    fuzz_cases = [
        ("missing_components", {"screen": "x"}),
        ("components_not_list", {"screen": "x", "components": "bad"}),
        ("bad_use", {"screen": "x", "components": [{"use": "nonexistent", "id": "a", "x": 10, "y": 10}]}),
        ("str_coords", {"screen": "x", "components": [{"use": "text", "id": "a", "x": "abc", "y": 10, "text": "hi"}]}),
        ("none_color", {"screen": "x", "components": [{"use": "panel", "id": "a", "x": 10, "y": 10, "w": 50, "h": 20, "color": None}]}),
        ("bad_hex_color", {"screen": "x", "components": [{"use": "panel", "id": "a", "x": 10, "y": 10, "w": 50, "h": 20, "color": "#ZZZZ"}]}),
        ("bad_rot_len", {"screen": "x", "components": [{"use": "model", "id": "m", "x": 10, "y": 10, "w": 50, "model": 411, "rot": [10, 20]}]}),
        ("bad_veh_col", {"screen": "x", "components": [{"use": "model", "id": "m", "x": 10, "y": 10, "w": 50, "model": 411, "veh_colors": [1]}]}),
        ("dup_ids", {"screen": "x", "components": [{"use": "text", "id": "a", "x": 10, "y": 10, "text": "1"}, {"use": "text", "id": "a", "x": 10, "y": 30, "text": "2"}]}),
        ("bad_prefix", {"screen": "x", "prefix": "123-BAD!", "components": [{"use": "text", "id": "a", "x": 10, "y": 10, "text": "hi"}]}),
        ("nan_zoom", {"screen": "x", "components": [{"use": "model", "id": "m", "x": 10, "y": 10, "w": 50, "model": 411, "zoom": float("nan")}]}),
    ]
    for fname, fsc in fuzz_cases:
        gf, pf, _, cwf = resolve_screen(fsc, tok_f, 1280, 720)
        ef, _, _ = validate_primitives(gf, pf, [], cwf, "sanltd", 1280, 720)
        assert len(ef) >= 1, f"Schema fuzz case '{fname}' produced 0 errors!"

    # Z-order / layer validation tests:
    # 1) player opaque panel covering global model/sprite (pool order global < player)
    z_scope_sc = {
        "screen": "z_scope",
        "components": [
            {"use": "panel", "id": "bg_p", "scope": "player", "x": 100, "y": 100, "w": 120, "h": 120, "color": "#18181AFF"},
            {"use": "sprite", "id": "ic_g", "scope": "global", "x": 130, "y": 130, "w": 24, "h": 30, "sprite": "LD_BEAT:chit", "color": "#FFFFFFFF"},
        ],
    }
    gz1, pz1, _, cwz1 = resolve_screen(z_scope_sc, tok_f, 1280, 720)
    _, wz1, _ = validate_primitives(gz1, pz1, [], cwz1, "sanltd", 1280, 720)
    assert any("z-order: player 'bg_p'" in w and "global 'ic_g'" in w for w in wz1), f"Z-order player-over-global not caught: {wz1}"

    # 2) opaque panel declared AFTER a button in the same scope (buries button)
    z_bury_sc = {
        "screen": "z_bury",
        "components": [
            {"use": "button", "id": "btn_a", "scope": "player", "x": 120, "y": 120, "w": 60, "h": 20, "label": "OK", "action": "ok"},
            {"use": "panel", "id": "bg_late", "scope": "player", "x": 100, "y": 100, "w": 120, "h": 80, "color": "#18181AFF"},
        ],
    }
    gz2, pz2, _, cwz2 = resolve_screen(z_bury_sc, tok_f, 1280, 720)
    _, wz2, _ = validate_primitives(gz2, pz2, [], cwz2, "sanltd", 1280, 720)
    assert any("z-order: 'bg_late'" in w and "btn_a" in w for w in wz2), f"Z-order buried button not caught: {wz2}"

    print(f"[PASS] DFF 3D + Sprites cache/sheet + SetModel/SetVisible/Hover checks ({len(spr_cat)} sprites)")


def test_object_choice_rules() -> None:
    """Verify object-choice guardrails: small model < 24u, primitive group > 12, mixed row/col, RU+EN models_index."""
    tok = load_tokens()

    # 1) Small Font 5 model (< 24u) triggers warning; normal 32u model does not
    sm_sc = {
        "screen": "t_small_mod",
        "components": [
            {"use": "model", "id": "tiny_m", "scope": "global", "x": 100, "y": 100, "w": 16, "model": 2880},
            {"use": "model", "id": "ok_m", "scope": "global", "x": 200, "y": 100, "w": 36, "model": 2880},
        ],
    }
    g, p, _, cw = resolve_screen(sm_sc, tok, 1280, 720)
    _, w_sm, _ = validate_primitives(g, p, [], cw, "sanltd", 1280, 720)
    assert any("tiny_m" in w and "слишком мелкая" in w for w in w_sm), f"Small model <24u not caught: {w_sm}"
    assert not any("ok_m" in w and "слишком мелкая" in w for w in w_sm), f"False positive on 36u model: {w_sm}"

    # 2) Primitive group > 12 triggers warning; <= 12 does not
    grp_sc = {
        "screen": "t_prim_budget",
        "components": [
            {"use": "group", "id": "emblem_big", "kind": "emblem", "x": 100, "y": 100, "children": [
                {"use": "divider", "id": f"d{i}", "x": (i % 4) * 10, "y": (i // 4) * 10, "w": 8, "h": 8, "color": "#FFFFFFFF"}
                for i in range(14)
            ]},
            {"use": "group", "id": "emblem_ok", "kind": "emblem", "x": 300, "y": 100, "children": [
                {"use": "divider", "id": f"k{i}", "x": i * 10, "y": 0, "w": 8, "h": 8, "color": "#FFFFFFFF"}
                for i in range(6)
            ]},
        ],
    }
    g, p, _, cw = resolve_screen(grp_sc, tok, 1280, 720)
    _, w_grp, _ = validate_primitives(g, p, [], cw, "sanltd", 1280, 720)
    assert any("emblem_big" in w and "> 12" in w for w in w_grp), f"Group >12 primitives not caught: {w_grp}"
    assert not any("emblem_ok" in w and "> 12" in w for w in w_grp), f"False positive on 6-primitive group: {w_grp}"

    # 3) Mixed row (model + flat sprite) triggers warning; uniform all-model row does not
    mix_sc = {
        "screen": "t_mix_row",
        "components": [
            {"use": "model", "id": "m1", "scope": "global", "x": 120, "y": 120, "w": 36, "model": 2880},
            {"use": "sprite", "id": "s2", "scope": "global", "x": 200, "y": 124, "w": 34, "h": 38, "sprite": "LD_BEAT:chit", "color": "#F59E0BFF"},
        ],
    }
    g, p, _, cw = resolve_screen(mix_sc, tok, 1280, 720)
    _, w_mix, _ = validate_primitives(g, p, [], cw, "sanltd", 1280, 720)
    assert any("mixed icons (row)" in w and "m1" in w and "s2" in w for w in w_mix), f"Mixed row not caught: {w_mix}"

    uni_sc = {
        "screen": "t_uni_row",
        "components": [
            {"use": "model", "id": "m1", "scope": "global", "x": 120, "y": 120, "w": 36, "model": 2880},
            {"use": "model", "id": "m2", "scope": "global", "x": 200, "y": 120, "w": 36, "model": 2769},
        ],
    }
    g, p, _, cw = resolve_screen(uni_sc, tok, 1280, 720)
    _, w_uni, _ = validate_primitives(g, p, [], cw, "sanltd", 1280, 720)
    assert not any("mixed icons" in w for w in w_uni), f"False positive on uniform model row: {w_uni}"

    # 4) Bilingual RU+EN models_index.json coverage & choice_tasks.json schema
    idx_items = json.loads((SKILL_ROOT / "data" / "models_index.json").read_text(encoding="utf-8"))
    assert len(idx_items) >= 50, f"Expected >= 50 models in models_index.json, got {len(idx_items)}"
    for query in ("бургер", "пицца", "аптечка", "пистолет", "машина", "скин", "burger", "pizza", "medkit", "pistol", "car", "skin"):
        hits = [it for it in idx_items if query in f"{it['name']} {it['tags']}".lower()]
        assert hits, f"models_index.json missing bilingual hit for '{query}'"

    tasks_data = json.loads((EVALS_DIR / "choice_tasks.json").read_text(encoding="utf-8"))
    assert len(tasks_data.get("tasks", [])) >= 3, "choice_tasks.json must contain >= 3 benchmark tasks"
    print(f"[PASS] Object-choice guardrails + bilingual models_index ({len(idx_items)} models) + choice_tasks")


def main() -> int:
    require_pawncc = "--require-pawncc" in sys.argv
    include_dir: Path | None = None
    if "--include" in sys.argv:
        idx = sys.argv.index("--include")
        if idx + 1 < len(sys.argv):
            include_dir = Path(sys.argv[idx + 1])
    test_geometry()
    test_dff_textures()
    pawncc_ran, inc_label = test_positive_screens(include_dir=include_dir)
    test_regressions()
    test_object_choice_rules()
    test_negative_traps()
    test_diversity()
    if pawncc_ran:
        print(f"\nALL TESTS PASSED (including pawncc; {inc_label}).")
        return 0
    print("\nPARTIAL PASS: Python/geometry/evals OK, PAWNCC SKIPPED (pawncc not found on PATH).")
    return 2 if require_pawncc else 0


if __name__ == "__main__":
    raise SystemExit(main())
