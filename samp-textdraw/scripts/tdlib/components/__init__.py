"""Component registry: every component declares params, min_size, expansion -> PrimitiveTD[], and PawnMethodSpec[]."""

from typing import Any, Callable, Dict, List, Tuple

from ..geometry import PawnMethodSpec, PrimitiveTD

ExpanderFn = Callable[
    [Dict[str, Any], Dict[str, Any], int, int, float, Callable[[str], str]],
    Tuple[List[PrimitiveTD], List[PawnMethodSpec]],
]

REGISTRY: Dict[str, Dict[str, Any]] = {}


def register_component(name: str, min_w: float, min_h: float) -> Callable[[ExpanderFn], ExpanderFn]:
    def _wrap(fn: ExpanderFn) -> ExpanderFn:
        REGISTRY[name] = {"expand": fn, "min_size": (min_w, min_h)}
        return fn

    return _wrap


def expand_component(
    comp: Dict[str, Any],
    tokens: Dict[str, Any],
    screen_w: int,
    screen_h: int,
    ratio: float,
    next_name: Callable[[str], str],
) -> Tuple[List[PrimitiveTD], List[PawnMethodSpec]]:
    ctype = comp.get("use") or comp.get("type", "raw")
    entry = REGISTRY.get(ctype) or REGISTRY["raw"]
    return entry["expand"](comp, tokens, screen_w, screen_h, ratio, next_name)


# Import component modules so they self-register
from . import button, indicators, media, surfaces  # noqa: E402, F401
