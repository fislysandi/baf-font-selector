from __future__ import annotations

from typing import Any


DEFAULT_FONT_FORMATS = (".otf", ".ttf", ".ttc", ".otc")
MULTI_COMPONENT_TYPES = frozenset(("Bold", "Italic", "Bold Italic"))


def is_supported_font_extension(
    extension: str,
    font_formats: tuple[str, ...] = DEFAULT_FONT_FORMATS,
) -> bool:
    return extension.lower() in set(font_formats)


def should_refresh_families(
    existing_data: dict[str, Any] | None,
    current_size: int,
    force_refresh: bool = False,
) -> bool:
    if force_refresh:
        return True
    if existing_data is None:
        return True
    return existing_data.get("size") != current_size


def build_font_data(filepath: str, name: str, font_type: str) -> dict[str, str]:
    return {
        "filepath": filepath,
        "name": name,
        "type": font_type,
    }


def has_multi_component_styles(font_types: set[str]) -> bool:
    return "Regular" in font_types and bool(font_types & MULTI_COMPONENT_TYPES)
