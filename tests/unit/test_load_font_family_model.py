from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path


MODULE_PATH = (
    Path(__file__).resolve().parents[2] / "src" / "core" / "load_font_family_model.py"
)
SPEC = spec_from_file_location("load_font_family_model", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise ImportError(f"Unable to load module from {MODULE_PATH}")
MODULE = module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

collect_font_datas = MODULE.collect_font_datas
find_family_index = MODULE.find_family_index
get_font_target_attr = MODULE.get_font_target_attr


class DummyObject:
    def __init__(self, obj_type: str, data: object):
        self.type = obj_type
        self.data = data


def test_collect_font_datas_keeps_active_and_deduplicates_selected():
    active_data = object()
    other_data = object()
    selected = (
        DummyObject("FONT", active_data),
        DummyObject("MESH", object()),
        DummyObject("FONT", other_data),
        DummyObject("FONT", other_data),
    )
    result = collect_font_datas(active_data, selected)
    assert result == [active_data, other_data]


def test_find_family_index_returns_zero_for_missing_family():
    family_names = ("Inter", "Roboto")
    assert find_family_index(family_names, "Roboto") == 1
    assert find_family_index(family_names, "Missing") == 0


def test_get_font_target_attr_returns_expected_attribute_names():
    assert get_font_target_attr("Regular") == "font"
    assert get_font_target_attr("Bold") == "font_bold"
    assert get_font_target_attr("Other") is None
