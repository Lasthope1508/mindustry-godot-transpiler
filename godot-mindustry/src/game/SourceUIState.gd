extends RefCounted
class_name SourceUIState

# UI.getDependencies() (N2628, UI.java:152-153):
#     public Seq<AssetDescriptor> getDependencies(){
#         return Seq.with(new AssetDescriptor<>(Control.class), new AssetDescriptor<>("outline", Font.class), new AssetDescriptor<>("default", Font.class), new AssetDescriptor<>(Mods.class));
#     }
# A constant descriptor list: the UI's load
# dependencies. Descriptors travel as
# precomputed Strings -- "name" for a class
# descriptor, "name:Type" for a named typed
# descriptor -- verbatim from the Java body.
# Zero-param constant. Before getIcon (278)
# in Java order.
static func source_ui_get_dependencies_state() -> Dictionary:
	return {"dependencies": ["Control", "outline:Font", "default:Font", "Mods"]}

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

# UI.hasAnnouncement() (N2628, UI.java:616-617):
#     public boolean hasAnnouncement(){
#         return lastAnnouncement != null && lastAnnouncement.parent != null;
#     }
# Two precomputed bools: the last
# announcement exists, and it is attached
# to the scene graph (has a parent). The
# scene-graph state itself is not modelled.
# After getIcon(String, String) (283) in
# Java order.
static func source_ui_has_announcement_state(announcement_present: bool, has_parent: bool) -> Dictionary:
	return {"has_announcement": announcement_present and has_parent}
