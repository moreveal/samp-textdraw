"""RenderWare DFF parser, IMG v2 & IDE reader, Prineside TXD/PNG texture cache,
and exact SA:MP 0.3.7-R5 SetPreviewRot 3D software rasterizer with perspective-correct UV + Z-buffer.

Assembly-verified against samp.dll 0.3.7-R5 (0x1006BE40, 0x1006C140, 0x1006C3C0, 0x1006C9B0):
- Bounding sphere radius = max(||v - center||) (approximates CColModel::m_boundSphere.m_fRadius)
- POSTCONCAT X -> Y -> Z rotation (M = Rx * Ry * Rz) around local origin (0, 0, 0)
- Camera at (0, 0, 50) looking -Y, up +Z, ViewWindow(0.5, 0.5) => FOV = 2*atan(0.5) = 53.13 deg
"""

import json
import math
import os
import re
import struct
import threading
import urllib.parse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

import numpy as np
from PIL import Image

from .geometry import SKILL_ROOT
from .net import http_get, is_http_4xx

CATALOG_PATH = SKILL_ROOT / "data" / "model_catalog.json"
CACHE_DFF_DIR = SKILL_ROOT / "cache" / "dff"
CACHE_TEX_DIR = SKILL_ROOT / "cache" / "textures"
TXD_MAP_PATH = CACHE_TEX_DIR / "txd_map.json"
FAILED_CACHE_PATH = CACHE_TEX_DIR / "failed.json"

OPENMP_DFF_BASE = "https://assets.open.mp/models/models/"
PRINESIDE_MODEL_BASE = "https://dev.prineside.com/ru/gtasa_samp_model_id/model/"
PRINESIDE_PNG_BASE = "https://files.prineside.com/gtasa_samp_game_texture//png/"

# RenderWare chunk IDs
_CHUNK_STRING = 0x2
_CHUNK_EXTENSION = 0x3
_CHUNK_TEXTURE = 0x6
_CHUNK_MATERIAL = 0x7
_CHUNK_MATLIST = 0x8
_CHUNK_FRAMELIST = 0xE
_CHUNK_GEOMETRY = 0xF
_CHUNK_CLUMP = 0x10
_CHUNK_ATOMIC = 0x14
_CHUNK_GEOMETRYLIST = 0x1A
_CHUNK_FRAME = 0x253F2FE

# Geometry flags
_FLAGS_TEXTURED = 0x4
_FLAGS_PRELIT = 0x8
_FLAGS_TEXTURED2 = 0x80

# Complete GTA:SA 1.0 US carcols.dat palette (128 entries: 0..127, gta:0xB4E480)
VEH_PALETTE: Dict[int, Tuple[int, int, int]] = {
    0: (0, 0, 0), 1: (245, 245, 245), 2: (42, 119, 161), 3: (132, 4, 16),
    4: (38, 55, 57), 5: (134, 68, 110), 6: (215, 142, 16), 7: (76, 117, 183),
    8: (189, 190, 198), 9: (94, 112, 114), 10: (70, 89, 122), 11: (101, 106, 121),
    12: (93, 126, 141), 13: (88, 89, 90), 14: (214, 218, 214), 15: (156, 161, 163),
    16: (51, 95, 63), 17: (115, 14, 26), 18: (123, 10, 42), 19: (159, 157, 148),
    20: (59, 78, 120), 21: (115, 46, 62), 22: (105, 30, 59), 23: (150, 145, 140),
    24: (81, 84, 89), 25: (63, 62, 69), 26: (165, 169, 167), 27: (99, 92, 90),
    28: (61, 74, 104), 29: (151, 149, 146), 30: (66, 31, 33), 31: (95, 39, 43),
    32: (132, 148, 171), 33: (118, 123, 124), 34: (100, 100, 100), 35: (90, 87, 82),
    36: (37, 37, 39), 37: (45, 58, 53), 38: (147, 163, 150), 39: (109, 122, 136),
    40: (34, 25, 24), 41: (111, 103, 95), 42: (124, 28, 42), 43: (95, 10, 21),
    44: (25, 56, 38), 45: (93, 27, 32), 46: (157, 152, 114), 47: (122, 117, 96),
    48: (152, 149, 134), 49: (173, 176, 176), 50: (132, 137, 136), 51: (48, 79, 69),
    52: (77, 98, 104), 53: (22, 34, 72), 54: (39, 47, 75), 55: (125, 98, 86),
    56: (158, 164, 171), 57: (156, 141, 113), 58: (109, 24, 34), 59: (78, 104, 129),
    60: (156, 156, 152), 61: (145, 115, 71), 62: (102, 28, 38), 63: (148, 157, 159),
    64: (164, 167, 165), 65: (142, 140, 70), 66: (52, 26, 30), 67: (106, 122, 140),
    68: (170, 173, 142), 69: (171, 152, 143), 70: (133, 31, 46), 71: (111, 130, 151),
    72: (88, 88, 83), 73: (154, 167, 144), 74: (96, 26, 35), 75: (32, 32, 44),
    76: (164, 160, 150), 77: (170, 157, 132), 78: (120, 34, 43), 79: (14, 49, 109),
    80: (114, 42, 63), 81: (123, 113, 94), 82: (116, 29, 40), 83: (30, 46, 50),
    84: (77, 50, 47), 85: (124, 27, 68), 86: (46, 91, 32), 87: (57, 90, 131),
    88: (109, 40, 55), 89: (167, 162, 143), 90: (175, 177, 177), 91: (54, 65, 85),
    92: (109, 108, 110), 93: (15, 106, 137), 94: (32, 75, 107), 95: (43, 62, 87),
    96: (155, 159, 157), 97: (108, 132, 149), 98: (77, 93, 96), 99: (174, 155, 127),
    100: (64, 108, 143), 101: (31, 37, 59), 102: (171, 146, 118), 103: (19, 69, 115),
    104: (150, 129, 108), 105: (100, 104, 106), 106: (16, 80, 130), 107: (161, 153, 131),
    108: (56, 86, 148), 109: (82, 86, 97), 110: (127, 105, 86), 111: (140, 146, 154),
    112: (89, 110, 135), 113: (71, 53, 50), 114: (68, 98, 79), 115: (115, 10, 39),
    116: (34, 52, 87), 117: (100, 13, 27), 118: (163, 173, 198), 119: (105, 88, 83),
    120: (155, 139, 128), 121: (98, 11, 28), 122: (91, 93, 94), 123: (98, 68, 40),
    124: (115, 24, 39), 125: (27, 55, 109), 126: (236, 106, 174), 127: (0, 0, 0),
}

_CATALOG_BY_ID: Optional[Dict[int, Tuple[str, str, str]]] = None
_PARSED_MESH_CACHE: Dict[int, Optional[Dict[str, Any]]] = {}
_RENDER_CACHE: Dict[Tuple[int, float, float, float, float, Optional[Tuple[int, int]], int], Optional[Image.Image]] = {}
_TEX_IMG_CACHE: Dict[Tuple[str, str], Optional[np.ndarray]] = {}
_TXD_MAP_MEM: Optional[Dict[str, str]] = None
_FAILED_MEM: Optional[Set[str]] = None
_IDE_TXD_INDEX: Optional[Dict[int, str]] = None
_MISSING_TEXTURES: Dict[int, List[Tuple[str, str]]] = {}
_CACHE_LOCK = threading.Lock()

