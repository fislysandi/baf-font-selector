from __future__ import annotations

from typing import Any


def _get_type_index(available_types: tuple[str, ...], current_type: str) -> int:
    try:
        return available_types.index(current_type)
    except ValueError:
        return 0


def _wrap_family_index(current_index: int, family_count: int, previous: bool) -> int:
    if family_count <= 0:
        return 0
    step = -1 if previous else 1
    return (current_index + step) % family_count


def compute_switch_step(
    current_family_index: int,
    family_count: int,
    current_type: str,
    available_types: tuple[str, ...],
    previous: bool,
) -> dict[str, Any]:
    if not available_types:
        return {
            "family_index": current_family_index,
            "type_name": None,
            "pick_last_from_new_family": False,
        }

    type_index = _get_type_index(available_types, current_type)
    at_start = type_index == 0
    at_end = type_index >= len(available_types) - 1

    if not previous and at_end:
        return {
            "family_index": _wrap_family_index(
                current_family_index, family_count, False
            ),
            "type_name": None,
            "pick_last_from_new_family": False,
        }

    if previous and at_start:
        return {
            "family_index": _wrap_family_index(
                current_family_index, family_count, True
            ),
            "type_name": None,
            "pick_last_from_new_family": True,
        }

    next_index = type_index - 1 if previous else type_index + 1
    return {
        "family_index": current_family_index,
        "type_name": available_types[next_index],
        "pick_last_from_new_family": False,
    }
