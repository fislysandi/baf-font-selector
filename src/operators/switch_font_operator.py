import bpy

from ..core.switch_font_model import compute_switch_step
from ..preferences.addon_preferences import get_addon_preferences


def get_enum_values(object, identifier):
    # Hacky way
    try:
        setattr(object, identifier, "")
    except Exception as e:
        return str(e).split("'")[1::2]

    return []


class FONTSELECTOR_OT_switch_font(bpy.types.Operator):
    """Switch to next/previous font, even in the same family)"""

    bl_idname = "fontselector.switch_font"
    bl_label = "Switch Font"
    bl_options = {"INTERNAL", "UNDO"}

    previous: bpy.props.BoolProperty()

    @classmethod
    def poll(cls, context):
        if context.area.type == "SEQUENCE_EDITOR":
            return context.active_strip
        else:
            return context.active_object

    def execute(self, context):

        debug = get_addon_preferences().debug

        families = context.window_manager.fontselector_properties.font_families

        # 3D Object or Video strip
        if context.area.type == "SEQUENCE_EDITOR":
            active_object_props = context.active_strip.fontselector_object_properties
        else:
            active_object_props = (
                context.active_object.data.fontselector_object_properties
            )

        current_type = active_object_props.family_types
        available_types = tuple(get_enum_values(active_object_props, "family_types"))

        switch_step = compute_switch_step(
            current_family_index=active_object_props.family_index,
            family_count=len(families),
            current_type=current_type,
            available_types=available_types,
            previous=self.previous,
        )

        active_object_props.family_index = switch_step["family_index"]

        type_name = switch_step["type_name"]
        if type_name:
            active_object_props.family_types = type_name

        if switch_step["pick_last_from_new_family"]:
            new_available_types = get_enum_values(active_object_props, "family_types")
            if new_available_types:
                active_object_props.family_types = new_available_types[-1]

        if debug:
            print("FONT SELECTOR --- Font switched")

        return {"FINISHED"}


### REGISTER ---
def register():
    bpy.utils.register_class(FONTSELECTOR_OT_switch_font)


def unregister():
    if hasattr(FONTSELECTOR_OT_switch_font, "bl_rna"):
        bpy.utils.unregister_class(FONTSELECTOR_OT_switch_font)