# Network counter for testing zero-network cache reuse
_NETWORK_REQUEST_COUNT = 0


def clear_failed_cache() -> None:
    """Clear remembered network failures (cache/textures/failed.json)."""
    global _FAILED_MEM
    with _CACHE_LOCK:
        _FAILED_MEM = set()
        if FAILED_CACHE_PATH.exists():
            try:
                FAILED_CACHE_PATH.unlink()
            except OSError:
                pass


def reset_network_counter() -> None:
    global _NETWORK_REQUEST_COUNT
    _NETWORK_REQUEST_COUNT = 0


def get_network_request_count() -> int:
    return _NETWORK_REQUEST_COUNT


def clear_render_cache() -> None:
    _RENDER_CACHE.clear()


def get_missing_textures(model_id: int) -> List[Tuple[str, str]]:
    """Return list of (txd_name, tex_name) that were missing when rendering model_id."""
    return list(_MISSING_TEXTURES.get(model_id, []))


def load_catalog() -> Dict[int, Tuple[str, str, str]]:
    """Return {model_id: (dff_name, human_name, kind)} from model_catalog.json."""
    global _CATALOG_BY_ID
    if _CATALOG_BY_ID is None:
        _CATALOG_BY_ID = {}
        if CATALOG_PATH.exists():
            raw = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
            for row in raw:
                _CATALOG_BY_ID[int(row[0])] = (str(row[1]), str(row[2]), str(row[3]))
    return _CATALOG_BY_ID


def search_catalog(query: str, limit: int = 8, kind: Optional[str] = None) -> List[Tuple[int, str, str, str]]:
    """Fast ranked offline search across all 10,303 SA:MP models with optional kind filter (v/s/o)."""
    q = query.lower().strip()
    if not q:
        return []
    tokens = [t for t in re.split(r"[\s_\-]+", q) if t]

    scored: List[Tuple[int, int, str, str, str]] = []
    for mid, (dff_name, hname, mkind) in load_catalog().items():
        if kind and mkind != kind:
            continue
        mid_s = str(mid)
        dl = dff_name.lower()
        hl = hname.lower()
        hay = f"{mid_s} {dl} {hl}"
        score = 0
        if q == mid_s:
            score = 100
        elif q == dl or q == hl:
            score = 90
        elif dl.startswith(q) or hl.startswith(q):
            score = 75
        elif all(t in hay for t in tokens):
            score = 60
        if score > 0:
            if not any(b in dl for b in ("lod", "_dam", "_vlo")):
                score += 5
            scored.append((score, mid, dff_name, hname, mkind))

    scored.sort(key=lambda x: (-x[0], x[1]))
    return [(mid, dn, hn, mk) for _, mid, dn, hn, mk in scored[:limit]]


def _load_txd_map() -> Dict[str, str]:
    global _TXD_MAP_MEM
    if _TXD_MAP_MEM is None:
        if TXD_MAP_PATH.exists():
            try:
                _TXD_MAP_MEM = json.loads(TXD_MAP_PATH.read_text(encoding="utf-8"))
            except Exception:
                _TXD_MAP_MEM = {}
        else:
            _TXD_MAP_MEM = {}
    return _TXD_MAP_MEM


def _save_txd_map() -> None:
    if _TXD_MAP_MEM is not None:
        CACHE_TEX_DIR.mkdir(parents=True, exist_ok=True)
        TXD_MAP_PATH.write_text(json.dumps(_TXD_MAP_MEM, indent=2, sort_keys=True), encoding="utf-8")


def _load_failed() -> Set[str]:
    global _FAILED_MEM
    if _FAILED_MEM is None:
        if FAILED_CACHE_PATH.exists():
            try:
                _FAILED_MEM = set(json.loads(FAILED_CACHE_PATH.read_text(encoding="utf-8")))
            except Exception:
                _FAILED_MEM = set()
        else:
            _FAILED_MEM = set()
    return _FAILED_MEM


def _mark_failed(key: str) -> None:
    with _CACHE_LOCK:
        failed = _load_failed()
        if key not in failed:
            failed.add(key)
            CACHE_TEX_DIR.mkdir(parents=True, exist_ok=True)
            FAILED_CACHE_PATH.write_text(json.dumps(sorted(failed), indent=2), encoding="utf-8")


_LAST_HTTP_STATUS: Dict[int, int] = {}


def _http_get(url: str, timeout: int = 10) -> Optional[bytes]:
    global _NETWORK_REQUEST_COUNT
    with _CACHE_LOCK:
        _NETWORK_REQUEST_COUNT += 1
    data, status = http_get(url, timeout=timeout)
    _LAST_HTTP_STATUS[threading.get_ident()] = status
    return data


def _last_was_http_4xx() -> bool:
    return is_http_4xx(_LAST_HTTP_STATUS.get(threading.get_ident(), 0))


def _scan_ide_txds(gta_path: Path) -> Dict[int, str]:
    """Parse local GTA:SA .ide files to map model_id -> txd_name."""
    global _IDE_TXD_INDEX
    if _IDE_TXD_INDEX is not None:
        return _IDE_TXD_INDEX
    _IDE_TXD_INDEX = {}
    ide_dirs = [gta_path / "data", gta_path / "SAMP"]
    sections = {"objs", "tobj", "cars", "peds", "weap", "hier", "anim"}
    for base in ide_dirs:
        if not base.exists():
            continue
        for ide_file in base.rglob("*.ide"):
            try:
                sec = ""
                for raw_line in ide_file.read_text(encoding="latin-1", errors="ignore").splitlines():
                    line = raw_line.split("#", 1)[0].strip()
                    if not line:
                        continue
                    low = line.lower()
                    if low in sections:
                        sec = low
                        continue
                    if low == "end":
                        sec = ""
                        continue
                    if sec:
                        parts = [p.strip() for p in line.split(",")]
                        if len(parts) >= 3 and parts[0].isdigit():
                            _IDE_TXD_INDEX[int(parts[0])] = parts[2].lower()
            except OSError:
                continue
    return _IDE_TXD_INDEX


def resolve_txd_name(model_id: int, allow_network: bool = False, gta_path: Optional[Path] = None) -> Optional[str]:
    """Resolve TXD archive name for a model ID: cache -> local IDE -> vehicle/skin convention -> Prineside page."""
    tmap = _load_txd_map()
    key = str(model_id)
    if key in tmap:
        return tmap[key]

    # 1. Local GTA:SA IDE files if available
    gpath = gta_path or (Path(os.environ["GTA_PATH"]) if "GTA_PATH" in os.environ else None)
    if gpath and gpath.exists():
        ide_map = _scan_ide_txds(gpath)
        if model_id in ide_map:
            tmap[key] = ide_map[model_id]
            _save_txd_map()
            return tmap[key]

    cat = load_catalog()
    entry = cat.get(model_id)
    if not entry:
        return None
    dff_name, _hname, kind = entry

    # 2. Vehicles (400-611) & Skins (0-311) use their own dff_name as TXD in GTA:SA
    if kind in ("v", "s") or (400 <= model_id <= 611) or (0 <= model_id <= 311):
        txd = dff_name.lower()
        tmap[key] = txd
        _save_txd_map()
        return txd

    # 3. Prineside model page lookup (cached permanently; failures remembered)
    fail_key = f"txd:{model_id}"
    if allow_network and fail_key not in _load_failed():
        url = f"{PRINESIDE_MODEL_BASE}{model_id}-{urllib.parse.quote(dff_name)}/"
        raw = _http_get(url, timeout=10)
        if raw:
            page = raw.decode("utf-8", errors="ignore")
            m = re.search(r"/gtasa_samp_game_texture/view/([A-Za-z0-9_\-]+)/", page)
            if m:
                txd = m.group(1).lower()
                tmap[key] = txd
                _save_txd_map()
                return txd
        if _last_was_http_4xx():
            _mark_failed(fail_key)
    return None


