"""Semantic design token loader & resolver ($surface, $accent, $md, text styles)."""

import json
from pathlib import Path
from typing import Any, Dict, Optional

from .geometry import SKILL_ROOT

BASE_TOKENS_PATH = SKILL_ROOT / "data" / "tokens" / "base.json"
THEMES_PATH = SKILL_ROOT / "data" / "tokens" / "themes.json"


def _deep_merge(base: Dict[str, Any], over: Dict[str, Any]) -> Dict[str, Any]:
    out = dict(base)
    for k, v in over.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _deep_merge(out[k], v)
        else:
            out[k] = v
    return out


def load_tokens(theme: Optional[str] = None, theme_file: Optional[Path] = None) -> Dict[str, Any]:
    tokens = json.loads(BASE_TOKENS_PATH.read_text(encoding="utf-8"))
    if theme:
        themes = json.loads(THEMES_PATH.read_text(encoding="utf-8"))
        if theme in themes:
            tokens = _deep_merge(tokens, themes[theme])
    if theme_file and theme_file.exists():
        custom = json.loads(theme_file.read_text(encoding="utf-8"))
        tokens = _deep_merge(tokens, custom)
    return tokens


def resolve_color_token(val: Any, tokens: Dict[str, Any], default_key: str = "text") -> Any:
    if val is None:
        return tokens["color"].get(default_key, "#FFFFFFFF")
    if isinstance(val, str):
        s = val.strip()
        if s.startswith("$"):
            return tokens["color"].get(s[1:], "#FFFFFFFF")
        if s in tokens["color"]:
            return tokens["color"][s]
    return val


def resolve_space_token(val: Any, tokens: Dict[str, Any], default: float = 8.0) -> float:
    if val is None:
        return default
    if isinstance(val, str):
        s = val.strip().lstrip("$")
        if s in tokens["space"]:
            return float(tokens["space"][s])
    return float(val)


def resolve_text_style(comp: Dict[str, Any], tokens: Dict[str, Any]) -> Dict[str, Any]:
    tstyle = comp.get("text_style")
    if tstyle and tstyle in tokens.get("text", {}):
        spec = tokens["text"][tstyle]
        out = dict(comp)
        out.setdefault("font", spec["font"])
        out.setdefault("letter_x", spec["size"][0])
        out.setdefault("letter_y", spec["size"][1])
        return out
    return comp
