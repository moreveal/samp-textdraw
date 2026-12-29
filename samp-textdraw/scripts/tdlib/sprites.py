"""On-demand parallel GTA:SA / open.mp TextDraw sprite cache, ink metrics, and contact-sheet renderer.

Downloads only requested sprites from https://assets.open.mp/assets/images/sprites/<TXD>/<name>.png
into cache/sprites/<txd>/<name>.png (gitignored), remembers failures in cache/sprites/failed.json,
and caches native size + visible ink ratio in cache/sprites/_metrics.json.
"""

import json
import math
import threading
import urllib.parse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

import numpy as np
from PIL import Image, ImageDraw

from .geometry import SKILL_ROOT
from .net import http_get, is_http_4xx

SPRITES_CATALOG_PATH = SKILL_ROOT / "data" / "sprites_catalog.json"
CACHE_SPRITES_DIR = SKILL_ROOT / "cache" / "sprites"
SPRITES_FAILED_PATH = CACHE_SPRITES_DIR / "failed.json"
SPRITES_METRICS_PATH = CACHE_SPRITES_DIR / "_metrics.json"
OPENMP_SPRITE_BASE = "https://assets.open.mp/assets/images/sprites/"

_LOCK = threading.Lock()
_CATALOG_MAP: Optional[Dict[str, Tuple[str, str]]] = None  # "lib:tex".lower() -> (ExactTXD, ExactName)
_IMG_MEM_CACHE: Dict[str, Optional[Image.Image]] = {}
_FAILED_MEM: Optional[Set[str]] = None
_METRICS_MEM: Optional[Dict[str, Dict[str, Any]]] = None
_NET_COUNT = 0


def reset_sprite_net_counter() -> None:
    global _NET_COUNT
    with _LOCK:
        _NET_COUNT = 0


def get_sprite_net_counter() -> int:
    with _LOCK:
        return _NET_COUNT


def clear_sprite_failed_cache() -> None:
    global _FAILED_MEM
    with _LOCK:
        _FAILED_MEM = set()
        if SPRITES_FAILED_PATH.exists():
            try:
                SPRITES_FAILED_PATH.unlink()
            except OSError:
                pass


def _load_catalog_map() -> Dict[str, Tuple[str, str]]:
    global _CATALOG_MAP
    with _LOCK:
        if _CATALOG_MAP is not None:
            return _CATALOG_MAP
        mp: Dict[str, Tuple[str, str]] = {}
        if SPRITES_CATALOG_PATH.exists():
            try:
                for e in json.loads(SPRITES_CATALOG_PATH.read_text(encoding="utf-8")):
                    mp[str(e["sprite"]).lower()] = (str(e["txd"]), str(e["name"]))
            except Exception:
                pass
        _CATALOG_MAP = mp
        return mp


def _load_failed() -> Set[str]:
    global _FAILED_MEM
    with _LOCK:
        if _FAILED_MEM is None:
            if SPRITES_FAILED_PATH.exists():
                try:
                    _FAILED_MEM = set(json.loads(SPRITES_FAILED_PATH.read_text(encoding="utf-8")))
                except Exception:
                    _FAILED_MEM = set()
            else:
                _FAILED_MEM = set()
        return _FAILED_MEM


def _mark_failed(key: str) -> None:
    global _FAILED_MEM
    with _LOCK:
        if _FAILED_MEM is None:
            _FAILED_MEM = set()
        if key not in _FAILED_MEM:
            _FAILED_MEM.add(key)
            CACHE_SPRITES_DIR.mkdir(parents=True, exist_ok=True)
            SPRITES_FAILED_PATH.write_text(json.dumps(sorted(_FAILED_MEM), indent=2), encoding="utf-8")


def _load_metrics() -> Dict[str, Dict[str, Any]]:
    global _METRICS_MEM
    with _LOCK:
        if _METRICS_MEM is None:
            if SPRITES_METRICS_PATH.exists():
                try:
                    _METRICS_MEM = json.loads(SPRITES_METRICS_PATH.read_text(encoding="utf-8"))
                except Exception:
                    _METRICS_MEM = {}
            else:
                _METRICS_MEM = {}
        return _METRICS_MEM


