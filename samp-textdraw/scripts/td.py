#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "Pillow>=10.0.0",
#     "numpy>=1.24.0",
# ]
# ///
"""Unified CLI for the SA:MP 0.3.7-R5 / open.mp TextDraw skill: new | plan | build | inspect | models | sprites | test."""

import argparse
import html
import json
import re
import subprocess
import sys
import urllib.parse
from pathlib import Path
from typing import Any, Dict, List, Optional

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from tdlib.director import DEFAULT_HISTORY, generate_plan, list_skeletons
from tdlib.geometry import RES_TABLE, SKILL_ROOT, parse_color
from tdlib.layout import resolve_screen
from tdlib.net import http_get
from tdlib.pawn import compile_pawn, run_pawncc_check
from tdlib.templates import make_starter_screen
from tdlib.tokens import load_tokens
from tdlib.validate import validate_primitives

MODELS_INDEX_PATH = SKILL_ROOT / "data" / "models_index.json"
SPRITES_CATALOG_PATH = SKILL_ROOT / "data" / "sprites_catalog.json"


def _fail(msg: str, as_json: bool = False) -> None:
    if as_json:
        print(json.dumps({"status": "error", "errors": [msg], "next_action": "Fix the error and retry."}, indent=2, ensure_ascii=False))
    else:
        print(f"ERR: {msg}", file=sys.stderr)
    raise SystemExit(1)


def _require_imaging(as_json: bool = False) -> None:
    try:
        import numpy  # noqa: F401
        import PIL  # noqa: F401
    except ImportError as e:
        _fail(f"missing {e.name}; run: pip install -r {SKILL_ROOT / 'requirements.txt'} (or pass --no-render)", as_json=as_json)


def _load_screen(path: Path, as_json: bool = False) -> Dict[str, Any]:
    if not path.exists():
        _fail(f"file not found: {path}", as_json=as_json)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        _fail(f"invalid JSON in {path}: line {e.lineno}, col {e.colno}: {e.msg}", as_json=as_json)
    except OSError as e:
        _fail(f"cannot read {path}: {e}", as_json=as_json)
    if not isinstance(data, dict):
        _fail(f"{path}: root JSON must be an object, got {type(data).__name__}", as_json=as_json)
    return data


def _resolve_theme_tokens(screen: Dict[str, Any], theme_arg: Optional[str], theme_file: Optional[str]) -> Dict[str, Any]:
    tname = theme_arg or screen.get("theme")
    tfile = Path(theme_file) if theme_file else None
    return load_tokens(theme=tname, theme_file=tfile)


