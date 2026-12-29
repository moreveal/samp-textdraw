"""Pure primitive + PawnMethodSpec compiler for SA:MP 0.3.7-R5 & open.mp.
Supports:
- Unique prefix resolution (prefix -> screen -> name -> UI)
- HUD layer isolation (HUDs never register in TDUI modal registry or close on ESC)
- Single 30 FPS animation timer when `animations[]` is present
"""

import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from .geometry import SKILL_ROOT, PawnMethodSpec, PrimitiveTD, format_pawn_hex, to_pawn_literal


def _clean_ident(name: str) -> str:
    out = "".join(c if c.isalnum() or c == "_" else "_" for c in name)
    return out if out and not out[0].isdigit() else f"ID_{out}"


def _emit_td_props(td: PrimitiveTD, var: str, is_player: bool, encoding: str) -> List[str]:
    p = "PlayerTextDraw" if is_player else "TextDraw"
    a = f"playerid, {var}" if is_player else var
    create_fn = "CreatePlayerTextDraw" if is_player else "TextDrawCreate"
    lines = [
        f"    {var} = {create_fn}({f'playerid, ' if is_player else ''}{td.x:.2f}, {td.y:.2f}, {to_pawn_literal(td.text, encoding)});",
        f"    {p}Font({a}, {td.font});",
        f"    {p}LetterSize({a}, {td.letter_x:.3f}, {td.letter_y:.3f});",
        f"    {p}TextSize({a}, {td.text_size_x:.2f}, {td.text_size_y:.2f});",
        f"    {p}Alignment({a}, {td.alignment});",
        f"    {p}Color({a}, {format_pawn_hex(td.color)});",
        f"    {p}SetOutline({a}, {td.outline});",
        f"    {p}SetShadow({a}, {td.shadow});",
        f"    {p}BackgroundColor({a}, {format_pawn_hex(td.bg_color)});",
        f"    {p}SetProportional({a}, _TD_BOOL({td.proportional}));",
    ]
    if td.use_box:
        lines.append(f"    {p}UseBox({a}, _TD_BOOL(1));")
        lines.append(f"    {p}BoxColor({a}, {format_pawn_hex(td.box_color)});")
    if td.selectable:
        lines.append(f"    {p}SetSelectable({a}, _TD_BOOL(1));")
    if td.font == 5:
        lines.append(f"    {p}SetPreviewModel({a}, {td.model});")
        rx, ry, rz = td.rot
        lines.append(f"    {p}SetPreviewRot({a}, {rx:.2f}, {ry:.2f}, {rz:.2f}, {td.zoom:.2f});")
        if td.veh_colors:
            lines.append(f"    {p}SetPreviewVehCol({a}, {td.veh_colors[0]}, {td.veh_colors[1]});")
    return lines


