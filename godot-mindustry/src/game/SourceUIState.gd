extends RefCounted
class_name SourceUIState

# UI.getIcon(String) (N2613, UI.java:278-279):
#     public TextureRegionDrawable getIcon(String name){
#         if(Icon.icons.containsKey(name)) return Icon.icons.get(name);
#         return Core.atlas.getDrawable("error");
#     }
# Drawables travel as names: the frame carries
# the Icon.icons membership test, the icon
# drawable name and the atlas error drawable
# name, all precomputed. First function in
# this file.
static func source_ui_get_icon_state(name: String, icon_present: bool, icon: String, atlas_drawable: String) -> Dictionary:
	return {"icon": icon if icon_present else atlas_drawable}

# UI.getIcon(String, String) (N2613, UI.java:283-284):
#     public TextureRegionDrawable getIcon(String name, String def){
#         if(Icon.icons.containsKey(name)) return Icon.icons.get(name);
#         return getIcon(def);
#     }
# This overload does NOT fall back to the
# atlas drawable directly -- it recurses into
# getIcon(def), whose result the frame carries
# precomputed. After getIcon(String) in Java
# order.
static func source_ui_get_icon_string_state(name: String, def: String, icon_present: bool, icon: String, fallback_icon: String) -> Dictionary:
	return {"icon": icon if icon_present else fallback_icon}
