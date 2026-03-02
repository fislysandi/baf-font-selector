from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path


MODULE_PATH = (
    Path(__file__).resolve().parents[2] / "src" / "core" / "load_fonts_model.py"
)
SPEC = spec_from_file_location("load_fonts_model", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise ImportError(f"Unable to load module from {MODULE_PATH}")
MODULE = module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

build_font_data = MODULE.build_font_data
has_multi_component_styles = MODULE.has_multi_component_styles
is_supported_font_extension = MODULE.is_supported_font_extension
should_refresh_families = MODULE.should_refresh_families


def test_is_supported_font_extension_accepts_common_formats_case_insensitive():
    assert is_supported_font_extension(".TTF") is True
    assert is_supported_font_extension(".otf") is True
    assert is_supported_font_extension(".woff") is False


def test_should_refresh_families_checks_force_and_size_change():
    existing = {"size": 100, "families": {"Inter": []}}
    assert should_refresh_families(None, 100) is True
    assert should_refresh_families(existing, 100) is False
    assert should_refresh_families(existing, 200) is True
    assert should_refresh_families(existing, 100, force_refresh=True) is True


def test_build_font_data_returns_expected_mapping():
    data = build_font_data("/fonts/inter.ttf", "Inter Regular", "Regular")
    assert data == {
        "filepath": "/fonts/inter.ttf",
        "name": "Inter Regular",
        "type": "Regular",
    }


def test_has_multi_component_styles_requires_regular_and_variant():
    assert has_multi_component_styles({"Regular", "Bold"}) is True
    assert has_multi_component_styles({"Bold", "Italic"}) is False
    assert has_multi_component_styles({"Regular"}) is False
