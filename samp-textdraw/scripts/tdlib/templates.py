"""Working starter blueprints for `td.py new --skeleton <name>` (guaranteed 0 errors out of the box).
Respects all director traits: skeleton, theme, silhouette, indicator, accent_position, density.
"""

from typing import Any, Dict


def _make_indicator(indicator: str, ind_id: str = "bar") -> Dict[str, Any]:
    if indicator == "segmented_bar":
        return {
            "use": "segmented_bar",
            "id": ind_id,
            "scope": "player",
            "segments": 10,
            "gap": 2.0,
            "value": 0.65,
            "active_color": "$accent",
            "inactive_color": "$track",
            "h": 10,
        }
    if indicator == "radial_arc":
        return {
            "use": "radial_arc",
            "id": ind_id,
            "scope": "player",
            "segments": 12,
            "dot_size": 6.5,
            "value": 0.65,
            "start_deg": -210,
            "end_deg": 30,
            "active_color": "$accent",
            "inactive_color": "$track",
            "h": 64,
        }
    return {
        "use": "progress_bar",
        "id": ind_id,
        "scope": "player",
        "value": 0.65,
        "fill_color": "$accent",
        "h": 8,
    }


def make_starter_screen(
    name: str,
    skeleton: str,
    theme: str,
    silhouette: str,
    seed: int,
    indicator: str = "progress_bar",
    accent_position: str = "top_bar",
    density: str = "balanced",
) -> Dict[str, Any]:
    prefix = "".join(c for c in name.upper() if c.isalnum())[:6] or "UI"
    gap_tok = "$sm" if density == "compact" else ("$lg" if density == "spacious" else "$md")
    pad_tok = "$sm" if density == "compact" else ("$lg" if density == "spacious" else "$md")

    # Never allow capsule as a tall window frame
    safe_silhouette = "rounded_panel" if silhouette == "capsule" else silhouette

    base: Dict[str, Any] = {
        "screen": name,
        "prefix": prefix,
        "theme": theme,
        "skeleton": skeleton,
        "silhouette": safe_silhouette,
        "accent_position": accent_position,
        "density": density,
        "seed": seed,
        "encoding": "sanltd",
    }

    if skeleton == "dock":
        base["slots"] = {
            "header": {
                "use": "hstack",
                "gap": gap_tok,
                "children": [
                    {"use": "text", "id": "title", "text": "ЗАГОЛОВОК", "text_style": "title", "color": "$text", "flex": 2},
                    {"use": "text", "id": "meta", "scope": "player", "text": "~g~$0", "text_style": "subtitle", "alignment": 3, "flex": 1},
                ],
            },
            "main": {
                "use": "card_row",
                "id": "items",
                "gap": gap_tok,
                "items": [
                    {"title": "ПУНКТ 1", "price": "$100", "action": "item_1"},
                    {"title": "ПУНКТ 2", "price": "$250", "action": "item_2"},
                    {"title": "ПУНКТ 3", "price": "$500", "action": "item_3"},
                ],
            },
            "action": {
                "use": "vstack",
                "gap": "$sm",
                "children": [
                    {"use": "button", "id": "ok", "style": "accent", "label": "ВЫБРАТЬ", "action": "confirm", "h": 38},
                    {"use": "button", "id": "close", "style": "surface", "label": "ЗАКРЫТЬ", "action": "close", "h": 38},
                ],
            },
        }
    elif skeleton == "side_drawer":
        base["slots"] = {
            "header": {"use": "text", "id": "title", "text": "ПАНЕЛЬ", "text_style": "title", "color": "$text"},
            "main": {
                "use": "vstack",
                "gap": gap_tok,
                "children": [
                    {"use": "text", "id": "info", "scope": "player", "text": "Статус: готов", "text_style": "body", "color": "$text", "h": 18},
                    _make_indicator(indicator, "bar"),
                ],
            },
            "action": {
                "use": "hstack",
                "gap": "$sm",
                "children": [
                    {"use": "button", "id": "ok", "style": "accent", "label": "ПРИНЯТЬ", "action": "confirm"},
                    {"use": "button", "id": "close", "style": "surface", "label": "ВЫХОД", "action": "close"},
                ],
            },
        }
    elif skeleton == "radial":
        base["frame"] = False
        base["slots"] = {
            "center": {
                "use": "radial_arc",
                "id": "gauge",
                "scope": "player",
                "segments": 14,
                "dot_size": 7.5,
                "value": 0.65,
                "start_deg": -210,
                "end_deg": 30,
                "active_color": "$accent",
                "inactive_color": "$track",
            },
            "top": {"use": "button", "id": "btn_t", "style": "accent", "label": "ДЕЙСТВИЕ 1", "action": "act_1"},
            "right": {"use": "button", "id": "btn_r", "style": "surface", "label": "ДЕЙСТВИЕ 2", "action": "act_2"},
            "bottom": {"use": "button", "id": "btn_b", "style": "danger", "label": "ЗАКРЫТЬ", "action": "close"},
            "left": {"use": "button", "id": "btn_l", "style": "surface", "label": "ДЕЙСТВИЕ 3", "action": "act_3"},
        }
    elif skeleton == "islands":
        base["layer"] = "hud"
        base["frame"] = False
        ind_a = _make_indicator("segmented_bar" if indicator == "segmented_bar" else "progress_bar", "bar_a")
        ind_b = _make_indicator("segmented_bar" if indicator == "segmented_bar" else "progress_bar", "bar_b")
        base["slots"] = {
            "bottom_right": {
                "use": "vstack",
                "bg_style": "$surface",
                "padding": pad_tok,
                "gap": "$sm",
                "children": [
                    {"use": "text", "id": "lbl_a", "text": "ПОКАЗАТЕЛЬ 1", "text_style": "caption", "color": "$text_muted", "h": 11},
                    ind_a,
                    {"use": "text", "id": "lbl_b", "text": "ПОКАЗАТЕЛЬ 2", "text_style": "caption", "color": "$text_muted", "h": 11},
                    ind_b,
                ],
            }
        }
    else:  # modal
        base["skeleton"] = "modal"
        base["slots"] = {
            "header": {"use": "text", "id": "title", "text": "ОКНО СИСТЕМЫ", "text_style": "title", "color": "$text"},
            "main": {
                "use": "vstack",
                "gap": gap_tok,
                "children": [
                    {"use": "text", "id": "desc", "scope": "player", "text": "Описание действия", "text_style": "body", "color": "$text", "h": 18},
                    _make_indicator(indicator, "bar"),
                ],
            },
            "action": {
                "use": "hstack",
                "gap": gap_tok,
                "children": [
                    {"use": "button", "id": "ok", "style": "accent", "label": "ПОДТВЕРДИТЬ", "action": "confirm"},
                    {"use": "button", "id": "close", "style": "surface", "label": "ОТМЕНА", "action": "close"},
                ],
            },
        }
    return base