# ---------------------------------------------------------------------------
# Subcommand: new  (instant valid starter JSON from skeleton + seed)
# ---------------------------------------------------------------------------
def cmd_new(args: argparse.Namespace) -> int:
    plan = generate_plan(
        seed=args.seed,
        theme=args.theme,
        skeleton=args.skeleton,
        history_path=Path(args.history) if args.history else DEFAULT_HISTORY,
        record=args.record,
    )
    name = args.name or f"{plan['skeleton']}_{plan['seed']}"
    screen = make_starter_screen(
        name,
        plan["skeleton"],
        plan["theme"],
        plan["silhouette"],
        plan["seed"],
        indicator=plan["indicator"],
        accent_position=plan["accent_position"],
        density=plan["density"],
    )
    out_path = Path(args.out) if args.out else Path(f"{name}.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(screen, indent=2, ensure_ascii=False), encoding="utf-8")
    print(
        f"NEW {out_path}  skeleton={plan['skeleton']}  silhouette={plan['silhouette']}  "
        f"indicator={plan['indicator']}  accent={plan['accent_position']}  density={plan['density']}  theme={plan['theme']}"
    )
    return 0


# ---------------------------------------------------------------------------
# Subcommand: plan
# ---------------------------------------------------------------------------
def cmd_plan(args: argparse.Namespace) -> int:
    plan = generate_plan(
        seed=args.seed,
        theme=args.theme,
        skeleton=args.skeleton,
        history_path=Path(args.history) if args.history else DEFAULT_HISTORY,
        record=args.record,
    )
    print(json.dumps(plan, indent=2, ensure_ascii=False))
    return 0


# ---------------------------------------------------------------------------
# Subcommand: build  (ONE command: layout + validate + single sheet + Pawn + pawncc)
# ---------------------------------------------------------------------------
def cmd_build(args: argparse.Namespace) -> int:
    screen_path = Path(args.screen)
    screen = _load_screen(screen_path, as_json=args.json)
    tokens = _resolve_theme_tokens(screen, args.theme, args.theme_file)
    aspect = screen.get("aspect", "16:9")
    encoding = screen.get("encoding", "sanltd")
    prefix = screen.get("prefix") or screen.get("screen") or screen.get("name") or "UI"
    # Auto-route outputs into ui/gen & ui/preview when building from ui/screens/
    if args.out_dir:
        out_dir = Path(args.out_dir)
    elif screen_path.parent.name == "screens" and screen_path.parent.parent.name == "ui":
        out_dir = screen_path.parent.parent / "preview"
    else:
        out_dir = screen_path.parent
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = screen_path.stem

    if args.out:
        default_inc_path = Path(args.out)
    elif screen_path.parent.name == "screens" and screen_path.parent.parent.name == "ui":
        default_inc_path = screen_path.parent.parent / "gen" / f"{stem}.gen.inc"
    else:
        default_inc_path = out_dir / f"{stem}.gen.inc"

    w720, h720 = RES_TABLE["720p"].get(aspect, (1280, 720))
    w1080, h1080 = RES_TABLE["1080p"].get(aspect, (1920, 1080))

    # Honest resolutions: resolve ONCE so 720p, 1080p, and .inc all use the EXACT same coordinates!
    hover_int = parse_color(screen.get("hover_color", "#F59E0BFF")) if screen.get("hover_color") else None
    g_prims, p_prims, methods, cw = resolve_screen(screen, tokens, screen_w=w720, screen_h=h720)
    errors, warnings, stats = validate_primitives(
        g_prims, p_prims, screen.get("animations", []), cw, encoding=encoding, screen_w=w720, screen_h=h720, prefix=prefix, hover_color=hover_int
    )
    e1080, w1080_list, _ = validate_primitives(
        g_prims, p_prims, screen.get("animations", []), [], encoding=encoding, screen_w=w1080, screen_h=h1080, prefix=prefix, hover_color=hover_int
    )
    for msg in e1080:
        if msg not in errors:
            errors.append(msg)
    for msg in w1080_list:
        if msg not in warnings:
            warnings.append(msg)
    stats["errors"] = len(errors)
    stats["warnings"] = len(warnings)

    max_w = len(warnings) if args.verbose else 8
    report: Dict[str, Any] = {
        "status": "error" if (errors and not args.force) else "ok",
        "screen": str(screen_path),
        "slots": {"font45": stats["font45_slots"], "global": stats["global_count"], "player": stats["player_count"]},
        "errors": list(errors),
        "warnings": list(warnings),
        "warnings_total": len(warnings),
        "files": {},
        "pawncc": None,
        "next_action": "",
    }

    if errors and not args.force:
        report["next_action"] = f"Fix E1..E{len(errors)} in {screen_path} via edit_file, then re-run td.py build."
        if args.json:
            print(json.dumps(report, indent=2, ensure_ascii=False))
        else:
            print(f"STATUS: FAIL  slots={stats['font45_slots']}/200  gtd={stats['global_count']}/2048  ptd={stats['player_count']}/256  err={len(errors)}  warn={len(warnings)}")
            print(f"ERRORS [{len(errors)}]:")
            for idx, e in enumerate(errors, 1):
                print(f"  E{idx}  {e}")
            if warnings:
                shown = warnings[: min(5, max_w)]
                print(f"WARN [{len(shown)}/{len(warnings)}]:")
                for idx, wr in enumerate(shown, 1):
                    print(f"  W{idx}  {wr}")
            print(f"NEXT: {report['next_action']}")
        return 1

    inc_path = default_inc_path
    inc_path.parent.mkdir(parents=True, exist_ok=True)
    code = ""
    if not args.no_pawn:
        code = compile_pawn(screen, g_prims, p_prims, methods, use_runtime=not args.standalone)
        inc_path.write_text(code, encoding="utf-8")
        report["files"]["inc"] = str(inc_path)

    sheet_path: Optional[Path] = None
    diff_path: Optional[Path] = None
    ann_path: Optional[Path] = None
    if not args.no_render:
        _require_imaging(as_json=args.json)
        from tdlib.render import render_annotated_preview, render_contact_sheet, render_primitives
        sheet_target = out_dir / f"{stem}_sheet.png"
        diff_target = out_dir / f"{stem}_diff.png"
        ref_p = Path(args.ref) if args.ref else None
        sheet_path, diff_path = render_contact_sheet(
            (g_prims, p_prims),
            (g_prims, p_prims),
            sheet_target,
            stats,
            aspect=aspect,
            encoding=encoding,
            out_diff=diff_target,
            ref_image=ref_p,
            allow_network=not args.offline,
        )
        for mid, m_txd, m_tex in stats.get("missing_textures", []):
            wmsg = f"model #{mid}: нет текстуры '{m_tex}' (txd '{m_txd}') -> отрисовано цветом материала"
            if wmsg not in warnings:
                warnings.append(wmsg)
        stats["warnings"] = len(warnings)
        report["warnings"] = list(warnings)
        report["warnings_total"] = len(warnings)
        if sheet_path:
            report["files"]["sheet"] = str(sheet_path)
        if diff_path:
            report["files"]["diff"] = str(diff_path)
        if args.annotate:
            ann_path = render_annotated_preview(
                g_prims, p_prims, out_dir / f"{stem}_annotated.png", stats, aspect=aspect, encoding=encoding
            )
            report["files"]["annotated"] = str(ann_path)
        if args.debug or args.crop:
            render_primitives(
                g_prims,
                p_prims,
                out_dir / f"{stem}_720p_preview.png",
                (out_dir / f"{stem}_720p_debug.png") if args.debug else None,
                stats,
                aspect=aspect,
                res="720p",
                bg_mode="night",
                encoding=encoding,
            )

    exit_code = 0
    if args.pawncc and not args.no_pawn:
        inc_dir = Path(args.include) if args.include else None
        rc, out_txt, inc_label = run_pawncc_check(inc_path, code, include_dir=inc_dir)
        if rc is None:
            report["pawncc"] = {"status": "skipped", "include": inc_label, "output": "pawncc not on PATH"}
        elif rc != 0:
            report["status"] = "error"
            report["pawncc"] = {"status": "failed", "include": inc_label, "output": out_txt.strip()}
            exit_code = rc
        else:
            report["pawncc"] = {"status": "ok", "include": inc_label, "output": "0 errors, 0 warnings"}

    if exit_code != 0:
        report["next_action"] = "Fix Pawn compilation error/warning above and re-run td.py build --pawncc."
    elif diff_path:
        report["next_action"] = f"Open {diff_path} to verify the changed region."
    elif sheet_path:
        report["next_action"] = f"Open {sheet_path} and run the 5-point Visual Critic Checklist."
    else:
        report["next_action"] = "Done (rendered skipped via --no-render)."

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return exit_code

    st_lbl = "OK" if exit_code == 0 else "FAIL"
    print(f"STATUS: {st_lbl}  slots={stats['font45_slots']}/200  gtd={stats['global_count']}/2048  ptd={stats['player_count']}/256  err={len(errors)}  warn={len(warnings)}")
    if warnings:
        shown_w = warnings if args.verbose else warnings[:max_w]
        print(f"WARN [{len(shown_w)}/{len(warnings)}]:")
        for idx, wr in enumerate(shown_w, 1):
            print(f"  W{idx}  {wr}")
        if len(warnings) > len(shown_w):
            print(f"  ... (+{len(warnings) - len(shown_w)} more; pass --verbose to list all)")
    print("OUT:")
    if not args.no_pawn:
        print(f"  inc:       {inc_path}")
    if sheet_path:
        print(f"  sheet:     {sheet_path}")
    if diff_path:
        print(f"  diff:      {diff_path}")
    if ann_path:
        print(f"  annotated: {ann_path}")
    if report["pawncc"]:
        pc = report["pawncc"]
        if pc["status"] == "ok":
            print(f"  pawncc:    OK (0 errors, 0 warnings; {pc['include']})")
        elif pc["status"] == "skipped":
            print("  pawncc:    skipped (not on PATH)")
        else:
            print(f"  pawncc:    FAILED [{pc['include']}]")
            print(pc["output"])
    print(f"NEXT: {report['next_action']}")
    return exit_code


def _save_model_index_entry(
    model_id: int,
    rot: List[float],
    zoom: float,
    verified: str,
    name: Optional[str] = None,
    tags: Optional[str] = None,
) -> None:
    from tdlib.dff3d import load_catalog
    items = json.loads(MODELS_INDEX_PATH.read_text(encoding="utf-8")) if MODELS_INDEX_PATH.exists() else []
    cat_entry = load_catalog().get(model_id, (f"model_{model_id}", "", "o"))
    found = False
    for it in items:
        if int(it["id"]) == model_id:
            it["rot"] = rot
            it["zoom"] = zoom
            it["verified"] = verified
            if name:
                it["name"] = name
            if tags:
                it["tags"] = tags
            found = True
            break
    if not found:
        items.append({
            "id": model_id,
            "name": name or (cat_entry[1] or cat_entry[0]),
            "tags": tags or f"{cat_entry[0]} {cat_entry[1]}".strip(),
            "rot": rot,
            "zoom": zoom,
            "verified": verified,
        })
    MODELS_INDEX_PATH.write_text(json.dumps(items, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def cmd_models(args: argparse.Namespace) -> int:
    _require_imaging()
    from tdlib.dff3d import clear_failed_cache, get_model_bounds, prefetch_model_assets, search_catalog
    from tdlib.render import render_model_angles_sheet
    if args.clear_failed:
        clear_failed_cache()
        print("OK cleared cache/textures/failed.json")
        if not args.ids and not args.search and args.angles is None:
            return 0

    ids: List[int] = [int(x) for x in args.ids]
    gpath = Path(args.gta_path) if args.gta_path else None

    if args.angles is not None:
        mid = int(args.angles)
        out_p = Path(args.out) if args.out else (SKILL_ROOT / "cache" / f"angles_{mid}.png")
        written = render_model_angles_sheet(mid, out_p, zoom=args.zoom, allow_network=not args.offline, gta_path=gpath)
        if not written:
            print(f"ERR: cannot render angles sheet for model #{mid} (DFF unavailable)")
            return 1
        b = get_model_bounds(mid, allow_network=False, gta_path=gpath)
        if b:
            sx, sy, sz = b["size"]
            print(f"model #{mid}  size=({sx:.2f}, {sy:.2f}, {sz:.2f})  tris={b['tris']}  thinnest={b['thinnest_axis']} -> rot={list(b['recommended_rot'])}")
        print(f"angles: {written}")
        return 0

    if args.save_rot and ids:
        parts = [float(x.strip()) for x in args.save_rot.split(",")]
        if len(parts) != 3:
            print("ERR: --save-rot expects 3 numbers: rx,ry,rz")
            return 1
        _save_model_index_entry(ids[0], parts, args.zoom, args.verified, name=args.name, tags=args.tags)
        print(f"SAVED #{ids[0]} rot={parts} zoom={args.zoom} verified={args.verified} -> {MODELS_INDEX_PATH}")
        return 0

    local_hits = 0
    if args.search:
        q_tokens = [tok for tok in args.search.lower().split() if tok]
        if MODELS_INDEX_PATH.exists():
            for it in json.loads(MODELS_INDEX_PATH.read_text(encoding="utf-8")):
                hay = f"{it['id']} {it['name']} {it['tags']}".lower()
                if q_tokens and all(tok in hay for tok in q_tokens):
                    ver = it.get("verified", "preview_only")
                    print(f"[index:{ver}] #{it['id']} {it['name']}  rot={it['rot']} zoom={it['zoom']}")
                    ids.append(int(it["id"]))
                    local_hits += 1
                    if local_hits >= args.limit:
                        break
        if local_hits < args.limit:
            seen_ids = set(ids)
            for mid, dff_name, hname, kind in search_catalog(args.search, limit=args.limit, kind=args.kind):
                if mid not in seen_ids:
                    seen_ids.add(mid)
                    print(f"[catalog:{kind}] #{mid} {hname} ({dff_name}.dff)")
                    ids.append(mid)
                    local_hits += 1
                    if local_hits >= args.limit:
                        break

        if args.online:
            lang = "ru" if any("\u0400" <= c <= "\u04FF" for c in args.search) else "en"
            url = f"https://dev.prineside.com/{lang}/gtasa_samp_model_id/search/?q={urllib.parse.quote(args.search)}"
            raw, status = http_get(url, timeout=10)
            if raw:
                page = raw.decode("utf-8", errors="ignore")
                seen = set(ids)
                for mid_s, slug in re.findall(r"/model/(\d+)-([^/\"']+)/", page):
                    mid = int(mid_s)
                    if mid not in seen:
                        seen.add(mid)
                        print(f"[online:{lang}] #{mid} {html.unescape(slug)}")
                        ids.append(mid)
                    if len(ids) >= args.limit:
                        break
            else:
                print(f"[online] unavailable (status={status})")

    # Fetch (.dff + parallel TXD/PNG textures) and/or print dimensions & recommended rot
    for mid in ids[: args.limit]:
        if args.fetch:
            info = prefetch_model_assets(mid, allow_network=not args.offline, gta_path=gpath)
            if info:
                b = info["bounds"]
                sx, sy, sz = b["size"]
                print(
                    f"  3D #{mid} ({info['dff'].name}) txd={info['txd']} "
                    f"textures={info['textures_ok']}/{info['textures_total']} "
                    f"size=({sx:.2f}x{sy:.2f}x{sz:.2f}) tris={b['tris']} "
                    f"thinnest={b['thinnest_axis']} -> rot={list(b['recommended_rot'])}"
                )
                if info["missing"]:
                    print(f"  missing #{mid}: {', '.join(t for _, t in info['missing'])}")
            else:
                print(f"  3D #{mid}: DFF unavailable")
        else:
            b = get_model_bounds(mid, allow_network=False, gta_path=gpath)
            if b:
                sx, sy, sz = b["size"]
                print(
                    f"  bounds #{mid}: size=({sx:.2f} x {sy:.2f} x {sz:.2f})  tris={b['tris']}  "
                    f"thinnest={b['thinnest_axis']} -> recommended rot={list(b['recommended_rot'])} zoom={b['recommended_zoom']}"
                )
                if b["textures"]:
                    print(f"  textures #{mid}: {', '.join(b['textures'][:8])}")
    return 0


# ---------------------------------------------------------------------------
# Subcommand: sprites (search open.mp 450-sprite catalog)
# ---------------------------------------------------------------------------
def cmd_sprites(args: argparse.Namespace) -> int:
    if args.clear_failed:
        _require_imaging(as_json=args.json)
        from tdlib.sprites import clear_sprite_failed_cache
        clear_sprite_failed_cache()
        if not args.json:
            print("OK cleared cache/sprites/failed.json")
        if not args.search and not args.txd and not args.sheet:
            return 0
    if not SPRITES_CATALOG_PATH.exists():
        _fail(f"sprites catalog missing at {SPRITES_CATALOG_PATH}", as_json=args.json)
    entries = json.loads(SPRITES_CATALOG_PATH.read_text(encoding="utf-8"))
    q = (args.search or "").lower().strip()
    txd_f = (args.txd or "").lower().strip()
    matches = []
    for e in entries:
        if txd_f and e["txd"].lower() != txd_f:
            continue
        if q:
            hay = f"{e['sprite']} {e.get('tags', '')}".lower()
            if q not in hay:
                continue
        matches.append(e)
    written: Optional[Path] = None
    if args.sheet and matches:
        _require_imaging(as_json=args.json)
        from tdlib.sprites import render_sprites_sheet
        slug = re.sub(r"[^a-z0-9_]+", "_", (args.search or args.txd or "all").lower()).strip("_") or "all"
        out_p = Path(args.out) if args.out else (SKILL_ROOT / "cache" / f"sprites_{slug}.png")
        written = render_sprites_sheet(
            [e["sprite"] for e in matches[: min(16, args.limit)]],
            out_p,
            title=f"Sprites: {args.search or args.txd or 'all'}",
            allow_network=not args.offline,
        )
    if args.json:
        print(json.dumps({
            "status": "ok",
            "matched": len(matches),
            "total": len(entries),
            "items": matches[: args.limit],
            "sheet": str(written) if written else None,
        }, indent=2, ensure_ascii=False))
        return 0
    print(f"SPRITES matched {len(matches)}/{len(entries)} (showing up to {args.limit}):")
    for e in matches[: args.limit]:
        tg = f"  [{e['tags']}]" if e.get("tags") else ""
        print(f"  {e['sprite']}{tg}")
    if written:
        print(f"sheet: {written}")
    return 0


# ---------------------------------------------------------------------------
# Subcommand: inspect  (1u grid debug for a single element or all problem elements)
# ---------------------------------------------------------------------------
def cmd_inspect(args: argparse.Namespace) -> int:
    _require_imaging()
    from tdlib.render import render_inspect_sheet
    screen_path = Path(args.screen)
    screen = _load_screen(screen_path)
    tokens = _resolve_theme_tokens(screen, args.theme, args.theme_file)
    aspect = screen.get("aspect", "16:9")
    encoding = screen.get("encoding", "sanltd")
    prefix = screen.get("prefix") or screen.get("screen") or screen.get("name") or "UI"
    w720, h720 = RES_TABLE["720p"].get(aspect, (1280, 720))

    g_prims, p_prims, _, cw = resolve_screen(screen, tokens, screen_w=w720, screen_h=h720)
    errors, warnings, stats = validate_primitives(
        g_prims, p_prims, screen.get("animations", []), cw, encoding=encoding, screen_w=w720, screen_h=h720, prefix=prefix
    )

    hover_int = parse_color(screen.get("hover_color", "#F59E0BFF")) if args.hover else None
    if args.all:
        targets = stats.get("problem_ids", [])
        if not targets:
            print("OK  no problem elements to inspect.")
            return 0
    elif args.id:
        targets = [args.id]
    elif args.hover:
        targets = list(dict.fromkeys(td.source_id or td.id_name for td in (g_prims + p_prims) if td.selectable))[:6]
        if not targets:
            print("No selectable elements to inspect in --hover mode.")
            return 0
    else:
        print("Specify --id <component_id>, --all, or --hover")
        return 1

    out_path = Path(args.out) if args.out else screen_path.with_name(f"{screen_path.stem}_inspect.png")
    written = render_inspect_sheet(g_prims, p_prims, targets, out_path, stats, aspect=aspect, encoding=encoding, hover_color=hover_int)
    if not written:
        print(f"Element(s) not found: {targets}")
        return 1
    for i, e in enumerate(errors, 1):
        print(f"E{i}  {e}")
    for i, wr in enumerate(warnings, 1):
        print(f"W{i}  {wr}")
    print(f"inspect: {written}")
    return 0


# ---------------------------------------------------------------------------
# Subcommand: test
# ---------------------------------------------------------------------------
def cmd_test(args: argparse.Namespace) -> int:
    runner = SKILL_ROOT / "evals" / "run_tests.py"
    cmd = [sys.executable, str(runner)]
    if args.require_pawncc:
        cmd.append("--require-pawncc")
    if args.include:
        cmd.extend(["--include", args.include])
    return subprocess.run(cmd).returncode


def main() -> int:
    ap = argparse.ArgumentParser(prog="td.py", description="SA:MP 0.3.7-R5 TextDraw Skill CLI")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_new = sub.add_parser("new", help="Create a valid starter screen JSON from a skeleton")
    p_new.add_argument("--skeleton", choices=list_skeletons(), default=None)
    p_new.add_argument("--theme", type=str, default=None)
    p_new.add_argument("--seed", type=int, default=None)
    p_new.add_argument("--name", type=str, default=None)
    p_new.add_argument("--history", type=str, default=None)
    p_new.add_argument("--record", action="store_true")
    p_new.add_argument("-o", "--out", type=str, default=None)
    p_new.set_defaults(func=cmd_new)

    p_plan = sub.add_parser("plan", help="Generate seeded diverse design plan (checks history.json)")
    p_plan.add_argument("--seed", type=int, default=None)
    p_plan.add_argument("--theme", type=str, default=None)
    p_plan.add_argument("--skeleton", type=str, default=None)
    p_plan.add_argument("--history", type=str, default=None)
    p_plan.add_argument("--record", action="store_true")
    p_plan.set_defaults(func=cmd_plan)

    p_build = sub.add_parser("build", help="One-shot: layout + validate + single sheet + Pawn + pawncc")
    p_build.add_argument("screen", help="Path to screen JSON")
    p_build.add_argument("-o", "--out", type=str, default=None, help="Output .gen.inc path")
    p_build.add_argument("--out-dir", type=str, default=None, help="Output directory for sheet & .inc")
    p_build.add_argument("--theme", type=str, default=None)
    p_build.add_argument("--theme-file", type=str, default=None)
    p_build.add_argument("--standalone", action="store_true")
    p_build.add_argument("--pawncc", action="store_true")
    p_build.add_argument("--include", type=str, default=None, help="Path to real SA:MP/open.mp include directory (with a_samp.inc)")
    p_build.add_argument("--ref", type=str, default=None, help="Reference image to place side-by-side on the preview sheet")
    p_build.add_argument("--annotate", action="store_true", help="Also emit Set-of-Marks annotated preview with component IDs")
    p_build.add_argument("--debug", action="store_true", help="Also emit 720p debug overlay")
    p_build.add_argument("--crop", action="store_true", help="Also emit 720p 3x crop")
    p_build.add_argument("--no-render", action="store_true")
    p_build.add_argument("--offline", action="store_true", help="Never use network for model/texture cache")
    p_build.add_argument("--no-pawn", action="store_true")
    p_build.add_argument("--force", action="store_true")
    p_build.add_argument("--json", action="store_true", help="Emit machine-readable JSON report to stdout")
    p_build.add_argument("--verbose", action="store_true", help="List all warnings without truncation")
    p_build.set_defaults(func=cmd_build)

    p_mod = sub.add_parser("models", help="Search local model index, inspect bounds/thinnest axis, or render 8-angle sheet")
    p_mod.add_argument("ids", nargs="*")
    p_mod.add_argument("--search", type=str, default=None)
    p_mod.add_argument("--kind", choices=["v", "s", "o"], default=None, help="Filter catalog by kind: v=vehicle, s=skin, o=object")
    p_mod.add_argument("--clear-failed", action="store_true", help="Clear cache/textures/failed.json before fetching")
    p_mod.add_argument("--angles", type=int, default=None, help="Render 8-angle contact sheet with rot/zoom labels for model ID")
    p_mod.add_argument("--save-rot", type=str, default=None, help="Save rot (rx,ry,rz) for first ID into data/models_index.json")
    p_mod.add_argument("--zoom", type=float, default=1.0)
    p_mod.add_argument("--verified", choices=["preview_only", "in_game"], default="preview_only")
    p_mod.add_argument("--name", type=str, default=None)
    p_mod.add_argument("--tags", type=str, default=None)
    p_mod.add_argument("-o", "--out", type=str, default=None)
    p_mod.add_argument("--online", action="store_true")
    p_mod.add_argument("--offline", action="store_true")
    p_mod.add_argument("--fetch", action="store_true", help="Download 3D .dff (assets.open.mp) or 2D fallback into cache")
    p_mod.add_argument("--gta-path", type=str, default=None, help="Optional local GTA:SA folder for IMG v2 .dff extraction")
    p_mod.add_argument("--limit", type=int, default=6)
    p_mod.set_defaults(func=cmd_models)

    p_spr = sub.add_parser("sprites", help="Search the 450-sprite open.mp TextDraw sprites catalog and render visual sheets")
    p_spr.add_argument("--search", type=str, default=None, help="Keyword to search in sprite name, TXD, or tags")
    p_spr.add_argument("--txd", type=str, default=None, help="Filter by TXD archive (e.g. LD_BEAT, hud, samaps)")
    p_spr.add_argument("--sheet", action="store_true", help="Render a 4xN visual contact sheet of matching sprites")
    p_spr.add_argument("-o", "--out", type=str, default=None, help="Output PNG path for --sheet")
    p_spr.add_argument("--offline", action="store_true", help="Use cached sprites only")
    p_spr.add_argument("--clear-failed", action="store_true", help="Clear cache/sprites/failed.json")
    p_spr.add_argument("--json", action="store_true", help="Emit JSON output to stdout")
    p_spr.add_argument("--limit", type=int, default=16)
    p_spr.set_defaults(func=cmd_sprites)

    p_insp = sub.add_parser("inspect", help="Zoomed 1u-grid diagnostic view for --id <comp> or --all problem elements")
    p_insp.add_argument("screen", help="Path to screen JSON")
    p_insp.add_argument("--id", type=str, default=None, help="Component id to inspect")
    p_insp.add_argument("--all", action="store_true", help="Inspect all problem elements in one sheet")
    p_insp.add_argument("--hover", action="store_true", help="Show Normal | Hover side-by-side simulation using screen hover_color")
    p_insp.add_argument("-o", "--out", type=str, default=None)
    p_insp.add_argument("--theme", type=str, default=None)
    p_insp.add_argument("--theme-file", type=str, default=None)
    p_insp.set_defaults(func=cmd_inspect)

    p_test = sub.add_parser("test", help="Run geometry, screen, and diversity test suite")
    p_test.add_argument("--require-pawncc", action="store_true", help="Fail if pawncc is not installed on PATH")
    p_test.add_argument("--include", type=str, default=None, help="Path to real SA:MP/open.mp include directory (with a_samp.inc)")
    p_test.set_defaults(func=cmd_test)

    args = ap.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