_TXD_PNG_INDEX_MEM: Dict[str, Dict[str, str]] = {}


def _get_txd_png_index(txd: str, allow_network: bool = False) -> Dict[str, str]:
    """Return {tex_lower: exact_png_url} for a TXD from Prineside view page (cached permanently on disk)."""
    txd_l = txd.strip().lower()
    with _CACHE_LOCK:
        if txd_l in _TXD_PNG_INDEX_MEM:
            return _TXD_PNG_INDEX_MEM[txd_l]
    idx_path = CACHE_TEX_DIR / f"_idx_{txd_l}.json"
    if idx_path.exists():
        try:
            data = json.loads(idx_path.read_text(encoding="utf-8"))
            with _CACHE_LOCK:
                _TXD_PNG_INDEX_MEM[txd_l] = data
            return data
        except Exception:
            pass
    if not allow_network:
        return {}
    fkey = f"txdidx:{txd_l}"
    if fkey in _load_failed():
        return {}
    url = f"https://dev.prineside.com/ru/gtasa_samp_game_texture/view/{urllib.parse.quote(txd_l)}/"
    raw = _http_get(url, timeout=10)
    mapping: Dict[str, str] = {}
    if raw:
        html_s = raw.decode("utf-8", errors="ignore")
        for full_url in re.findall(r"https://files\.prineside\.com/gtasa_samp_game_texture/[^\"']+\.png", html_s):
            fname = full_url.rsplit("/", 1)[-1]
            # Format: <txd>.<texname>.png
            if "." in fname:
                parts = fname[:-4].split(".", 1)
                if len(parts) == 2:
                    mapping[parts[1].lower()] = full_url
    if mapping:
        CACHE_TEX_DIR.mkdir(parents=True, exist_ok=True)
        idx_path.write_text(json.dumps(mapping, indent=2, sort_keys=True), encoding="utf-8")
        with _CACHE_LOCK:
            _TXD_PNG_INDEX_MEM[txd_l] = mapping
    elif _last_was_http_4xx():
        _mark_failed(fkey)
    return mapping


def fetch_texture_rgba(
    txd_candidates: List[str],
    tex_name: str,
    allow_network: bool = False,
) -> Optional[np.ndarray]:
    """Load texture PNG as RGBA uint8 numpy array [H, W, 4]. Checks local cache first; uses exact-case TXD index when online."""
    tex_clean = tex_name.strip().lower()
    if not tex_clean:
        return None

    # 1. In-memory or disk cache across all candidate TXDs
    for txd in txd_candidates:
        if not txd:
            continue
        ck = (txd, tex_clean)
        with _CACHE_LOCK:
            cached_arr = _TEX_IMG_CACHE.get(ck)
        if cached_arr is not None:
            return cached_arr
        png_path = CACHE_TEX_DIR / txd / f"{tex_clean}.png"
        if png_path.exists() and png_path.stat().st_size > 64:
            try:
                arr = np.asarray(Image.open(png_path).convert("RGBA"), dtype=np.uint8)
                with _CACHE_LOCK:
                    _TEX_IMG_CACHE[ck] = arr
                return arr
            except Exception:
                pass

    if not allow_network:
        return None

    # 2. Download from Prineside using exact-case TXD index (avoids 404 on MixedCase/UPPERCASE GTA texture names!)
    failed = _load_failed()
    for txd in txd_candidates:
        if not txd:
            continue
        fkey = f"{txd}.{tex_clean}"
        if fkey in failed:
            continue
        idx_map = _get_txd_png_index(txd, allow_network=True)
        if idx_map:
            url = idx_map.get(tex_clean)
            if not url:
                _mark_failed(fkey)
                continue
        else:
            url = f"{PRINESIDE_PNG_BASE}{urllib.parse.quote(txd)}.{urllib.parse.quote(tex_clean)}.png"
        data = _http_get(url, timeout=10)
        if data and len(data) > 64 and data[:8] == b"\x89PNG\r\n\x1a\n":
            out_dir = CACHE_TEX_DIR / txd
            out_dir.mkdir(parents=True, exist_ok=True)
            png_path = out_dir / f"{tex_clean}.png"
            png_path.write_bytes(data)
            try:
                arr = np.asarray(Image.open(png_path).convert("RGBA"), dtype=np.uint8)
                with _CACHE_LOCK:
                    _TEX_IMG_CACHE[(txd, tex_clean)] = arr
                return arr
            except Exception:
                pass
        if _last_was_http_4xx():
            _mark_failed(fkey)
    return None


def _read_dff_from_img(gta_path: Path, dff_filename: str) -> Optional[bytes]:
    """Read a .dff directly from GTA:SA IMG v2 archives (gta3.img, gta_int.img, SAMP/SAMP.img)."""
    target = dff_filename.lower()
    candidates = [
        gta_path / "SAMP" / "CUSTOM.img",
        gta_path / "SAMP" / "SAMP.img",
        gta_path / "models" / "gta3.img",
        gta_path / "models" / "gta_int.img",
    ]
    for img_path in candidates:
        if not img_path.exists():
            continue
        try:
            with img_path.open("rb") as f:
                hdr = f.read(8)
                if len(hdr) < 8 or hdr[:4] != b"VER2":
                    continue
                count = struct.unpack("<I", hdr[4:8])[0]
                entries = f.read(count * 32)
                for i in range(count):
                    off_sec, sz_sec = struct.unpack_from("<IH", entries, i * 32)
                    name_raw = entries[i * 32 + 8 : i * 32 + 32].split(b"\x00", 1)[0].decode("latin-1", errors="ignore").lower()
                    if name_raw == target:
                        f.seek(off_sec * 2048)
                        return f.read(sz_sec * 2048)
        except OSError:
            continue
    return None