def _record_metrics(key: str, img: Image.Image) -> Dict[str, Any]:
    global _METRICS_MEM
    w, h = img.size
    arr = np.asarray(img, dtype=np.uint8)
    alpha = arr[:, :, 3]
    ys, xs = np.nonzero(alpha >= 64)
    if len(xs) > 0:
        vis_w = round((int(xs.max()) - int(xs.min()) + 1) / max(1, w), 3)
        vis_h = round((int(ys.max()) - int(ys.min()) + 1) / max(1, h), 3)
    else:
        vis_w, vis_h = 1.0, 1.0
    rec = {"w": w, "h": h, "vis_w": vis_w, "vis_h": vis_h}
    with _LOCK:
        m = _METRICS_MEM if _METRICS_MEM is not None else {}
        if m.get(key) != rec:
            m[key] = rec
            _METRICS_MEM = m
            CACHE_SPRITES_DIR.mkdir(parents=True, exist_ok=True)
            SPRITES_METRICS_PATH.write_text(json.dumps(m, indent=2, sort_keys=True), encoding="utf-8")
    return rec


def get_sprite_metrics(sprite_name: str) -> Optional[Dict[str, Any]]:
    return _load_metrics().get(sprite_name.strip().lower())


def _canonical_parts(sprite_name: str) -> Optional[Tuple[str, str]]:
    s = sprite_name.strip()
    if ":" not in s:
        return None
    low = s.lower()
    mp = _load_catalog_map()
    if low in mp:
        return mp[low]
    lib, tex = s.split(":", 1)
    return (lib.strip(), tex.strip())


def get_sprite_image(sprite_name: str, allow_network: bool = False) -> Optional[Image.Image]:
    """Load sprite RGBA Image from RAM/disk cache, downloading from assets.open.mp once if allowed."""
    global _NET_COUNT
    parts = _canonical_parts(sprite_name)
    if parts is None:
        return None
    txd, tex = parts
    key = f"{txd}:{tex}".lower()

    # LD_SPAC:white is a solid rectangle — never needs network
    if key == "ld_spac:white":
        return None

    with _LOCK:
        if key in _IMG_MEM_CACHE:
            return _IMG_MEM_CACHE[key]

    # 1. Local assets/txd override or disk cache
    for cand in (
        SKILL_ROOT / "assets" / "txd" / txd.lower() / f"{tex.lower()}.png",
        CACHE_SPRITES_DIR / txd.lower() / f"{tex.lower()}.png",
    ):
        if cand.exists() and cand.stat().st_size > 64:
            try:
                img = Image.open(cand).convert("RGBA")
                with _LOCK:
                    _IMG_MEM_CACHE[key] = img
                if key not in _load_metrics():
                    _record_metrics(key, img)
                return img
            except Exception:
                pass

    if not allow_network:
        return None

    if key in _load_failed():
        return None

    url = f"{OPENMP_SPRITE_BASE}{urllib.parse.quote(txd)}/{urllib.parse.quote(tex)}.png"
    with _LOCK:
        _NET_COUNT += 1
    data, status = http_get(url, timeout=8)
    if data and len(data) > 64 and data[:8] == b"\x89PNG\r\n\x1a\n":
        try:
            out_dir = CACHE_SPRITES_DIR / txd.lower()
            out_dir.mkdir(parents=True, exist_ok=True)
            dst = out_dir / f"{tex.lower()}.png"
            dst.write_bytes(data)
            img = Image.open(dst).convert("RGBA")
            with _LOCK:
                _IMG_MEM_CACHE[key] = img
            _record_metrics(key, img)
            return img
        except Exception:
            pass

    if is_http_4xx(status):
        _mark_failed(key)
    return None


def prefetch_sprites(sprite_names: List[str], allow_network: bool = True) -> Dict[str, Optional[Image.Image]]:
    """Fetch/load a list of sprites in parallel (8 threads) — fast ~0.8s for a full screen or contact sheet."""
    uniq = list(dict.fromkeys(s.strip() for s in sprite_names if ":" in s and s.strip().lower() != "ld_spac:white"))
    if not uniq:
        return {}
    if allow_network and len(uniq) >= 2:
        with ThreadPoolExecutor(max_workers=8) as pool:
            imgs = list(pool.map(lambda s: get_sprite_image(s, allow_network=True), uniq))
        return dict(zip(uniq, imgs))
    return {s: get_sprite_image(s, allow_network=allow_network) for s in uniq}


