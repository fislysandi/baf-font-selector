from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path


MODULE_PATH = (
    Path(__file__).resolve().parents[2] / "src" / "core" / "switch_font_model.py"
)
SPEC = spec_from_file_location("switch_font_model", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise ImportError(f"Unable to load module from {MODULE_PATH}")
MODULE = module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

compute_switch_step = MODULE.compute_switch_step


def test_compute_switch_step_moves_to_next_type():
    step = compute_switch_step(
        current_family_index=2,
        family_count=5,
        current_type="Regular",
        available_types=("Regular", "Bold", "Italic"),
        previous=False,
    )
    assert step == {
        "family_index": 2,
        "type_name": "Bold",
        "pick_last_from_new_family": False,
    }


def test_compute_switch_step_wraps_to_next_family_at_end():
    step = compute_switch_step(
        current_family_index=4,
        family_count=5,
        current_type="Italic",
        available_types=("Regular", "Bold", "Italic"),
        previous=False,
    )
    assert step == {
        "family_index": 0,
        "type_name": None,
        "pick_last_from_new_family": False,
    }


def test_compute_switch_step_picks_last_type_when_moving_previous_family():
    step = compute_switch_step(
        current_family_index=0,
        family_count=3,
        current_type="Regular",
        available_types=("Regular", "Italic"),
        previous=True,
    )
    assert step == {
        "family_index": 2,
        "type_name": None,
        "pick_last_from_new_family": True,
    }


def test_compute_switch_step_handles_unknown_current_type():
    step = compute_switch_step(
        current_family_index=1,
        family_count=3,
        current_type="Unknown",
        available_types=("Regular", "Bold"),
        previous=False,
    )
    assert step == {
        "family_index": 1,
        "type_name": "Bold",
        "pick_last_from_new_family": False,
    }