def fetch_dff(model_id: int, allow_network: bool = False, gta_path: Optional[Path] = None) -> Optional[Path]:
    """Locate or download the .dff file for a model ID (checks lowercase first for assets.open.mp S3 CDN)."""
    cat = load_catalog()
    entry = cat.get(model_id)
    if not entry:
        return None
    dff_name = entry[0]
    dff_low = dff_name.lower()
    CACHE_DFF_DIR.mkdir(parents=True, exist_ok=True)

    # Check both lowercase and original-case cached filenames
    for cname in dict.fromkeys([dff_low, dff_name]):
        cached = CACHE_DFF_DIR / f"{cname}.dff"
        if cached.exists() and cached.stat().st_size > 64:
            return cached
    cached = CACHE_DFF_DIR / f"{dff_low}.dff"

    # 1. Local GTA:SA folder if configured (IMG v2 archives or loose .dff)
    gpath = gta_path or (Path(os.environ["GTA_PATH"]) if "GTA_PATH" in os.environ else None)
    if gpath and gpath.exists():
        raw = _read_dff_from_img(gpath, f"{dff_low}.dff")
        if raw:
            cached.write_bytes(raw)
            return cached

    # 2. Download from assets.open.mp (all files on CDN are lowercase; fallback to original case)
    fail_key = f"dff:{dff_low}"
    if allow_network and fail_key not in _load_failed():
        saw_4xx = False
        for cname in dict.fromkeys([dff_low, dff_name]):
            url = f"{OPENMP_DFF_BASE}{urllib.parse.quote(cname)}.dff"
            data = _http_get(url, timeout=10)
            if data and len(data) > 64:
                cached.write_bytes(data)
                return cached
            if _last_was_http_4xx():
                saw_4xx = True
        if saw_4xx:
            _mark_failed(fail_key)
    return None


# ---------------------------------------------------------------------------
# RenderWare DFF binary parser (Geometry + UVs + Material texture names)
# ---------------------------------------------------------------------------
class _RWReader:
    def __init__(self, data: bytes) -> None:
        self.data = data
        self.pos = 0
        self.n = len(data)

    def u32(self) -> int:
        v = struct.unpack_from("<I", self.data, self.pos)[0]
        self.pos += 4
        return v

    def i32(self) -> int:
        v = struct.unpack_from("<i", self.data, self.pos)[0]
        self.pos += 4
        return v

    def chunk(self) -> Tuple[int, int, int]:
        ctype, clen, _ver = struct.unpack_from("<III", self.data, self.pos)
        self.pos += 12
        return ctype, clen, self.pos + clen