def _checkerboard(w: int, h: int, cell: int = 8) -> Image.Image:
    """Dark checkerboard tile so both white and black sprites + transparent padding are clearly visible."""
    img = Image.new("RGBA", (w, h), (26, 31, 42, 255))
    dr = ImageDraw.Draw(img)
    for y in range(0, h, cell):
        for x in range(0, w, cell):
            if ((x // cell) + (y // cell)) % 2 == 1:
                dr.rectangle((x, y, min(w - 1, x + cell - 1), min(h - 1, y + cell - 1)), fill=(36, 43, 58, 255))
    return img


def render_sprites_sheet(
    sprite_names: List[str],
    out_path: Path,
    title: str = "Sprites",
    allow_network: bool = True,
) -> Optional[Path]:
    """Render a compact 4-column visual contact sheet of sprites with native aspect and visible-area labels."""
    from .render import _load_ui_ttf

    if not sprite_names:
        return None
    names = sprite_names[:16]
    fetched = prefetch_sprites(names, allow_network=allow_network)

    cols = min(4, len(names))
    rows = math.ceil(len(names) / cols)
    tile_sz = 112
    pad = 10
    lbl_h = 28
    top_h = 26
    W = cols * tile_sz + (cols + 1) * pad
    H = top_h + rows * (tile_sz + lbl_h) + (rows + 1) * pad

    sheet = Image.new("RGB", (W, H), (14, 17, 24))
    dr = ImageDraw.Draw(sheet)
    fnt = _load_ui_ttf(12, bold=True)
    fnt_sm = _load_ui_ttf(10, bold=False)

    dr.rectangle((0, 0, W, top_h), fill=(9, 11, 17))
    dr.text((pad, 6), f"{title} ({len(names)} shown)", fill=(226, 232, 240), font=fnt)

    for idx, sname in enumerate(names):
        r, c = divmod(idx, cols)
        x0 = pad + c * (tile_sz + pad)
        y0 = top_h + pad + r * (tile_sz + lbl_h + pad)
        bg = _checkerboard(tile_sz, tile_sz, cell=8)

        img = fetched.get(sname)
        if sname.lower() == "ld_spac:white":
            dr_bg = ImageDraw.Draw(bg)
            dr_bg.rectangle((16, 16, tile_sz - 17, tile_sz - 17), fill=(255, 255, 255, 255))
            meta_txt = "solid 1:1 (100%)"
        elif img is not None:
            # Fit preserving native aspect inside tile_sz - 12
            max_d = tile_sz - 12
            scale = min(max_d / max(1, img.width), max_d / max(1, img.height))
            nw = max(1, int(round(img.width * scale)))
            nh = max(1, int(round(img.height * scale)))
            resized = img.resize((nw, nh), Image.Resampling.BILINEAR)
            bg.alpha_composite(resized, ((tile_sz - nw) // 2, (tile_sz - nh) // 2))
            m = get_sprite_metrics(sname)
            if m:
                ar = m["w"] / max(1, m["h"])
                vis_pct = int(round(min(m["vis_w"], m["vis_h"]) * 100))
                meta_txt = f"{m['w']}x{m['h']} ({ar:.2f}) vis:{vis_pct}%"
            else:
                meta_txt = f"{img.width}x{img.height}"
        else:
            dr_bg = ImageDraw.Draw(bg)
            dr_bg.text((16, tile_sz // 2 - 6), "offline/404", fill=(248, 113, 113, 255), font=fnt_sm)
            meta_txt = "missing"

        sheet.paste(bg.convert("RGB"), (x0, y0))
        dr.rectangle((x0, y0, x0 + tile_sz - 1, y0 + tile_sz - 1), outline=(51, 65, 85), width=1)
        dr.text((x0 + 2, y0 + tile_sz + 2), sname[:18], fill=(241, 245, 249), font=fnt_sm)
        dr.text((x0 + 2, y0 + tile_sz + 14), meta_txt, fill=(148, 163, 184), font=fnt_sm)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_path, compress_level=1)
    return out_path