def compile_pawn(
    screen: Dict[str, Any],
    global_prims: List[PrimitiveTD],
    player_prims: List[PrimitiveTD],
    methods: List[PawnMethodSpec],
    use_runtime: bool = True,
) -> str:
    raw_prefix = screen.get("prefix") or screen.get("screen") or screen.get("name") or "UI"
    prefix = _clean_ident(raw_prefix)
    encoding = screen.get("encoding", "sanltd")
    hover_col = screen.get("hover_color", "0xF59E0BFF")
    if isinstance(hover_col, str) and hover_col.startswith("#"):
        h = hover_col[1:]
        hover_col = f"0x{h}{'FF' if len(h) == 6 else ''}"

    has_selectable = any(td.selectable for td in global_prims + player_prims)
    is_hud = (screen.get("layer") == "hud") or (screen.get("skeleton") == "islands") or (not has_selectable)
    use_modal_registry = use_runtime and (not is_hud)
    animations: List[Dict[str, Any]] = list(screen.get("animations", []))
    has_anims = len(animations) > 0 and len(player_prims) > 0

    lines: List[str] = [
        "// =============================================================================",
        f"// Auto-generated SA:MP 0.3.7-R5 / open.mp {'HUD' if is_hud else 'UI'}: {raw_prefix}",
        f"// Global TDs: {len(global_prims)} | Player TDs: {len(player_prims)} | Font4/5 Slots: {sum(1 for t in global_prims + player_prims if t.font in (4,5))}/200",
        "// DO NOT EDIT BY HAND — regenerate via `python scripts/td.py build`",
        "// =============================================================================",
        "",
        f"#if defined _INC_{prefix.upper()}_GEN",
        "    #endinput",
        "#endif",
        f"#define _INC_{prefix.upper()}_GEN",
        "",
    ]
    if use_runtime and (use_modal_registry or has_anims):
        lines.append('#include "td_ui.inc"')
    else:
        lines.append("#include <a_samp>")
    lines.append("")
    lines.append("#if !defined _TD_BOOL")
    lines.append("    #if defined _INC_open_mp")
    lines.append("        #define _TD_BOOL(%0) (bool:(%0))")
    lines.append("    #else")
    lines.append("        #define _TD_BOOL(%0) (%0)")
    lines.append("    #endif")
    lines.append("#endif")
    lines.append("")

    # Indices as `#define` compile-time constants (plain ints: 0 warning 213 & valid in static const arrays!)
    if global_prims:
        for i, td in enumerate(global_prims):
            lines.append(f"#define G_{prefix}_{td.id_name} ({i})")
        lines.append(f"#define E_{prefix}_GTD_COUNT ({len(global_prims)})")
        lines.append(f"static Text:g_{prefix}_TD[E_{prefix}_GTD_COUNT] = {{Text:INVALID_TEXT_DRAW, ...}};")
        lines.append("")

    if player_prims:
        for i, td in enumerate(player_prims):
            lines.append(f"#define P_{prefix}_{td.id_name} ({i})")
        lines.append(f"#define E_{prefix}_PTD_COUNT ({len(player_prims)})")
        lines.append(f"static PlayerText:g_{prefix}_PTD[MAX_PLAYERS][E_{prefix}_PTD_COUNT];")
        lines.append("")

    lines.append(f"static bool:g_{prefix}_Open[MAX_PLAYERS];")
    if use_modal_registry:
        lines.append(f"static g_{prefix}_ScreenId = TDUI_INVALID_SCREEN;")
    if has_anims:
        lines.append(f"static g_{prefix}_AnimTimer[MAX_PLAYERS] = {{-1, ...}};")
        lines.append(f"static g_{prefix}_AnimStep[MAX_PLAYERS];")
    lines.append("")

    # InitGlobal / ExitGlobal
    lines.append(f"stock {prefix}_InitGlobal()")
    lines.append("{")
    if use_modal_registry:
        lines.append(f'    g_{prefix}_ScreenId = TDUI_RegisterScreen("{prefix}_Hide");')
    for td in global_prims:
        lines.extend(_emit_td_props(td, f"g_{prefix}_TD[G_{prefix}_{td.id_name}]", False, encoding))
    lines.append("    return 1;")
    lines.append("}")
    lines.append("")

    lines.append(f"stock {prefix}_ExitGlobal()")
    lines.append("{")
    if global_prims:
        lines.append(f"    for (new i = 0; i < E_{prefix}_GTD_COUNT; i++) {{")
        lines.append(f"        if (g_{prefix}_TD[i] != Text:INVALID_TEXT_DRAW) {{")
        lines.append(f"            TextDrawDestroy(g_{prefix}_TD[i]);")
        lines.append(f"            g_{prefix}_TD[i] = Text:INVALID_TEXT_DRAW;")
        lines.append("        }")
        lines.append("    }")
    lines.append("    return 1;")
    lines.append("}")
    lines.append("")

    # Show / Hide
    lines.append(f"stock {prefix}_Show(playerid)")
    lines.append("{")
    lines.append(f"    if (g_{prefix}_Open[playerid]) return 0;")
    if use_modal_registry:
        lines.append(f"    TDUI_SetActive(playerid, g_{prefix}_ScreenId);")
    lines.append(f"    g_{prefix}_Open[playerid] = true;")
    if global_prims:
        lines.append(f"    for (new i = 0; i < E_{prefix}_GTD_COUNT; i++) TextDrawShowForPlayer(playerid, g_{prefix}_TD[i]);")
    for td in player_prims:
        lines.extend(_emit_td_props(td, f"g_{prefix}_PTD[playerid][P_{prefix}_{td.id_name}]", True, encoding))
        lines.append(f"    PlayerTextDrawShow(playerid, g_{prefix}_PTD[playerid][P_{prefix}_{td.id_name}]);")
    if has_selectable:
        lines.append(f"    SelectTextDraw(playerid, {hover_col});")
    if has_anims:
        lines.append(f"    g_{prefix}_AnimStep[playerid] = 0;")
        lines.append(f"    if (g_{prefix}_AnimTimer[playerid] != -1) KillTimer(g_{prefix}_AnimTimer[playerid]);")
        lines.append(f'    g_{prefix}_AnimTimer[playerid] = SetTimerEx("{prefix}_AnimTick", 33, true, "i", playerid);')
    lines.append("    return 1;")
    lines.append("}")
    lines.append("")

    lines.append(f"forward {prefix}_Hide(playerid);")
    lines.append(f"public {prefix}_Hide(playerid)")
    lines.append("{")
    lines.append(f"    if (!g_{prefix}_Open[playerid]) return 0;")
    lines.append(f"    g_{prefix}_Open[playerid] = false;")
    if has_anims:
        lines.append(f"    if (g_{prefix}_AnimTimer[playerid] != -1) {{ KillTimer(g_{prefix}_AnimTimer[playerid]); g_{prefix}_AnimTimer[playerid] = -1; }}")
    if global_prims:
        lines.append(f"    for (new i = 0; i < E_{prefix}_GTD_COUNT; i++) TextDrawHideForPlayer(playerid, g_{prefix}_TD[i]);")
    if player_prims:
        lines.append(f"    for (new i = 0; i < E_{prefix}_PTD_COUNT; i++) {{")
        lines.append(f"        if (g_{prefix}_PTD[playerid][i] != PlayerText:INVALID_TEXT_DRAW) {{")
        lines.append(f"            PlayerTextDrawDestroy(playerid, g_{prefix}_PTD[playerid][i]);")
        lines.append(f"            g_{prefix}_PTD[playerid][i] = PlayerText:INVALID_TEXT_DRAW;")
        lines.append("        }")
        lines.append("    }")
    if has_selectable:
        lines.append("    CancelSelectTextDraw(playerid);")
    if use_modal_registry:
        lines.append(f"    TDUI_ClearActive(playerid, g_{prefix}_ScreenId);")
    lines.append("    return 1;")
    lines.append("}")
    lines.append("")

    # Single 30 FPS Animation Timer
    if has_anims:
        lines.append(f"forward {prefix}_AnimTick(playerid);")
        lines.append(f"public {prefix}_AnimTick(playerid)")
        lines.append("{")
        lines.append(f"    if (!g_{prefix}_Open[playerid] || !IsPlayerConnected(playerid)) {{ {prefix}_Hide(playerid); return 0; }}")
        lines.append(f"    new step = ++g_{prefix}_AnimStep[playerid];")
        for anim in animations:
            atype = str(anim.get("type", "pulse")).lower()
            target = str(anim.get("target", ""))
            matched = [td for td in player_prims if target and (td.source_id == target or target.lower() in td.id_name.lower())]
            td_ref = matched[0] if matched else player_prims[0]
            base_rgb = td_ref.color & 0xFFFFFF00
            if atype == "spin" and td_ref.font == 5:
                speed = float(anim.get("speed_deg", 3.0))
                rx, ry, rz = td_ref.rot
                lines.append("    {")
                lines.append(f"        new Float:angle = {rz:.2f} + float(step) * {speed:.2f};")
                lines.append("        while (angle >= 360.0) angle -= 360.0;")
                lines.append("        while (angle < 0.0) angle += 360.0;")
                lines.append(f"        PlayerTextDrawSetPreviewRot(playerid, g_{prefix}_PTD[playerid][P_{prefix}_{td_ref.id_name}], {rx:.2f}, {ry:.2f}, angle, {td_ref.zoom:.2f});")
                lines.append(f"        PlayerTextDrawShow(playerid, g_{prefix}_PTD[playerid][P_{prefix}_{td_ref.id_name}]);")
                lines.append("    }")
            elif atype == "fade_in":
                frames = max(1, int(anim.get("duration_ms", 300)) // 33)
                lines.append(f"    if (step <= {frames}) {{")
                lines.append(f"        new Float:t = TDUI_EaseOutCubic(float(step) / {frames}.0);")
                lines.append(f"        new alpha = floatround(t * 255.0) & 0xFF;")
                lines.append(f"        PlayerTextDrawColor(playerid, g_{prefix}_PTD[playerid][P_{prefix}_{td_ref.id_name}], {format_pawn_hex(base_rgb)} | alpha);")
                lines.append(f"        PlayerTextDrawShow(playerid, g_{prefix}_PTD[playerid][P_{prefix}_{td_ref.id_name}]);")
                lines.append("    }")
            else:  # pulse / generic loop
                period = max(6, int(anim.get("period_ms", 1000)) // 33)
                lines.append(f"    {{")
                lines.append(f"        new Float:phase = float(step % {period}) / {period}.0;")
                lines.append(f"        new Float:wave = (phase < 0.5) ? (phase * 2.0) : ((1.0 - phase) * 2.0);")
                lines.append(f"        new alpha = (155 + floatround(TDUI_EaseOutCubic(wave) * 100.0)) & 0xFF;")
                lines.append(f"        PlayerTextDrawColor(playerid, g_{prefix}_PTD[playerid][P_{prefix}_{td_ref.id_name}], {format_pawn_hex(base_rgb)} | alpha);")
                lines.append(f"        PlayerTextDrawShow(playerid, g_{prefix}_PTD[playerid][P_{prefix}_{td_ref.id_name}]);")
                lines.append(f"    }}")
        lines.append("    return 1;")
        lines.append("}")
        lines.append("")

    # Component Pawn API methods (SetText / SetBar / SetArc)
    p_set = {td.id_name for td in player_prims}
    for m in methods:
        mname = _clean_ident(m.name)
        if m.kind == "set_text" and m.td_ids:
            tid = m.td_ids[0]
            if tid in p_set:
                lines.append(f"stock {prefix}_SetText_{mname}(playerid, const text[])")
                lines.append("{")
                lines.append(f"    if (!g_{prefix}_Open[playerid]) return 0;")
                lines.append(f"    PlayerTextDrawSetString(playerid, g_{prefix}_PTD[playerid][P_{prefix}_{tid}], text);")
                lines.append("    return 1;")
                lines.append("}")
                lines.append("")
        elif m.kind == "set_bar" and m.td_ids:
            tid = m.td_ids[0]
            if tid in p_set:
                bx = float(m.params.get("x", 0.0))
                bw = float(m.params.get("w", 100.0))
                use_sprite = bool(m.params.get("use_sprite", False))
                bh = float(m.params.get("h", 8.0))
                lines.append(f"stock {prefix}_SetBar_{mname}(playerid, Float:ratio)")
                lines.append("{")
                lines.append(f"    if (!g_{prefix}_Open[playerid]) return 0;")
                lines.append("    if (ratio < 0.0) ratio = 0.0; else if (ratio > 1.0) ratio = 1.0;")
                if use_sprite:
                    lines.append(f"    PlayerTextDrawTextSize(playerid, g_{prefix}_PTD[playerid][P_{prefix}_{tid}], {bw:.2f} * ratio, {bh:.2f});")
                else:
                    lines.append(f"    PlayerTextDrawTextSize(playerid, g_{prefix}_PTD[playerid][P_{prefix}_{tid}], {bx:.2f} + {bw:.2f} * ratio, 0.0);")
                lines.append(f"    PlayerTextDrawShow(playerid, g_{prefix}_PTD[playerid][P_{prefix}_{tid}]);")
                lines.append("    return 1;")
                lines.append("}")
                lines.append("")
        elif m.kind == "set_model" and m.td_ids:
            tid = m.td_ids[0]
            if tid in p_set:
                rx, ry, rz = m.params.get("rot", (0.0, 0.0, 0.0))
                def_z = float(m.params.get("zoom", 1.0))
                lines.append(f"stock {prefix}_SetModel_{mname}(playerid, modelid, Float:rx = {rx:.2f}, Float:ry = {ry:.2f}, Float:rz = {rz:.2f}, Float:zoom = {def_z:.2f})")
                lines.append("{")
                lines.append(f"    if (!g_{prefix}_Open[playerid]) return 0;")
                lines.append(f"    PlayerTextDrawSetPreviewModel(playerid, g_{prefix}_PTD[playerid][P_{prefix}_{tid}], modelid);")
                lines.append(f"    PlayerTextDrawSetPreviewRot(playerid, g_{prefix}_PTD[playerid][P_{prefix}_{tid}], rx, ry, rz, zoom);")
                lines.append(f"    PlayerTextDrawShow(playerid, g_{prefix}_PTD[playerid][P_{prefix}_{tid}]);")
                lines.append("    return 1;")
                lines.append("}")
                lines.append("")
        elif m.kind == "set_model_rot" and m.td_ids:
            tid = m.td_ids[0]
            if tid in p_set:
                def_z = float(m.params.get("zoom", 1.0))
                lines.append(f"stock {prefix}_SetModelRot_{mname}(playerid, Float:rx, Float:ry, Float:rz, Float:zoom = {def_z:.2f})")
                lines.append("{")
                lines.append(f"    if (!g_{prefix}_Open[playerid]) return 0;")
                lines.append(f"    PlayerTextDrawSetPreviewRot(playerid, g_{prefix}_PTD[playerid][P_{prefix}_{tid}], rx, ry, rz, zoom);")
                lines.append(f"    PlayerTextDrawShow(playerid, g_{prefix}_PTD[playerid][P_{prefix}_{tid}]);")
                lines.append("    return 1;")
                lines.append("}")
                lines.append("")
        elif m.kind == "set_color" and m.td_ids:
            tid = m.td_ids[0]
            if tid in p_set:
                fn_prefix = "SetBgColor" if m.params.get("bg") else "SetColor"
                lines.append(f"stock {prefix}_{fn_prefix}_{mname}(playerid, color)")
                lines.append("{")
                lines.append(f"    if (!g_{prefix}_Open[playerid]) return 0;")
                lines.append(f"    PlayerTextDrawColor(playerid, g_{prefix}_PTD[playerid][P_{prefix}_{tid}], color);")
                lines.append(f"    PlayerTextDrawShow(playerid, g_{prefix}_PTD[playerid][P_{prefix}_{tid}]);")
                lines.append("    return 1;")
                lines.append("}")
                lines.append("")
        elif m.kind == "set_arc" and m.td_ids:
            valid_ids = [t for t in m.td_ids if t in p_set]
            if valid_ids:
                inactive = format_pawn_hex(int(m.params.get("inactive_color", 0x2A3244FF)))
                active = format_pawn_hex(int(m.params.get("active_color", 0x14B8A6FF)))
                lines.append(f"stock {prefix}_SetArc_{mname}(playerid, Float:ratio)")
                lines.append("{")
                lines.append(f"    if (!g_{prefix}_Open[playerid]) return 0;")
                lines.append("    if (ratio < 0.0) ratio = 0.0; else if (ratio > 1.0) ratio = 1.0;")
                lines.append(f"    new lit = floatround(ratio * {len(valid_ids)}.0);")
                lines.append(f"    static const segs[{len(valid_ids)}] = {{ " + ", ".join(f"P_{prefix}_{t}" for t in valid_ids) + " };")
                lines.append(f"    for (new i = 0; i < {len(valid_ids)}; i++) {{")
                lines.append(f"        PlayerTextDrawColor(playerid, g_{prefix}_PTD[playerid][segs[i]], (i < lit) ? {active} : {inactive});")
                lines.append(f"        PlayerTextDrawShow(playerid, g_{prefix}_PTD[playerid][segs[i]]);")
                lines.append("    }")
                lines.append("    return 1;")
                lines.append("}")
                lines.append("")

    # Per-component SetVisible_<id>(playerid, bool:visible) for all player components
    p_by_source: Dict[str, List[str]] = {}
    for td in player_prims:
        if td.source_id:
            p_by_source.setdefault(td.source_id, []).append(td.id_name)
    for src_id, tids in p_by_source.items():
        sname = _clean_ident(src_id)
        lines.append(f"stock {prefix}_SetVisible_{sname}(playerid, bool:visible)")
        lines.append("{")
        lines.append(f"    if (!g_{prefix}_Open[playerid]) return 0;")
        lines.append("    if (visible) {")
        for tid in tids:
            lines.append(f"        PlayerTextDrawShow(playerid, g_{prefix}_PTD[playerid][P_{prefix}_{tid}]);")
        lines.append("    } else {")
        for tid in tids:
            lines.append(f"        PlayerTextDrawHide(playerid, g_{prefix}_PTD[playerid][P_{prefix}_{tid}]);")
        lines.append("    }")
        lines.append("    return 1;")
        lines.append("}")
        lines.append("")

    # Click handlers (only emit for interactive screens, never close HUD on ESC)
    if not is_hud:
        g_clicks = [td for td in global_prims if td.selectable and td.action]
        p_clicks = [td for td in player_prims if td.selectable and td.action]

        lines.append(f"stock {prefix}_OnClickTD(playerid, Text:clickedid)")
        lines.append("{")
        if not g_clicks and use_modal_registry:
            lines.append("    #pragma unused clickedid")
        lines.append(f"    if (!g_{prefix}_Open[playerid]) return 0;")
        if not use_modal_registry:
            lines.append(f"    if (clickedid == Text:INVALID_TEXT_DRAW) {{ {prefix}_Hide(playerid); return 1; }}")
        for td in g_clicks:
            act = _clean_ident(td.action or td.id_name)
            lines.append(f"    if (clickedid == g_{prefix}_TD[G_{prefix}_{td.id_name}]) {{ CallLocalFunction(\"{prefix}_On_{act}\", \"i\", playerid); return 1; }}")
        lines.append("    return 0;")
        lines.append("}")
        lines.append("")

        lines.append(f"stock {prefix}_OnClickPlayerTD(playerid, PlayerText:playertextid)")
        lines.append("{")
        if not p_clicks:
            lines.append("    #pragma unused playertextid")
        lines.append(f"    if (!g_{prefix}_Open[playerid]) return 0;")
        for td in p_clicks:
            act = _clean_ident(td.action or td.id_name)
            lines.append(f"    if (playertextid == g_{prefix}_PTD[playerid][P_{prefix}_{td.id_name}]) {{ CallLocalFunction(\"{prefix}_On_{act}\", \"i\", playerid); return 1; }}")
        lines.append("    return 0;")
        lines.append("}")
        lines.append("")
    return "\n".join(lines)


def build_pawncc_driver(inc_path: str, inc_code: str) -> str:
    """Build a test .pwn driver that ACTUALLY calls every generated `stock` & `public` function so pawncc compiles & type-checks all of them."""
    calls: List[str] = []
    for m in re.finditer(r"^\s*(?:stock|public)\s+([A-Za-z_][A-Za-z0-9_]*)\s*\(([^)]*)\)", inc_code, re.MULTILINE):
        fname = m.group(1)
        params_raw = m.group(2).strip()
        if not params_raw:
            calls.append(f"    {fname}();")
            continue
        args: List[str] = []
        for p in params_raw.split(","):
            ps = p.strip()
            if "[]" in ps:
                args.append('""')
            elif "Float:" in ps:
                args.append("0.5")
            elif "bool:" in ps:
                args.append("true")
            elif "PlayerText:" in ps:
                args.append("PlayerText:0")
            elif "Text:" in ps:
                args.append("Text:0")
            else:
                args.append("0")
        calls.append(f"    {fname}({', '.join(args)});")
    body = "\n".join(calls)
    return f'#include "{inc_path}"\nmain()\n{{\n{body}\n}}\n'


def resolve_pawn_include(include_arg: Optional[Path] = None) -> Tuple[Path, bool]:
    """Return (include_dir, is_stub). Prefers user-supplied --include / SAMP_INCLUDE_DIR with real a_samp.inc; falls back to runtime/stubs."""
    cand = include_arg
    if cand is None:
        env_inc = os.environ.get("SAMP_INCLUDE_DIR")
        if env_inc:
            cand = Path(env_inc)
    if cand is not None:
        cand = Path(cand)
        if cand.is_file():
            cand = cand.parent
        if (cand / "a_samp.inc").exists() or (cand / "open.mp.inc").exists():
            return cand.resolve(), False
    return (SKILL_ROOT / "runtime" / "stubs").resolve(), True


def run_pawncc_check(
    inc_path: Path,
    inc_code: str,
    include_dir: Optional[Path] = None,
) -> Tuple[Optional[int], str, str]:
    """Compile generated .gen.inc with a driver calling all public/stock functions.
    Returns (returncode_or_None_if_missing, output_text, include_source_label).
    Any warning is treated as a failure (returncode = 1).
    """
    pawncc = shutil.which("pawncc") or shutil.which("pawncc.exe") or os.environ.get("PAWNCC")
    if not pawncc or not Path(pawncc).exists():
        return None, "pawncc not found on PATH", ""
    inc_dir, is_stub = resolve_pawn_include(include_dir)
    inc_label = f"stubs ({inc_dir / 'a_samp.inc'})" if is_stub else f"real include ({inc_dir})"
    with tempfile.TemporaryDirectory() as tmp:
        drv = Path(tmp) / "check.pwn"
        drv.write_text(build_pawncc_driver(str(inc_path.resolve()), inc_code), encoding="utf-8")
        amx = Path(tmp) / "check.amx"
        cmd = [
            str(pawncc),
            str(drv),
            f"-o{amx}",
            f"-i{SKILL_ROOT / 'runtime'}",
            f"-i{inc_dir}",
            "-;+",
            "-(+",
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        out_txt = ((res.stdout or "") + "\n" + (res.stderr or "")).strip()
        has_warn = bool(re.search(r"\bwarning\s+\d+:", out_txt, re.IGNORECASE))
        rc = res.returncode if res.returncode != 0 else (1 if has_warn else 0)
        return rc, out_txt, inc_label