def _parse_dff_mesh(data: bytes, kind: str) -> Optional[Dict[str, Any]]:
    """Parse RenderWare DFF into verts [N,3], uvs [N,2], tris [M,3], tri_colors [M,3],
    tri_role [M] (0=normal,1=prim,2=sec), tri_tex_idx [M] (-1=none), tex_names List[str].
    """
    r = _RWReader(data)
    try:
        ctype, _, clump_end = r.chunk()
        if ctype != _CHUNK_CLUMP:
            return None
        _, _, st_end = r.chunk()
        r.pos = st_end

        frames: List[Dict[str, Any]] = []
        geoms: List[Dict[str, Any]] = []
        atomics: List[Tuple[int, int]] = []

        while r.pos + 12 <= clump_end:
            ct, clen, cend = r.chunk()
            if ct == _CHUNK_FRAMELIST:
                _, _, fst_end = r.chunk()
                fcount = r.u32()
                for _ in range(fcount):
                    floats = struct.unpack_from("<12f", r.data, r.pos)
                    r.pos += 48
                    parent = r.i32()
                    r.pos += 4
                    mat = np.array(
                        [
                            [floats[0], floats[3], floats[6], floats[9]],
                            [floats[1], floats[4], floats[7], floats[10]],
                            [floats[2], floats[5], floats[8], floats[11]],
                            [0.0, 0.0, 0.0, 1.0],
                        ],
                        dtype=np.float32,
                    )
                    frames.append({"mat": mat, "parent": parent, "name": ""})
                r.pos = fst_end
                for fr in frames:
                    if r.pos + 12 > cend:
                        break
                    et, _, eend = r.chunk()
                    if et == _CHUNK_EXTENSION:
                        while r.pos + 12 <= eend:
                            st, slen, send = r.chunk()
                            if st == _CHUNK_FRAME:
                                fr["name"] = r.data[r.pos : r.pos + slen].split(b"\x00", 1)[0].decode("latin-1", errors="ignore")
                            r.pos = send
                    r.pos = eend

            elif ct == _CHUNK_GEOMETRYLIST:
                _, _, gst_end = r.chunk()
                gcount = r.u32()
                r.pos = gst_end
                for _ in range(gcount):
                    gt, _, gend = r.chunk()
                    if gt != _CHUNK_GEOMETRY:
                        r.pos = gend
                        continue
                    _, _, g_st_end = r.chunk()
                    flags = r.u32()
                    num_tris = r.u32()
                    num_verts = r.u32()
                    _num_morphs = r.u32()
                    num_uv = (flags >> 16) & 0xFF
                    if num_uv == 0:
                        if flags & _FLAGS_TEXTURED2:
                            num_uv = 2
                        elif flags & _FLAGS_TEXTURED:
                            num_uv = 1

                    # Skip prelit colors
                    if flags & _FLAGS_PRELIT:
                        r.pos += num_verts * 4

                    # Read first UV set (if present), skip extra UV sets
                    if num_uv >= 1 and num_verts > 0:
                        uvs = np.frombuffer(r.data, dtype="<f4", count=num_verts * 2, offset=r.pos).reshape(-1, 2).copy()
                        r.pos += num_uv * num_verts * 8
                    else:
                        uvs = np.zeros((num_verts, 2), dtype=np.float32)
                        r.pos += num_uv * num_verts * 8

                    # Read triangles: (v2, v1, mat_id, v3) as 4 uint16
                    tri_arr = np.frombuffer(r.data, dtype="<u2", count=num_tris * 4, offset=r.pos).reshape(-1, 4)
                    r.pos += num_tris * 8
                    tris = np.stack([tri_arr[:, 1], tri_arr[:, 0], tri_arr[:, 3]], axis=1).astype(np.int32)
                    mat_ids = tri_arr[:, 2].astype(np.int32)

                    # Bounding sphere (4 floats) + has_verts (u32) + has_norms (u32)
                    r.pos += 16
                    has_verts = r.u32()
                    _has_norms = r.u32()
                    if has_verts and num_verts > 0:
                        verts = np.frombuffer(r.data, dtype="<f4", count=num_verts * 3, offset=r.pos).reshape(-1, 3).copy()
                        r.pos += num_verts * 12
                    else:
                        verts = np.zeros((0, 3), dtype=np.float32)
                    r.pos = g_st_end

                    # Material list (colors + alphas + texture names)
                    mat_colors: List[Tuple[int, int, int]] = []
                    mat_alphas: List[int] = []
                    mat_roles: List[int] = []
                    mat_texs: List[str] = []
                    if r.pos + 12 <= gend:
                        mt, _, mend = r.chunk()
                        if mt == _CHUNK_MATLIST:
                            _, _, mst_end = r.chunk()
                            mcount = r.u32()
                            r.pos = mst_end
                            for _ in range(mcount):
                                if r.pos + 12 > mend:
                                    break
                                m_t, _, m_end = r.chunk()
                                if m_t == _CHUNK_MATERIAL:
                                    _, _, ms_end = r.chunk()
                                    r.pos += 4  # flags
                                    cr, cg, cb, ca = struct.unpack_from("<BBBB", r.data, r.pos)
                                    r.pos += 4
                                    r.pos += 4  # unused
                                    is_textured = r.u32() if r.pos + 4 <= ms_end else 0
                                    role = 0
                                    if (cr, cg, cb) == (0x3C, 0xFF, 0x00):
                                        role = 1  # vehicle primary
                                    elif (cr, cg, cb) == (0xFF, 0x00, 0xAF):
                                        role = 2  # vehicle secondary
                                    mat_colors.append((cr, cg, cb))
                                    mat_alphas.append(ca)
                                    mat_roles.append(role)
                                    r.pos = ms_end

                                    tex_name = ""
                                    if is_textured:
                                        while r.pos + 12 <= m_end:
                                            sub_t, _, sub_end = r.chunk()
                                            if sub_t == _CHUNK_TEXTURE:
                                                # Inside Texture: Struct (4 bytes), String (diffuse), String (alpha)
                                                while r.pos + 12 <= sub_end:
                                                    tt, tlen, tend = r.chunk()
                                                    if tt == _CHUNK_STRING and not tex_name:
                                                        tex_name = (
                                                            r.data[r.pos : r.pos + tlen]
                                                            .split(b"\x00", 1)[0]
                                                            .decode("latin-1", errors="ignore")
                                                            .strip()
                                                            .lower()
                                                        )
                                                    r.pos = tend
                                                break
                                            r.pos = sub_end
                                    mat_texs.append(tex_name)
                                r.pos = m_end
                        r.pos = mend

                    r.pos = gend
                    geoms.append({
                        "verts": verts,
                        "uvs": uvs,
                        "tris": tris,
                        "mat_ids": mat_ids,
                        "mat_colors": mat_colors,
                        "mat_alphas": mat_alphas,
                        "mat_roles": mat_roles,
                        "mat_texs": mat_texs,
                    })

            elif ct == _CHUNK_ATOMIC:
                _, _, ast_end = r.chunk()
                frame_idx = r.u32()
                geom_idx = r.u32()
                atomics.append((frame_idx, geom_idx))
                r.pos = ast_end
            r.pos = cend
    except Exception:
        return None

    if not geoms:
        return None

    # Compute world transform for each frame
    world_mats: List[np.ndarray] = []
    for fr in frames:
        m = fr["mat"]
        p = fr["parent"]
        while 0 <= p < len(frames):
            m = frames[p]["mat"] @ m
            p = frames[p]["parent"]
        world_mats.append(m)

    all_verts: List[np.ndarray] = []
    all_uvs: List[np.ndarray] = []
    all_tris: List[np.ndarray] = []
    all_cols: List[np.ndarray] = []
    all_alphas: List[np.ndarray] = []
    all_roles: List[np.ndarray] = []
    all_tex_idx: List[np.ndarray] = []
    tex_names: List[str] = []
    tex_to_idx: Dict[str, int] = {}
    v_offset = 0

    def _append_geom(g: Dict[str, Any], wmat: Optional[np.ndarray]) -> None:
        nonlocal v_offset
        verts = g["verts"]
        uvs = g["uvs"]
        tris = g["tris"]
        if len(verts) == 0 or len(tris) == 0:
            return
        if len(uvs) != len(verts):
            uvs = np.zeros((len(verts), 2), dtype=np.float32)
        if wmat is not None:
            vh = np.concatenate([verts, np.ones((len(verts), 1), dtype=np.float32)], axis=1)
            verts = (vh @ wmat.T)[:, :3]

        mcols = g["mat_colors"] or [(200, 205, 215)]
        malphas = g.get("mat_alphas") or [255] * len(mcols)
        mroles = g["mat_roles"] or [0]
        mtexs = g["mat_texs"] or [""] * len(mcols)
        mids = np.clip(g["mat_ids"], 0, len(mcols) - 1)
        t_cols = np.array([mcols[m] for m in mids], dtype=np.float32)
        t_alphas = np.array([malphas[m] for m in mids], dtype=np.uint8)
        t_roles = np.array([mroles[m] for m in mids], dtype=np.int32)

        t_tidx = np.full(len(mids), -1, dtype=np.int32)
        for ti, midx in enumerate(mids):
            tn = mtexs[midx] if midx < len(mtexs) else ""
            if tn:
                if tn not in tex_to_idx:
                    tex_to_idx[tn] = len(tex_names)
                    tex_names.append(tn)
                t_tidx[ti] = tex_to_idx[tn]

        all_verts.append(verts)
        all_uvs.append(uvs)
        all_tris.append(tris + v_offset)
        all_cols.append(t_cols)
        all_alphas.append(t_alphas)
        all_roles.append(t_roles)
        all_tex_idx.append(t_tidx)
        v_offset += len(verts)

    pairs = atomics if atomics else [(0, gi) for gi in range(len(geoms))]
    # SA:MP 0.3.7 custom ped DFFs (e.g. #300 lapdna) attach the atomic to frame 0 (Identity) instead of the skeleton frame;
    # fall back to the 'Root' bone frame so all peds land in the same Y-up space.
    skin_root_idx = -1
    if kind == "s":
        for fi, fr in enumerate(frames):
            if fr["name"].strip().lower() == "root":
                skin_root_idx = fi
                break
    wheel_proto: Optional[Tuple[int, int]] = None  # (wheel_parent_frame_idx, geom_idx)
    for f_idx, g_idx in pairs:
        if g_idx >= len(geoms):
            continue
        fname = frames[f_idx]["name"].lower() if 0 <= f_idx < len(frames) else ""
        if any(bad in fname for bad in ("_dam", "_vlo", "extra", "ug_")):
            continue
        eff_fidx = skin_root_idx if (kind == "s" and f_idx == 0 and skin_root_idx > 0) else f_idx
        wmat = world_mats[eff_fidx] if (0 <= eff_fidx < len(world_mats)) else None
        _append_geom(geoms[g_idx], wmat)
        if kind == "v" and fname == "wheel" and wheel_proto is None and 0 <= f_idx < len(frames):
            wheel_proto = (frames[f_idx]["parent"], g_idx)

    # GTA:SA vehicle DFFs store 1 prototype `wheel` mesh attached to wheel_rf_dummy;
    # clone it onto the remaining wheel_*_dummy attachment points (mirroring left-side wheels 180 deg around Z).
    if kind == "v" and wheel_proto is not None:
        proto_parent, wg_idx = wheel_proto
        rot_z180 = np.diag([-1.0, -1.0, 1.0, 1.0]).astype(np.float32)
        for fi, fr in enumerate(frames):
            fn = fr["name"].lower()
            if fi == proto_parent or not (fn.startswith("wheel_") and fn.endswith("_dummy")):
                continue
            wmat = world_mats[fi]
            if "_l" in fn:
                wmat = wmat @ rot_z180
            _append_geom(geoms[wg_idx], wmat)

    if not all_verts:
        return None
    return {
        "verts": np.concatenate(all_verts, axis=0),
        "uvs": np.concatenate(all_uvs, axis=0),
        "tris": np.concatenate(all_tris, axis=0),
        "cols": np.concatenate(all_cols, axis=0),
        "alphas": np.concatenate(all_alphas, axis=0),
        "roles": np.concatenate(all_roles, axis=0),
        "tex_idx": np.concatenate(all_tex_idx, axis=0),
        "tex_names": tex_names,
    }


