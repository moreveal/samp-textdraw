"""Seeded Design Director: generates diverse screen plans & enforces 4-trait anti-repetition via history.json."""

import hashlib
import json
import random
from pathlib import Path
from typing import Any, Dict, List, Optional

from .geometry import SKILL_ROOT

DEFAULT_HISTORY = SKILL_ROOT / "cache" / "design_history.json"
THEMES_PATH = SKILL_ROOT / "data" / "tokens" / "themes.json"
SKELETONS_DIR = SKILL_ROOT / "data" / "skeletons"

# Window frames cannot use "capsule" (causes giant oval on tall frames); capsule is for low pills/badges only.
FRAME_SILHOUETTES = ["panel", "rounded_panel", "chamfered_panel", "corner_brackets"]
INDICATORS = ["progress_bar", "radial_arc", "segmented_bar"]
ACCENT_POSITIONS = ["top_bar", "left_strip", "corner_brackets", "badge_pill"]
DENSITIES = ["compact", "balanced", "spacious"]


def list_skeletons() -> List[str]:
    """Discover available skeletons dynamically from data/skeletons/*.json."""
    if SKELETONS_DIR.exists():
        names = sorted(p.stem for p in SKELETONS_DIR.glob("*.json"))
        if names:
            return names
    return ["modal"]


def list_themes() -> List[str]:
    """Discover available themes dynamically from data/tokens/themes.json."""
    if THEMES_PATH.exists():
        try:
            data = json.loads(THEMES_PATH.read_text(encoding="utf-8"))
            if isinstance(data, dict) and data:
                return list(data.keys())
        except Exception:
            pass
    return ["cobalt_noir"]


def _load_history(history_path: Path) -> List[Dict[str, Any]]:
    if not history_path.exists():
        return []
    try:
        data = json.loads(history_path.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except Exception:
        return []


def _matches_recent(passport: Dict[str, str], history: List[Dict[str, Any]], window: int = 4) -> bool:
    """Reject if >= 3 of 4 traits match any of the last `window` screens."""
    keys = ("skeleton", "silhouette", "indicator", "accent_position")
    for prev in history[-window:]:
        score = sum(1 for k in keys if prev.get(k) == passport.get(k))
        if score >= 3:
            return True
    return False


def generate_plan(
    seed: Optional[int] = None,
    theme: Optional[str] = None,
    skeleton: Optional[str] = None,
    history_path: Path = DEFAULT_HISTORY,
    record: bool = False,
) -> Dict[str, Any]:
    history = _load_history(history_path)
    base_seed = seed if seed is not None else random.randint(1000, 999999)

    themes = list_themes()
    skeletons = list_skeletons()
    chosen: Dict[str, Any] = {}
    for attempt in range(32):
        h = hashlib.sha256(f"{base_seed}:{attempt}".encode("utf-8")).digest()
        rng = random.Random(int.from_bytes(h[:8], "big"))
        cand = {
            "seed": base_seed,
            "attempt": attempt,
            "theme": theme or rng.choice(themes),
            "skeleton": skeleton or rng.choice(skeletons),
            "silhouette": rng.choice(FRAME_SILHOUETTES),
            "indicator": rng.choice(INDICATORS),
            "accent_position": rng.choice(ACCENT_POSITIONS),
            "density": rng.choice(DENSITIES),
        }
        if not _matches_recent(cand, history):
            chosen = cand
            break
    if not chosen:
        chosen = cand  # fallback after 32 attempts

    if record:
        history_path.parent.mkdir(parents=True, exist_ok=True)
        history.append({
            "seed": chosen["seed"],
            "theme": chosen["theme"],
            "skeleton": chosen["skeleton"],
            "silhouette": chosen["silhouette"],
            "indicator": chosen["indicator"],
            "accent_position": chosen["accent_position"],
        })
        history_path.write_text(json.dumps(history[-24:], indent=2, ensure_ascii=False), encoding="utf-8")

    return chosen
