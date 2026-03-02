import bpy

from .. import properties as pr
from ..core.load_font_family_model import (
    collect_font_datas,
    find_family_index,
    get_font_target_attr,
)
from ..preferences.addon_preferences import get_addon_preferences


class FONTSELECTOR_OT_load_font_family(bpy.types.Operator):
    """Load/Remove entire font family (Bold, Italic...)"""

    bl_idname = "fontselector.load_font_family"
    bl_label = "Load/Remove Font Family"
    bl_options = {"INTERNAL", "UNDO"}

    font_family_name: bpy.props.StringProperty()

    @classmethod
    def poll(cls, context):
        return bpy.context.active_object

    def execute(self, context):

        debug = get_addon_preferences().debug

        props = context.window_manager.fontselector_properties
        families = props.font_families

        family = families[self.font_family_name]

        datas_list = collect_font_datas(
            context.active_object.data,
            tuple(context.selected_objects),
        )
        family_idx = find_family_index(
            tuple(fam.name for fam in families),
            self.font_family_name,
        )

        # Prevent callback
        font_props = context.window_manager.fontselector_properties
        font_props.no_callback = True

        # Iterate through object datas
        for obj_data in datas_list:
            # Remove font type if needed
            if props.remove_existing_type_fonts:
                pr.clear_obj_type_fonts(obj_data)

            # Set fonts
            for font in family.fonts:
                target_attr = get_font_target_attr(font.name)
                if target_attr is None:
                    continue

                font_datablock = pr.get_font_datablock(font, debug)
                setattr(obj_data, target_attr, font_datablock)

                if font.name == "Regular":
                    obj_props = obj_data.fontselector_object_properties
                    obj_props.relink_family_name = family.name
                    obj_props.relink_type_name = "Regular"

            # Change family index
            obj_data.fontselector_object_properties.family_index = family_idx

        # Reset callbacks
        font_props.no_callback = False

        # Clear old fonts
        pr.clear_font_datas()

        self.report({"INFO"}, "Font family loaded")

        return {"FINISHED"}


### REGISTER ---
def register():
    bpy.utils.register_class(FONTSELECTOR_OT_load_font_family)


def unregister():
    if hasattr(FONTSELECTOR_OT_load_font_family, "bl_rna"):
        bpy.utils.unregister_class(FONTSELECTOR_OT_load_font_family)