def _rot_matrix_xyz(rx_deg: float, ry_deg: float, rz_deg: float) -> np.ndarray:
    """Exact SA:MP 0.3.7-R5 POSTCONCAT X->Y->Z rotation (samp:0x100B5790): M = Rx @ Ry @ Rz
    (applies Rz first, then Ry, then Rx to column vectors).
    """
    rx, ry, rz = math.radians(rx_deg), math.radians(ry_deg), math.radians(rz_deg)
    cx, sx = math.cos(rx), math.sin(rx)
    cy, sy = math.cos(ry), math.sin(ry)
    cz, sz = math.cos(rz), math.sin(rz)
    Rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]], dtype=np.float32)
    Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]], dtype=np.float32)
    Rz = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]], dtype=np.float32)
    return Rx @ Ry @ Rz


def _get_parsed_mesh(model_id: int, allow_network: bool = False, gta_path: Optional[Path] = None) -> Optional[Dict[str, Any]]:
    if model_id in _PARSED_MESH_CACHE and _PARSED_MESH_CACHE[model_id] is not None:
        return _PARSED_MESH_CACHE[model_id]
    dff_path = fetch_dff(model_id, allow_network=allow_network, gta_path=gta_path)
    if dff_path is None:
        return None
    kind = load_catalog().get(model_id, ("", "", "o"))[2]
    parsed = _parse_dff_mesh(dff_path.read_bytes(), kind)
    if parsed is None:
        return None
    verts = parsed["verts"]
    if kind == "s":
        # After applying the atomic frame world_mat, all GTA:SA ped DFFs share a common Y-up frame
        # (X=shoulders, Y=height, Z=front). Convert to SA:MP Z-up facing +Y camera via Rz(180) @ Rx(+90).
        R_skin = np.array([[-1.0, 0.0, 0.0], [0.0, 0.0, 1.0], [0.0, 1.0, 0.0]], dtype=np.float32)
        verts = verts @ R_skin.T
    vmin = verts.min(axis=0)
    vmax = verts.max(axis=0)
    center = (vmin + vmax) * 0.5
    # Keep verts in local origin (0,0,0) space! SA:MP rotates around local origin, not bbox center (samp:0x1006C9B0/C3C0/C140).
    parsed["verts"] = verts
    parsed["center"] = center.astype(np.float32)
    parsed["size"] = (vmax - vmin).astype(np.float32)
    parsed["kind"] = kind
    _PARSED_MESH_CACHE[model_id] = parsed
    return parsed


def get_model_bounds(model_id: int, allow_network: bool = False, gta_path: Optional[Path] = None) -> Optional[Dict[str, Any]]:
    """Return bounding dimensions (x, y, z), triangle count, and recommended rot (vehicle/skin presets; thinnest axis for objects)."""
    mesh = _get_parsed_mesh(model_id, allow_network=allow_network, gta_path=gta_path)
    if mesh is None:
        return None
    sx, sy, sz = (float(mesh["size"][0]), float(mesh["size"][1]), float(mesh["size"][2]))
    kind = mesh["kind"]
    # Thinnest-axis rule is for flat/disc objects (wheels, signs, plates).
    # Vehicles & skins use canonical 3/4 / front presets; top-down along Z is (-90, 0, 0) (not +90 which shows the underside).
    dims = [("X", sx, (0.0, 0.0, 90.0)), ("Y", sy, (0.0, 0.0, 0.0)), ("Z", sz, (-90.0, 0.0, 0.0))]
    thinnest_axis, _, obj_rot = min(dims, key=lambda d: d[1])
    if kind == "v" or (400 <= model_id <= 611):
        best_rot = (-15.0, 0.0, -45.0)
    elif kind == "s" or (0 <= model_id <= 311):
        best_rot = (0.0, 0.0, -20.0)
    else:
        best_rot = obj_rot
    return {
        "size": (round(sx, 3), round(sy, 3), round(sz, 3)),
        "tris": int(len(mesh["tris"])),
        "textures": list(mesh["tex_names"]),
        "thinnest_axis": thinnest_axis,
        "recommended_rot": best_rot,
        "recommended_zoom": 1.0,
    }


def _load_model_textures(
    model_id: int,
    tex_names: List[str],
    kind: str,
    allow_network: bool,
    gta_path: Optional[Path],
) -> List[Optional[np.ndarray]]:
    """Resolve and load RGBA textures for all unique texture names in a model (parallel download when online)."""
    if not tex_names:
        _MISSING_TEXTURES[model_id] = []
        return []

    txd_name = resolve_txd_name(model_id, allow_network=allow_network, gta_path=gta_path)
    candidates: List[str] = []
    if txd_name:
        candidates.append(txd_name)
    # Vehicles & vehicle mods (wheels 1073-1098 etc.) share textures in vehicle.txd
    if kind == "v" or (400 <= model_id <= 611) or (1000 <= model_id <= 1193):
        if "vehicle" not in candidates:
            candidates.append("vehicle")
    # Fallback: try dff_name itself as TXD if primary TXD wasn't resolved
    if not candidates:
        ent = load_catalog().get(model_id)
        if ent:
            candidates.append(ent[0].lower())

    primary_txd = candidates[0] if candidates else "unknown"
    if allow_network and len(tex_names) >= 2:
        with ThreadPoolExecutor(max_workers=6) as pool:
            loaded = list(pool.map(lambda tn: fetch_texture_rgba(candidates, tn, allow_network=True), tex_names))
    else:
        loaded = [fetch_texture_rgba(candidates, tn, allow_network=allow_network) for tn in tex_names]

    missing: List[Tuple[str, str]] = [
        (primary_txd, tn) for tn, arr in zip(tex_names, loaded) if arr is None
    ]
    _MISSING_TEXTURES[model_id] = missing
    return loaded


def prefetch_model_assets(
    model_id: int,
    allow_network: bool = True,
    gta_path: Optional[Path] = None,
) -> Optional[Dict[str, Any]]:
    """Download/cache .dff + TXD + all PNG textures in parallel and return full model summary."""
    dff_path = fetch_dff(model_id, allow_network=allow_network, gta_path=gta_path)
    if dff_path is None:
        return None
    mesh = _get_parsed_mesh(model_id, allow_network=False, gta_path=gta_path)
    if mesh is None:
        return None
    tex_names = list(mesh["tex_names"])
    kind = mesh["kind"]
    loaded = _load_model_textures(model_id, tex_names, kind, allow_network=allow_network, gta_path=gta_path)
    txd = resolve_txd_name(model_id, allow_network=False, gta_path=gta_path) or "unknown"
    bounds = get_model_bounds(model_id, allow_network=False, gta_path=gta_path)
    return {
        "dff": dff_path,
        "txd": txd,
        "textures_total": len(tex_names),
        "textures_ok": sum(1 for a in loaded if a is not None),
        "missing": get_missing_textures(model_id),
        "bounds": bounds,
    }


