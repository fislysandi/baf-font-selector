from __future__ import annotations

from typing import Any


FONT_TYPE_TO_ATTR = {
    "Regular": "font",
    "Bold": "font_bold",
    "Italic": "font_italic",
    "Bold Italic": "font_bold_italic",
}


def collect_font_datas(
    active_data: Any, selected_objects: tuple[Any, ...]
) -> list[Any]:
    datas = [active_data]
    seen = {id(active_data)}

    for obj in selected_objects:
        if getattr(obj, "type", None) != "FONT":
            continue

        obj_data = getattr(obj, "data", None)
        if obj_data is None:
            continue

        data_key = id(obj_data)
        if data_key in seen:
            continue

        seen.add(data_key)
        datas.append(obj_data)

    return datas


def find_family_index(family_names: tuple[str, ...], family_name: str) -> int:
    try:
        return family_names.index(family_name)
    except ValueError:
        return 0


def get_font_target_attr(font_type: str) -> str | None:
    return FONT_TYPE_TO_ATTR.get(font_type)