def render_dff_preview(
    model_id: int,
    rot: Tuple[float, float, float],
    zoom: float = 1.0,
    veh_colors: Optional[Tuple[int, int]] = None,
    size: int = 256,
    allow_network: bool = False,
    gta_path: Optional[Path] = None,
) -> Optional[Image.Image]:
    """Render a .dff model at exact SA:MP SetPreviewRot(rx, ry, rz, zoom) with UV textures & Z-buffer."""
    key = (model_id, round(rot[0], 1), round(rot[1], 1), round(rot[2], 1), round(zoom, 2), veh_colors, size)
    if key in _RENDER_CACHE:
        return _RENDER_CACHE[key]

    mesh = _get_parsed_mesh(model_id, allow_network=allow_network, gta_path=gta_path)
    if mesh is None:
        return None

    verts = mesh["verts"]
    center = mesh["center"]
    uvs = mesh["uvs"]
    tris = mesh["tris"]
    cols = mesh["cols"]
    alphas = mesh["alphas"]
    roles = mesh["roles"]
    tex_idx = mesh["tex_idx"]
    tex_names = mesh["tex_names"]
    kind = mesh["kind"]

    tex_arrays = _load_model_textures(model_id, tex_names, kind, allow_network=allow_network, gta_path=gta_path)

    # True vertex bounding sphere radius (approximates CColModel::m_boundSphere.m_fRadius;
    # AABB diagonal ||size||*0.5 inflated round objects like burgers/wheels by 1.4x-1.6x).
    radius = max(float(np.max(np.linalg.norm(verts - center, axis=1))) if len(verts) else 0.05, 0.05)

    # Exact SA:MP 0.3.7-R5 POSTCONCAT X->Y->Z rotation around local origin (0,0,0) (samp:0x100B5790)
    R = _rot_matrix_xyz(rot[0], rot[1], rot[2])
    rv = verts @ R.T

    # Exact SA:MP 0.3.7-R5 camera (samp:0x1006BE40): RwCameraSetViewWindow(0.5, 0.5) => FOV = 2*atan(0.5) = 53.130102 deg
    # Exact branches (samp:0x1006C140 Ped, 0x1006C3C0 Vehicle+Weapon 321..373, 0x1006C9B0 Object):
    _BOAT_IDS = {430, 446, 452, 453, 454, 472, 473, 484, 493, 595}
    z_safe = max(0.05, zoom)
    if kind == "s" or (0 <= model_id <= 311):
        dist = 2.25 * z_safe
        tx_off, tz_off = 0.0, (0.15 if model_id == 162 else 0.05)
    elif model_id in _BOAT_IDS:
        # Boat (vehicle type 4) at samp:0x1006C3C0: fixed y = -(5.5 + 2.5*R) without zoom
        dist = 5.5 + 2.5 * radius
        tx_off, tz_off = 0.0, 0.0
    elif kind == "v" or (400 <= model_id <= 611) or (321 <= model_id <= 373):
        dist = (1.0 + 2.0 * radius) * z_safe
        tx_off, tz_off = 0.0, 0.0
    else:
        # Object branch (samp:0x1006C9B0): unrotated shift (-Cx, -dist, -Cz) applied AFTER rotation R
        dist = (0.1 + 2.25 * radius) * z_safe
        tx_off, tz_off = -float(center[0]), -float(center[2])
    dist = max(dist, 0.02)
    depth = dist - rv[:, 1]
    # tan(fov/2) = 0.5 => f = (size * 0.5) / 0.5 = size
    f = float(size)
    safe_depth = np.maximum(depth, 0.01)
    inv_z_all = 1.0 / safe_depth
    sx_all = (size * 0.5) - ((rv[:, 0] + tx_off) * inv_z_all) * f
    sy_all = (size * 0.5) - ((rv[:, 2] + tz_off) * inv_z_all) * f
    uz_all = uvs[:, 0] * inv_z_all
    vz_all = uvs[:, 1] * inv_z_all

    # Triangle geometry & normals
    i0_all, i1_all, i2_all = tris[:, 0], tris[:, 1], tris[:, 2]
    v0, v1, v2 = rv[i0_all], rv[i1_all], rv[i2_all]
    norms = np.cross(v1 - v0, v2 - v0)
    nlen = np.linalg.norm(norms, axis=1)

    x0s, y0s = sx_all[i0_all], sy_all[i0_all]
    x1s, y1s = sx_all[i1_all], sy_all[i1_all]
    x2s, y2s = sx_all[i2_all], sy_all[i2_all]
    areas = (x1s - x0s) * (y2s - y0s) - (y1s - y0s) * (x2s - x0s)

    bx0 = np.floor(np.minimum(np.minimum(x0s, x1s), x2s)).astype(np.int32)
    by0 = np.floor(np.minimum(np.minimum(y0s, y1s), y2s)).astype(np.int32)
    bx1 = np.ceil(np.maximum(np.maximum(x0s, x1s), x2s)).astype(np.int32)
    by1 = np.ceil(np.maximum(np.maximum(y0s, y1s), y2s)).astype(np.int32)

    valid = (
        (nlen > 1e-8)
        & (np.abs(areas) > 1e-4)
        & (depth[i0_all] > 0.02)
        & (depth[i1_all] > 0.02)
        & (depth[i2_all] > 0.02)
        & (bx1 >= 0)
        & (by1 >= 0)
        & (bx0 < size)
        & (by0 < size)
    )
    if not np.any(valid):
        return None

    v_idx = np.nonzero(valid)[0]
    norms_v = norms[v_idx] / nlen[v_idx, None]
    cols_v = cols[v_idx].copy()
    alphas_v = alphas[v_idx]
    roles_v = roles[v_idx]
    tidx_v = tex_idx[v_idx]

    # Vehicle colors
    c1 = VEH_PALETTE.get(veh_colors[0], (210, 215, 225)) if veh_colors else (210, 215, 225)
    c2 = VEH_PALETTE.get(veh_colors[1], (150, 160, 175)) if veh_colors else (150, 160, 175)
    if np.any(roles_v == 1):
        cols_v[roles_v == 1] = c1
    if np.any(roles_v == 2):
        cols_v[roles_v == 2] = c2

    # SA:MP Font 5 uses a single rwLIGHTAMBIENT (1,1,1,1) light (samp:0x100B1B00 -> gta:0x752110).
    # Keep pure ambient (1.0) on textured tris to match in-game brightness; soft shading on untextured fallback tris.
    sun = np.array([-0.6, 1.0, 0.8], dtype=np.float32)
    sun /= np.linalg.norm(sun)
    ndotl = np.abs(norms_v @ sun)
    shades_untex = np.clip(0.65 + 0.35 * ndotl, 0.5, 1.0)

    # Full Z-buffer + perspective-correct UV rasterizer (ALL triangles, zero decimation!)
    color_buf = np.zeros((size, size, 4), dtype=np.uint8)
    z_buf = np.full((size, size), np.inf, dtype=np.float32)
    gx_full = np.arange(size, dtype=np.float32) + 0.5
    gy_full = np.arange(size, dtype=np.float32) + 0.5

    bx0_v = np.clip(bx0[v_idx], 0, size - 1)
    by0_v = np.clip(by0[v_idx], 0, size - 1)
    bx1_v = np.clip(bx1[v_idx], 0, size - 1)
    by1_v = np.clip(by1[v_idx], 0, size - 1)
    areas_v = areas[v_idx]

    t_i0, t_i1, t_i2 = i0_all[v_idx], i1_all[v_idx], i2_all[v_idx]

    # Two-pass order: opaque triangles first (write z_buf), then semi-transparent glass (alpha-blend over interior without overwriting z_buf)
    opaque_order = np.nonzero(alphas_v >= 240)[0]
    trans_order = np.nonzero((alphas_v > 0) & (alphas_v < 240))[0]
    draw_order = np.concatenate([opaque_order, trans_order]) if len(trans_order) > 0 else opaque_order

    for k in draw_order:
        x0 = int(bx0_v[k])
        y0 = int(by0_v[k])
        x1 = int(bx1_v[k]) + 1
        y1 = int(by1_v[k]) + 1
        if x1 <= x0 or y1 <= y0:
            continue

        a0, a1, a2 = int(t_i0[k]), int(t_i1[k]), int(t_i2[k])
        px0, py0 = float(sx_all[a0]), float(sy_all[a0])
        px1, py1 = float(sx_all[a1]), float(sy_all[a1])
        px2, py2 = float(sx_all[a2]), float(sy_all[a2])
        area = float(areas_v[k])

        gx = gx_full[x0:x1][None, :]
        gy = gy_full[y0:y1][:, None]

        # Edge functions (barycentric unnormalized)
        w0 = (px2 - px1) * (gy - py1) - (py2 - py1) * (gx - px1)
        w1 = (px0 - px2) * (gy - py2) - (py0 - py2) * (gx - px2)
        w2 = (px1 - px0) * (gy - py0) - (py1 - py0) * (gx - px0)

        if area > 0.0:
            inside = (w0 >= 0.0) & (w1 >= 0.0) & (w2 >= 0.0)
        else:
            inside = (w0 <= 0.0) & (w1 <= 0.0) & (w2 <= 0.0)
        if not np.any(inside):
            continue

        inv_a = 1.0 / area
        l0 = w0 * inv_a
        l1 = w1 * inv_a
        l2 = 1.0 - l0 - l1

        iz = l0 * inv_z_all[a0] + l1 * inv_z_all[a1] + l2 * inv_z_all[a2]
        z = 1.0 / np.maximum(iz, 1e-6)

        z_sub = z_buf[y0:y1, x0:x1]
        zmask = inside & (z < z_sub)
        if not np.any(zmask):
            continue

        sh_untex = float(shades_untex[k])
        mat_a = int(alphas_v[k])
        is_glass = mat_a < 240
        cr_m, cg_m, cb_m = float(cols_v[k, 0]), float(cols_v[k, 1]), float(cols_v[k, 2])
        ti = int(tidx_v[k])
        tex_arr = tex_arrays[ti] if (0 <= ti < len(tex_arrays)) else None

        c_sub = color_buf[y0:y1, x0:x1]
        if tex_arr is not None:
            th, tw = tex_arr.shape[0], tex_arr.shape[1]
            zm = z[zmask]
            u = (l0[zmask] * uz_all[a0] + l1[zmask] * uz_all[a1] + l2[zmask] * uz_all[a2]) * zm
            v = (l0[zmask] * vz_all[a0] + l1[zmask] * vz_all[a1] + l2[zmask] * vz_all[a2]) * zm
            tx = np.floor(u * tw).astype(np.int32) % tw
            ty = np.floor(v * th).astype(np.int32) % th
            samp = tex_arr[ty, tx]
            opaque = samp[:, 3] >= (16 if is_glass else 64)
            if not np.any(opaque):
                continue
            ys, xs = np.nonzero(zmask)
            ys, xs = ys[opaque], xs[opaque]
            samp_o = samp[opaque].astype(np.float32)
            mr = cr_m / 255.0
            mg = cg_m / 255.0
            mb = cb_m / 255.0
            sr = np.clip(samp_o[:, 0] * mr, 0, 255)
            sg = np.clip(samp_o[:, 1] * mg, 0, 255)
            sb = np.clip(samp_o[:, 2] * mb, 0, 255)
            if is_glass:
                sa = np.clip((samp_o[:, 3] / 255.0) * (mat_a / 255.0), 0.12, 0.72)
                dst = c_sub[ys, xs].astype(np.float32)
                dst_a = dst[:, 3] / 255.0
                out_a = sa + dst_a * (1.0 - sa)
                c_sub[ys, xs, 0] = np.clip(sr * sa + dst[:, 0] * (1.0 - sa), 0, 255).astype(np.uint8)
                c_sub[ys, xs, 1] = np.clip(sg * sa + dst[:, 1] * (1.0 - sa), 0, 255).astype(np.uint8)
                c_sub[ys, xs, 2] = np.clip(sb * sa + dst[:, 2] * (1.0 - sa), 0, 255).astype(np.uint8)
                c_sub[ys, xs, 3] = np.clip(out_a * 255.0, 0, 255).astype(np.uint8)
            else:
                c_sub[ys, xs, 0] = sr.astype(np.uint8)
                c_sub[ys, xs, 1] = sg.astype(np.uint8)
                c_sub[ys, xs, 2] = sb.astype(np.uint8)
                c_sub[ys, xs, 3] = 255
                z_sub[ys, xs] = zm[opaque]
        else:
            sr_f = min(255.0, cr_m * sh_untex)
            sg_f = min(255.0, cg_m * sh_untex)
            sb_f = min(255.0, cb_m * sh_untex)
            if is_glass:
                sa = max(0.15, min(0.70, mat_a / 255.0))
                ys, xs = np.nonzero(zmask)
                dst = c_sub[ys, xs].astype(np.float32)
                dst_a = dst[:, 3] / 255.0
                out_a = sa + dst_a * (1.0 - sa)
                c_sub[ys, xs, 0] = np.clip(sr_f * sa + dst[:, 0] * (1.0 - sa), 0, 255).astype(np.uint8)
                c_sub[ys, xs, 1] = np.clip(sg_f * sa + dst[:, 1] * (1.0 - sa), 0, 255).astype(np.uint8)
                c_sub[ys, xs, 2] = np.clip(sb_f * sa + dst[:, 2] * (1.0 - sa), 0, 255).astype(np.uint8)
                c_sub[ys, xs, 3] = np.clip(out_a * 255.0, 0, 255).astype(np.uint8)
            else:
                c_sub[zmask, 0] = int(sr_f)
                c_sub[zmask, 1] = int(sg_f)
                c_sub[zmask, 2] = int(sb_f)
                c_sub[zmask, 3] = 255
                z_sub[zmask] = z[zmask]

    img = Image.fromarray(color_buf, mode="RGBA")
    if len(_RENDER_CACHE) > 128:
        _RENDER_CACHE.clear()
    _RENDER_CACHE[key] = img
    return img


def measure_rt_margins(
    model_id: int,
    rot: Tuple[float, float, float],
    zoom: float = 1.0,
    veh_colors: Optional[Tuple[int, int]] = None,
    size: int = 256,
    allow_network: bool = False,
) -> Optional[Dict[str, int]]:
    """Return pixel margins (left, right, top, bottom, min) from non-transparent model pixels to the 256x256 Font 5 RT edges."""
    img = render_dff_preview(model_id, rot, zoom=zoom, veh_colors=veh_colors, size=size, allow_network=allow_network)
    if img is None:
        return None
    alpha = np.asarray(img, dtype=np.uint8)[:, :, 3]
    ys, xs = np.nonzero(alpha > 0)
    if len(xs) == 0:
        return None
    l_pad = int(xs.min())
    r_pad = int((size - 1) - xs.max())
    t_pad = int(ys.min())
    b_pad = int((size - 1) - ys.max())
    return {
        "left": l_pad,
        "right": r_pad,
        "top": t_pad,
        "bottom": b_pad,
        "min": min(l_pad, r_pad, t_pad, b_pad),
    }
