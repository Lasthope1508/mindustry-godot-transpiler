extends RefCounted
class_name SourceUIState


# UI.loadColors() (N2815, UI.java:98-104):
# entity descriptor -- the palette colors are
# precomputed inputs, put ops run in exact Java
# order and overwrite existing keys while other
# keys are kept; the highlight is a copy of the
# accent lerped toward white, so the accent
# input itself is never mutated. Frame
# confirmed by main thread at numbering
# 2026-12-16: entity/atlas descriptor.
static func source_ui_load_colors_state(colors: Dictionary, accent: Color, stat: Color, negative_stat: Color) -> Dictionary:
	var result: Dictionary = colors.duplicate()
	result["accent"] = accent
	result["unlaunched"] = Color.html("8982ed")
	result["highlight"] = accent.lerp(Color.WHITE, 0.3)
	result["stat"] = stat
	result["negstat"] = negative_stat
	return {"colors": result, "ops": [["colors_put", "accent"], ["colors_put", "unlaunched"], ["colors_put", "highlight"], ["colors_put", "stat"], ["colors_put", "negstat"]]}

# UI.loadSync() (N2943, UI.java:112-149):
# descriptor. Font markup flags run outline
# then default, the default font drops texture
# ownership, every loaded font switches to
# integer positions, a fresh scene is assigned
# and registered as input processor before
# the margins callee runs, then the texture,
# icon, style and content-icon loads run in
# exact order. Dialog show and hide actions,
# tooltip settings with a mobile offset that
# accumulates on a repeat run, the settings
# error handler and the click sound register
# as lambdas, and four cursors are created in
# order, each asking the cursor scale again.
# A throw at any stage keeps the earlier ops
# and skips the rest; registered lambdas can
# still fire afterwards. Between loadColors
# (98) and getDependencies (152) in Java
# order.
static func source_ui_load_sync_state(mobile: bool, font_count: int, outline_throws: bool, def_throws: bool, get_all_fonts_throws: bool, add_processor_throws: bool, insets: Variant, insets_throws: bool, edge_padding: int, scl_factor: float, settings_throws: bool, graphics_width: int, graphics_height: int, margins: Dictionary, load_throws_stage: Variant, tooltips_throws: bool, initial_offset_y: float, cursor_throws_at: Variant, invoke_text_provider: bool, tooltip_text: Variant, invoke_error_handler: bool, invoke_clicked: bool) -> Dictionary:
	var ops: Array = []
	var result := {"ops": ops, "mobile": mobile, "outline_markup_enabled": false, "def_markup_enabled": false, "def_owns_texture": null, "fonts_integer_positions": 0, "scene_assigned": false, "processor_added": false, "update_margins_called": false, "margins": margins.duplicate(), "custom_padding": null, "portrait": null, "loads_completed": [], "show_action": null, "hide_action": null, "tooltips_animations": null, "text_provider_registered": false, "offset_y": initial_offset_y, "error_handler_registered": false, "clicked_registered": false, "cursors": {}, "thrown_error": null, "thrown_stage": null, "callee_thrown_stage": null}
	ops.append(["fonts_outline_markup", true])
	if outline_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "fonts_outline"
		return _ui_load_sync_events(result, invoke_text_provider, tooltip_text, invoke_error_handler, invoke_clicked)
	result["outline_markup_enabled"] = true
	ops.append(["fonts_def_markup", true])
	if def_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "fonts_def"
		return _ui_load_sync_events(result, invoke_text_provider, tooltip_text, invoke_error_handler, invoke_clicked)
	result["def_markup_enabled"] = true
	ops.append(["fonts_def_owns_texture", false])
	result["def_owns_texture"] = false
	ops.append(["assets_get_all_fonts", "Font"])
	if get_all_fonts_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "assets_get_all_fonts"
		return _ui_load_sync_events(result, invoke_text_provider, tooltip_text, invoke_error_handler, invoke_clicked)
	ops.append(["fonts_set_use_integer_positions", true, font_count])
	result["fonts_integer_positions"] = font_count
	ops.append(["scene_create_assign"])
	result["scene_assigned"] = true
	ops.append(["input_add_processor", "scene"])
	if add_processor_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "input_add_processor"
		return _ui_load_sync_events(result, invoke_text_provider, tooltip_text, invoke_error_handler, invoke_clicked)
	result["processor_added"] = true
	ops.append(["update_margins"])
	result["update_margins_called"] = true
	var callee := source_ui_update_margins_state(insets, insets_throws, edge_padding, scl_factor, settings_throws, graphics_width, graphics_height, margins)
	result["margins"] = callee["margins"]
	result["custom_padding"] = callee["custom_padding"]
	result["portrait"] = callee["portrait"]
	if callee["thrown_error"] != null:
		result["thrown_error"] = callee["thrown_error"]
		result["thrown_stage"] = "update_margins"
		result["callee_thrown_stage"] = callee["thrown_stage"]
		return _ui_load_sync_events(result, invoke_text_provider, tooltip_text, invoke_error_handler, invoke_clicked)
	for load_name in ["tex_load", "icon_load", "styles_load", "tex_load_styles", "fonts_load_content_icons"]:
		ops.append([load_name])
		if load_throws_stage == load_name:
			result["thrown_error"] = "callee_throw"
			result["thrown_stage"] = load_name
			return _ui_load_sync_events(result, invoke_text_provider, tooltip_text, invoke_error_handler, invoke_clicked)
		result["loads_completed"].append(load_name)
	var show_action: Array = ["sequence", [["alpha", 0.0], ["fade_in", 0.1]]]
	ops.append(["dialog_set_show_action", show_action])
	result["show_action"] = show_action
	var hide_action: Array = ["sequence", [["fade_out", 0.1]]]
	ops.append(["dialog_set_hide_action", hide_action])
	result["hide_action"] = hide_action
	ops.append(["tooltips_animations", false])
	if tooltips_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "tooltips"
		return _ui_load_sync_events(result, invoke_text_provider, tooltip_text, invoke_error_handler, invoke_clicked)
	result["tooltips_animations"] = false
	ops.append(["tooltips_text_provider_register"])
	result["text_provider_registered"] = true
	if mobile:
		var added: float = PackedFloat32Array([60.0 * scl_factor])[0]
		result["offset_y"] = PackedFloat32Array([initial_offset_y + added])[0]
		ops.append(["tooltips_offset_y_add", added, result["offset_y"]])
	ops.append(["settings_set_error_handler"])
	result["error_handler_registered"] = true
	ops.append(["click_listener_clicked_register"])
	result["clicked_registered"] = true
	for cursor_name in ["drill", "unload", "target", "repair"]:
		ops.append(["fonts_cursor_scale", 1])
		ops.append(["graphics_new_cursor", cursor_name, 1])
		if cursor_throws_at == cursor_name:
			result["thrown_error"] = "callee_throw"
			result["thrown_stage"] = "graphics_new_cursor_" + cursor_name
			return _ui_load_sync_events(result, invoke_text_provider, tooltip_text, invoke_error_handler, invoke_clicked)
		result["cursors"][cursor_name] = 1
	return _ui_load_sync_events(result, invoke_text_provider, tooltip_text, invoke_error_handler, invoke_clicked)


static func _ui_load_sync_events(result: Dictionary, invoke_text_provider: bool, tooltip_text: Variant, invoke_error_handler: bool, invoke_clicked: bool) -> Dictionary:
	var ops: Array = result["ops"]
	if invoke_text_provider and result["text_provider_registered"]:
		ops.append(["tooltip_create", tooltip_text, "black8", 4.0])
	if invoke_error_handler and result["error_handler_registered"]:
		ops.append(["log_err"])
		ops.append(["app_post_show_error_message", "Failed to access local storage.\nSettings will not be saved."])
	if invoke_clicked and result["clicked_registered"]:
		ops.append(["sounds_ui_button_play"])
	return result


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

# UI.update() (N2942, UI.java:157-177):
# descriptor. The guard short-circuits: a
# disabled UI returns before the scene is even
# read, and a null scene returns before any
# counter, event or draw op. Otherwise the ui
# perf counter begins, the draw-begin trigger
# fires, the scene acts then draws, and only
# a mouse-left tap while a field holds focus
# reads the hover element, clearing keyboard
# focus unless the hover is a text field (a
# null hover clears too). The draw-end trigger
# and the counter end run last, with no
# finally: any throw before them skips both.
# Between getDependencies (152) and
# updateMargins (250) in Java order, leaving
# the init gap at 180.
static func source_ui_update_state(disable_ui: bool, scene_present: bool, ui_draw_begin_throws: bool, scene_act_throws: bool, scene_draw_throws: bool, key_tap: bool, has_field: bool, hover_kind: Variant, get_hover_throws: bool, set_keyboard_focus_throws: bool, ui_draw_end_throws: bool) -> Dictionary:
	var ops: Array = [["disable_ui_check", disable_ui]]
	var result := {"ops": ops, "disable_ui": disable_ui, "scene_present": scene_present, "scene_read": false, "returned_early": false, "perf_began": false, "ui_draw_begin_fired": false, "scene_act_called": false, "scene_draw_called": false, "key_tap_read": false, "key_tap": null, "has_field_read": false, "has_field": null, "hover_read": false, "hover_kind": null, "keyboard_focus_cleared": false, "ui_draw_end_fired": false, "perf_ended": false, "thrown_error": null, "thrown_stage": null}
	if disable_ui:
		result["returned_early"] = true
		return result
	result["scene_read"] = true
	ops.append(["scene_null_check", scene_present])
	if not scene_present:
		result["returned_early"] = true
		return result
	ops.append(["perf_counter_ui_begin"])
	result["perf_began"] = true
	ops.append(["events_fire", "uiDrawBegin"])
	result["ui_draw_begin_fired"] = true
	if ui_draw_begin_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "events_fire_ui_draw_begin"
		return result
	ops.append(["scene_act"])
	result["scene_act_called"] = true
	if scene_act_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "scene_act"
		return result
	ops.append(["scene_draw"])
	result["scene_draw_called"] = true
	if scene_draw_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "scene_draw"
		return result
	ops.append(["key_tap", "mouseLeft", key_tap])
	result["key_tap_read"] = true
	result["key_tap"] = key_tap
	if key_tap:
		ops.append(["scene_has_field", has_field])
		result["has_field_read"] = true
		result["has_field"] = has_field
		if has_field:
			ops.append(["scene_get_hover_element"])
			result["hover_read"] = true
			if get_hover_throws:
				result["thrown_error"] = "callee_throw"
				result["thrown_stage"] = "scene_get_hover_element"
				return result
			result["hover_kind"] = hover_kind
			if hover_kind != "text_field":
				ops.append(["scene_set_keyboard_focus", null])
				if set_keyboard_focus_throws:
					result["thrown_error"] = "callee_throw"
					result["thrown_stage"] = "scene_set_keyboard_focus"
					return result
				result["keyboard_focus_cleared"] = true
	ops.append(["events_fire", "uiDrawEnd"])
	result["ui_draw_end_fired"] = true
	if ui_draw_end_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "events_fire_ui_draw_end"
		return result
	ops.append(["perf_counter_ui_end"])
	result["perf_ended"] = true
	return result

# UI.init() (N2944, UI.java:180-247):
# construction descriptor. The three bundle
# unit strings resolve first, a missing key
# keeping the arc question-mark form, then
# the two groups, eight fragments, picker
# and twenty-seven dialogs construct in
# exact Java order and the follow-up menu
# map is replaced, discarding the old ids.
# Only then is the scene root read, so a
# missing scene throws after every
# construction. Both groups fill the parent,
# take children-only touch and register a
# visibility lambda, menu on isMenu and hud
# on isGame; the scene adds menu before
# hud. Builds run hud, menu, chat, minimap,
# list and console into the hud group, then
# loading and a fresh fade-in fragment into
# the root; hints is constructed but never
# built here. A throw at any stage keeps
# the earlier ops and stops the later ones;
# registered visibility lambdas can still
# fire after a later throw, unregistered
# ones never fire. Between update (157)
# and updateMargins (250) in Java order.
static func source_ui_init_state(bundle_values: Dictionary, bundle_throws_at: Variant, construction_throws_at: Variant, prior_follow_up_menu_ids: Array, scene_present: bool, group_config_throws_at: Variant, scene_add_throws_at: Variant, build_throws_at: Variant, invoke_visible: bool, is_menu: bool, is_game: bool) -> Dictionary:
	var ops: Array = []
	var constructed: Array = []
	var result := {"ops": ops, "billions": null, "millions": null, "thousands": null, "constructed": constructed, "follow_up_menus_overwritten": false, "follow_up_menu_ids": prior_follow_up_menu_ids.duplicate(), "scene_root_read": false, "menu_group": {}, "hud_group": {}, "scene_added": [], "builds": [], "hints_built": false, "menu_visible": null, "hud_visible": null, "thrown_error": null, "thrown_stage": null}
	for pair in [["billions", "unit.billions"], ["millions", "unit.millions"], ["thousands", "unit.thousands"]]:
		var value: Variant = bundle_values.get(pair[1], "???" + pair[1] + "???")
		ops.append(["bundle_get", pair[1], value])
		if bundle_throws_at == pair[1]:
			result["thrown_error"] = "callee_throw"
			result["thrown_stage"] = "bundle_get_" + pair[1].replace(".", "_")
			return result
		result[pair[0]] = value
	var constructions: Array = [["menuGroup", "WidgetGroup"], ["hudGroup", "WidgetGroup"], ["menufrag", "MenuFragment"], ["hudfrag", "HudFragment"], ["hints", "HintsFragment"], ["chatfrag", "ChatFragment"], ["minimapfrag", "MinimapFragment"], ["listfrag", "PlayerListFragment"], ["loadfrag", "LoadingFragment"], ["consolefrag", "ConsoleFragment"], ["picker", "ColorPicker"], ["effects", "EffectsDialog"], ["editor", "MapEditorDialog"], ["controls", "KeybindDialog"], ["restart", "GameOverDialog"], ["join", "JoinDialog"], ["discord", "DiscordDialog"], ["load", "LoadDialog"], ["custom", "CustomGameDialog"], ["language", "LanguageDialog"], ["database", "DatabaseDialog"], ["settings", "SettingsMenuDialog"], ["host", "HostDialog"], ["paused", "PausedDialog"], ["about", "AboutDialog"], ["bans", "BansDialog"], ["admins", "AdminsDialog"], ["traces", "TraceDialog"], ["maps", "EditorMapsDialog"], ["content", "ContentInfoDialog"], ["planet", "PlanetDialog"], ["research", "ResearchDialog"], ["mods", "ModsDialog"], ["schematics", "SchematicsDialog"], ["logic", "LogicDialog"], ["fullText", "FullTextDialog"], ["campaignComplete", "CampaignCompleteDialog"], ["campaignRules", "CampaignRulesDialog"], ["followUpMenus", "IntMap"]]
	for pair in constructions:
		ops.append(["construct", pair[0], pair[1]])
		if construction_throws_at == pair[0]:
			result["thrown_error"] = "callee_throw"
			result["thrown_stage"] = "construct_" + pair[0]
			return result
		constructed.append(pair[0])
		if pair[0] == "followUpMenus":
			result["follow_up_menus_overwritten"] = true
			result["follow_up_menu_ids"] = []
	ops.append(["scene_root"])
	result["scene_root_read"] = true
	if not scene_present:
		result["thrown_error"] = "NullPointerException"
		result["thrown_stage"] = "scene_root"
		return result
	for pair in [["menuGroup", "menu_group", "isMenu"], ["hudGroup", "hud_group", "isGame"]]:
		var group: Dictionary = result[pair[1]]
		ops.append(["group_set_fill_parent", pair[0], true])
		if group_config_throws_at == pair[0] + "_fill_parent":
			result["thrown_error"] = "callee_throw"
			result["thrown_stage"] = "group_config_" + pair[0] + "_fill_parent"
			return _ui_init_finish(result, invoke_visible, is_menu, is_game)
		group["fill_parent"] = true
		ops.append(["group_touchable", pair[0], "childrenOnly"])
		if group_config_throws_at == pair[0] + "_touchable":
			result["thrown_error"] = "callee_throw"
			result["thrown_stage"] = "group_config_" + pair[0] + "_touchable"
			return _ui_init_finish(result, invoke_visible, is_menu, is_game)
		group["touchable"] = "childrenOnly"
		ops.append(["group_visible_register", pair[0], pair[2]])
		if group_config_throws_at == pair[0] + "_visible":
			result["thrown_error"] = "callee_throw"
			result["thrown_stage"] = "group_config_" + pair[0] + "_visible"
			return _ui_init_finish(result, invoke_visible, is_menu, is_game)
		group["visible_lambda"] = pair[2]
	for name in ["menuGroup", "hudGroup"]:
		ops.append(["scene_add", name])
		if scene_add_throws_at == name:
			result["thrown_error"] = "callee_throw"
			result["thrown_stage"] = "scene_add_" + name
			return _ui_init_finish(result, invoke_visible, is_menu, is_game)
		result["scene_added"].append(name)
	for pair in [["hudfrag", "hudGroup"], ["menufrag", "menuGroup"], ["chatfrag", "hudGroup"], ["minimapfrag", "hudGroup"], ["listfrag", "hudGroup"], ["consolefrag", "hudGroup"], ["loadfrag", "root"], ["fadeIn", "root"]]:
		ops.append(["build", pair[0], pair[1]])
		if build_throws_at == pair[0]:
			result["thrown_error"] = "callee_throw"
			result["thrown_stage"] = "build_" + pair[0]
			return _ui_init_finish(result, invoke_visible, is_menu, is_game)
		result["builds"].append(pair)
	return _ui_init_finish(result, invoke_visible, is_menu, is_game)


static func _ui_init_finish(result: Dictionary, invoke_visible: bool, is_menu: bool, is_game: bool) -> Dictionary:
	if invoke_visible:
		if result["menu_group"].has("visible_lambda"):
			result["ops"].append(["visible_menu_lambda", is_menu])
			result["menu_visible"] = is_menu
		if result["hud_group"].has("visible_lambda"):
			result["ops"].append(["visible_hud_lambda", is_game])
			result["hud_visible"] = is_game
	return result

# UI.updateMargins() (N2913, UI.java:250-266):
# descriptor. Safe insets are read first, then
# the edge padding setting scaled and cast to
# int truncating toward zero, negative padding
# kept. The four scene margins are overwritten
# from the insets in left, right, top, bottom
# order, a short or null insets array leaving
# partial assignments before the throw, and
# only then is the padding added to top and
# bottom in strict portrait or to left and
# right otherwise, so a repeat call resets
# from the insets instead of accumulating.
# Between getDependencies (152) and getIcon
# (278) in Java order.
static func source_ui_update_margins_state(insets: Variant, insets_throws: bool, edge_padding: int, scl_factor: float, settings_throws: bool, width: int, height: int, margins: Dictionary) -> Dictionary:
	var ops: Array = [["get_safe_insets"]]
	var result_margins: Dictionary = margins.duplicate()
	var result := {"ops": ops, "margins": result_margins, "custom_padding": null, "portrait": null, "thrown_error": null, "thrown_stage": null, "insets_read": false, "settings_read": false}
	if insets_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "get_safe_insets"
		return result
	result["insets_read"] = true
	ops.append(["settings_get_int", "uiEdgePadding", 0])
	if settings_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "settings_get_int"
		return result
	result["settings_read"] = true
	ops.append(["scl", edge_padding])
	var scaled: float = PackedFloat32Array([float(edge_padding) * scl_factor])[0]
	var custom_padding: int = 0
	if is_nan(scaled):
		custom_padding = 0
	elif scaled >= 2147483648.0:
		custom_padding = 2147483647
	elif scaled < -2147483648.0:
		custom_padding = -2147483648
	else:
		custom_padding = int(scaled)
	result["custom_padding"] = custom_padding
	var keys: Array = ["left", "right", "top", "bottom"]
	for i in range(4):
		if insets == null:
			result["thrown_error"] = "NullPointerException"
			result["thrown_stage"] = "insets_index"
			return result
		if i >= insets.size():
			result["thrown_error"] = "ArrayIndexOutOfBoundsException"
			result["thrown_stage"] = "insets_index"
			return result
		result_margins[keys[i]] = insets[i]
		ops.append(["margin_assign", keys[i], insets[i]])
	ops.append(["get_height"])
	ops.append(["get_width"])
	var portrait: bool = height > width
	result["portrait"] = portrait
	var padded: Array = ["top", "bottom"] if portrait else ["left", "right"]
	for key in padded:
		result_margins[key] = result_margins[key] + custom_padding
		ops.append(["margin_add", key, custom_padding])
	return result

# UI.resize(int, int) (N2941, UI.java:268-276):
# descriptor over scene and event ops. A null
# scene returns at once: the margins callee,
# the scene resize and the event never run,
# whatever the other inputs say. Otherwise
# the margins callee runs first and its throw
# stops the rest with partial margins kept,
# then the scene resize takes width and
# height verbatim, then a fresh resize event
# fires; a throwing resize skips the event,
# a throwing listener still counts as fired.
# Between updateMargins (250) and getIcon
# (278) in Java order.
static func source_ui_resize_state(scene_present: bool, width: int, height: int, insets: Variant, insets_throws: bool, edge_padding: int, scl_factor: float, settings_throws: bool, graphics_width: int, graphics_height: int, margins: Dictionary, scene_resize_throws: bool, event_listener_throws: bool) -> Dictionary:
	var ops: Array = [["scene_null_check"]]
	var result := {"ops": ops, "scene_present": scene_present, "width": width, "height": height, "returned_early": false, "update_margins_called": false, "margins": margins.duplicate(), "custom_padding": null, "portrait": null, "scene_resize_called": false, "resize_width": null, "resize_height": null, "event_fired": false, "event_type": null, "thrown_error": null, "thrown_stage": null}
	if not scene_present:
		result["returned_early"] = true
		return result
	result["update_margins_called"] = true
	var callee := source_ui_update_margins_state(insets, insets_throws, edge_padding, scl_factor, settings_throws, graphics_width, graphics_height, margins)
	ops.append_array(callee["ops"])
	result["margins"] = callee["margins"]
	result["custom_padding"] = callee["custom_padding"]
	result["portrait"] = callee["portrait"]
	if callee["thrown_error"] != null:
		result["thrown_error"] = callee["thrown_error"]
		result["thrown_stage"] = callee["thrown_stage"]
		return result
	ops.append(["scene_resize", width, height])
	result["scene_resize_called"] = true
	result["resize_width"] = width
	result["resize_height"] = height
	if scene_resize_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "scene_resize"
		return result
	ops.append(["events_fire", "ResizeEvent"])
	result["event_fired"] = true
	result["event_type"] = "ResizeEvent"
	if event_listener_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "events_fire"
	return result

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

# UI.loadAnd(Runnable) (N2794, UI.java:288-290):
# delegate to the text overload with the
# verbatim default text; Runnable is a
# descriptor token. Before loadAnd(String,
# Runnable) (292) in Java order.
static func source_ui_load_and_delegate_state(call: Variant) -> Dictionary:
	return {"ops": [["load_and", "@loading", call]], "text": "@loading"}


# UI.loadAnd(String, Runnable) (N2794,
# UI.java:292-298): loadfrag show, then a
# 7f run-task running the call and hiding
# the fragment. Descriptor ops in Java
# order. Before hasAnnouncement (616).
static func source_ui_load_and_text_state(text: String, call: Variant) -> Dictionary:
	return {"ops": [["loadfrag_show", text], ["run_task", 7.0], ["call_run", call], ["loadfrag_hide"]], "delay": 7.0}


# UI.showTextInput 8-arg (N2912, UI.java:305-351):
# presentation descriptor. Mobile resolves the
# description before the title, both only for a
# leading at-sign, missing keys reading as the
# arc placeholder; the native input fields copy
# def, numbers, textLength and allowEmpty
# verbatim, callbacks only exploding when the
# platform invokes them. Non-mobile builds a
# dialog whose title and content labels resolve
# a leading at-sign or dollar through the
# bundle with the raw text as fallback, a null
# title throwing in the dialog constructor and
# a null def only at the cursor call after the
# dialog is shown and focused. Cancel and ok
# run their callback before hiding, enter
# re-reads the field and does nothing when
# empty without allowEmpty, and back posts the
# hide before running closed. Between
# loadAnd(String, Runnable) (292) and
# hasAnnouncement (616) in Java order.
static func source_ui_show_text_input_state(mobile: bool, title_text: Variant, text: Variant, text_length: int, def: Variant, numbers: bool, allow_empty: bool, confirmed: Variant, closed: Variant, bundle_texts: Dictionary, event: String, field_text: Variant, callback_throws: bool) -> Dictionary:
	var ops: Array = []
	var bundle_lookups: Array = []
	var result := {"ops": ops, "leg": "mobile" if mobile else "non_mobile", "thrown_error": null, "thrown_stage": null, "description": null, "title": null, "title_display": null, "cont_text_display": null, "text_input": null, "dialog": null, "filter": null, "field_initial_text": null, "ok_disabled": null, "confirmed_called": false, "confirmed_arg": null, "closed_called": false, "hidden": false, "hide_posted": false, "shown": false, "keyboard_focus": false, "cursor_position": null, "bundle_lookups": bundle_lookups}
	var current_text: String = "" if field_text == null else field_text
	if mobile:
		if text == null:
			result["thrown_error"] = "NullPointerException"
			result["thrown_stage"] = "description"
			return result
		var description: String = text
		if description.begins_with("@"):
			var desc_key := description.substr(1)
			bundle_lookups.append(desc_key)
			ops.append(["bundle_get", desc_key])
			description = bundle_texts.get(desc_key, "???" + desc_key + "???")
		result["description"] = description
		if title_text == null:
			result["thrown_error"] = "NullPointerException"
			result["thrown_stage"] = "title"
			return result
		var title: String = title_text
		if title.begins_with("@"):
			var title_key := title.substr(1)
			bundle_lookups.append(title_key)
			ops.append(["bundle_get", title_key])
			title = bundle_texts.get(title_key, "???" + title_key + "???")
		result["title"] = title
		result["title_display"] = title
		var text_input := {"title": title, "text": def, "numeric": numbers, "max_length": text_length, "accepted": confirmed, "canceled": closed, "allow_empty": allow_empty, "message": description, "multiline": false}
		result["text_input"] = text_input
		ops.append(["get_text_input", text_input])
		if event == "accepted":
			ops.append(["confirmed_get", confirmed, current_text])
			result["confirmed_called"] = true
			result["confirmed_arg"] = current_text
			if confirmed == null:
				result["thrown_error"] = "NullPointerException"
				result["thrown_stage"] = "accepted_callback"
			elif callback_throws:
				result["thrown_error"] = "callback_throw"
				result["thrown_stage"] = "accepted_callback"
		elif event == "canceled":
			ops.append(["closed_run", closed])
			result["closed_called"] = true
			if closed == null:
				result["thrown_error"] = "NullPointerException"
				result["thrown_stage"] = "canceled_callback"
			elif callback_throws:
				result["thrown_error"] = "callback_throw"
				result["thrown_stage"] = "canceled_callback"
		return result
	if title_text == null:
		result["thrown_error"] = "IllegalArgumentException"
		result["thrown_stage"] = "dialog_create"
		return result
	var label_display = func(s: Variant) -> String:
		if s == null:
			return ""
		var raw: String = s
		if raw.length() > 0 and (raw.begins_with("@") or raw.begins_with("$")):
			var key := raw.substr(1)
			bundle_lookups.append(key)
			return bundle_texts.get(key, raw)
		return raw
	var title_display: String = label_display.call(title_text)
	var cont_display: String = label_display.call(text)
	result["title"] = title_text
	result["title_display"] = title_display
	result["cont_text_display"] = cont_display
	var filter_kind := "digits_only" if numbers else "always_true"
	result["filter"] = filter_kind
	var initial_text: String = "" if def == null else def
	result["field_initial_text"] = initial_text
	ops.append(["dialog_create", title_text, title_display])
	ops.append(["cont_add_text", text, cont_display, 30, 6.0])
	ops.append(["field_create", initial_text, 330.0, 50.0])
	ops.append(["field_set_max_length", text_length])
	ops.append(["field_set_filter", filter_kind])
	ops.append(["buttons_defaults", 120, 54, 4])
	var cancel_display: String = label_display.call("@cancel")
	var ok_display: String = label_display.call("@ok")
	ops.append(["button", "@cancel", cancel_display])
	ops.append(["button", "@ok", ok_display])
	ops.append(["disabled_predicate"])
	var predicate_text: String = initial_text if event == "none" else current_text
	result["ok_disabled"] = (not allow_empty) and predicate_text == ""
	ops.append(["key_down_enter"])
	ops.append(["close_on_back", closed])
	ops.append(["show"])
	result["shown"] = true
	ops.append(["set_keyboard_focus"])
	result["keyboard_focus"] = true
	result["dialog"] = {"title": title_text, "title_display": title_display, "cont_margin": 30, "cont_text": text, "cont_text_display": cont_display, "pad_right": 6.0, "filter": filter_kind, "field_text": initial_text, "field_width": 330.0, "field_height": 50.0, "max_length": text_length, "buttons_size": [120, 54], "buttons_pad": 4, "cancel_text": "@cancel", "cancel_display": cancel_display, "ok_text": "@ok", "ok_display": ok_display, "shown": true}
	if def == null:
		result["thrown_error"] = "NullPointerException"
		result["thrown_stage"] = "cursor_position"
		return result
	var def_str: String = def
	var cursor := 0
	for i in def_str.length():
		cursor += 2 if def_str.unicode_at(i) > 0xFFFF else 1
	result["cursor_position"] = cursor
	ops.append(["set_cursor_position", cursor])
	if event == "cancel":
		ops.append(["closed_run", closed])
		result["closed_called"] = true
		if closed == null:
			result["thrown_error"] = "NullPointerException"
			result["thrown_stage"] = "cancel_callback"
		elif callback_throws:
			result["thrown_error"] = "callback_throw"
			result["thrown_stage"] = "cancel_callback"
		else:
			ops.append(["hide"])
			result["hidden"] = true
	elif event == "ok":
		if result["ok_disabled"] == false:
			ops.append(["confirmed_get", confirmed, current_text])
			result["confirmed_called"] = true
			result["confirmed_arg"] = current_text
			if confirmed == null:
				result["thrown_error"] = "NullPointerException"
				result["thrown_stage"] = "ok_callback"
			elif callback_throws:
				result["thrown_error"] = "callback_throw"
				result["thrown_stage"] = "ok_callback"
			else:
				ops.append(["hide"])
				result["hidden"] = true
	elif event == "enter":
		if allow_empty or current_text != "":
			ops.append(["confirmed_get", confirmed, current_text])
			result["confirmed_called"] = true
			result["confirmed_arg"] = current_text
			if confirmed == null:
				result["thrown_error"] = "NullPointerException"
				result["thrown_stage"] = "enter_callback"
			elif callback_throws:
				result["thrown_error"] = "callback_throw"
				result["thrown_stage"] = "enter_callback"
			else:
				ops.append(["hide"])
				result["hidden"] = true
	elif event == "back":
		ops.append(["post_hide"])
		result["hide_posted"] = true
		ops.append(["closed_run", closed])
		result["closed_called"] = true
		if closed == null:
			result["thrown_error"] = "NullPointerException"
			result["thrown_stage"] = "back_callback"
		elif callback_throws:
			result["thrown_error"] = "callback_throw"
			result["thrown_stage"] = "back_callback"
	return result


# UI.showInfoFade(String, float) (N2926,
# UI.java:369-378): presentation descriptor.
# The coreinfo element is found first, then
# the table is built touchable-disabled and
# fill-parent before the margin guard reads
# it, so a missing coreinfo throws after the
# table setup but before any action or scene
# add. The guard short-circuits: a hidden
# coreinfo never reads the menu state, and
# the margin is the preferred height over the
# scale factor over two, float32 left to
# right, unclamped. The fade-out then remove
# actions take the duration verbatim, the
# info label resolves a leading at-sign or
# dollar through the bundle with raw fallback
# and reads null as empty, and the table is
# added last. No last announcement is
# assigned and no update lambda is
# registered, unlike the toast that follows
# later. Between showTextInput (305) and
# addDescTooltip (380) in Java order; the
# one-arg delegate at 365 is not ported.
static func source_ui_show_info_fade_duration_state(info: Variant, duration: float, bundle_texts: Dictionary, cinfo: Variant, scl_factor: float, is_menu: bool, last_announcement: Variant) -> Dictionary:
	var ops: Array = []
	var display: String = ""
	if info != null:
		display = info
		if info.begins_with("@") or info.begins_with("$"):
			var key: String = info.substr(1)
			display = bundle_texts.get(key, info)
	var table := {"touchable": "disabled", "fill_parent": true, "margin_top": null, "info": info, "info_display": display, "label_style": "outline_label", "pad_top": 10}
	var result := {"ops": ops, "table": table, "info_display": display, "duration": duration, "margin_top": null, "margin_applied": false, "is_menu_read": false, "added_to_scene": false, "last_announcement": last_announcement, "last_announcement_assigned": false, "update_registered": false, "thrown_error": null, "thrown_stage": null}
	ops.append(["find_coreinfo", "coreinfo"])
	ops.append(["table_create"])
	ops.append(["touchable", "disabled"])
	ops.append(["set_fill_parent", true])
	if cinfo == null:
		result["thrown_error"] = "NullPointerException"
		result["thrown_stage"] = "cinfo_visible"
		return result
	if cinfo.get("visible") == true:
		result["is_menu_read"] = true
		if not is_menu:
			var margin_top: float = PackedFloat32Array([PackedFloat32Array([float(cinfo.get("pref_height")) / scl_factor])[0] / 2.0])[0]
			result["margin_top"] = margin_top
			result["margin_applied"] = true
			table["margin_top"] = margin_top
			ops.append(["margin_top", margin_top])
	ops.append(["actions", ["fade_out", duration, "fade"], ["remove"]])
	ops.append(["top"])
	ops.append(["add_text", display, "outline_label", 10])
	ops.append(["scene_add"])
	result["added_to_scene"] = true
	return result


# UI.addDescTooltip(Element, String) (N2913,
# UI.java:380-396): presentation descriptor. A
# null description returns before the element
# is touched. Otherwise the tooltip is fully
# built first -- black8 background, margin 4,
# the description label in light gray with arc
# label bundle resolution, container alpha and
# scale set for the fade-in, touchable
# disabled, mobile allowed -- and only then
# added as a listener, so a null element
# throws after construction and every call
# adds one more listener with no dedupe. The
# container position override ignores the
# passed coordinates, packs first, then places
# at the element stage position top-left with
# the origin at the element height. Between
# showTextInput (305) and hasAnnouncement
# (616) in Java order.
static func source_ui_add_desc_tooltip_state(elem: Variant, description: Variant, bundle_texts: Dictionary, existing_listeners: int, event: String, event_element: Variant, element_pos: Array, element_height: float, event_x: float, event_y: float) -> Dictionary:
	var ops: Array = []
	var result := {"ops": ops, "returned_early": false, "tooltip": null, "listener_added": false, "listener_count": existing_listeners, "thrown_error": null, "thrown_stage": null, "target_actor": null, "container_position": null, "container_origin": null, "packed_before_position": false}
	if description == null:
		result["returned_early"] = true
		return result
	var display: String = description
	if description.begins_with("@") or description.begins_with("$"):
		var key: String = description.substr(1)
		display = bundle_texts.get(key, description)
	var tooltip := {"background": "black8", "margin_raw": 4.0, "description": description, "description_display": display, "color": "light_gray", "allow_mobile": true, "container_alpha": 0.2, "container_scale": 0.05, "container_touchable": "disabled", "instant": true}
	result["tooltip"] = tooltip
	ops.append(["tooltip_create"])
	ops.append(["contents_background", "black8"])
	ops.append(["contents_margin", 4.0])
	ops.append(["contents_add", display, "light_gray"])
	ops.append(["container_alpha", 0.2])
	ops.append(["container_scale", 0.05])
	ops.append(["container_touchable", "disabled"])
	ops.append(["allow_mobile", true])
	if elem == null:
		result["thrown_error"] = "NullPointerException"
		result["thrown_stage"] = "add_listener"
		return result
	ops.append(["add_listener", elem])
	result["listener_added"] = true
	result["listener_count"] = existing_listeners + 1
	if event == "set_container_position":
		ops.append(["set_container_position", event_x, event_y])
		result["target_actor"] = event_element
		if event_element == null:
			result["thrown_error"] = "NullPointerException"
			result["thrown_stage"] = "local_to_stage_coordinates"
			return result
		ops.append(["local_to_stage_coordinates", 0.0, 0.0])
		ops.append(["container_pack"])
		result["packed_before_position"] = true
		var position: Array = [element_pos[0], element_pos[1], "top_left", 10]
		ops.append(["container_set_position", position[0], position[1], "top_left", 10])
		result["container_position"] = position
		var origin: Array = [0.0, element_height]
		ops.append(["container_set_origin", 0.0, element_height])
		result["container_origin"] = origin
	return result

# UI.showInfoToast(String, float) (N2927,
# UI.java:399-412): presentation descriptor.
# The shared head matches the fade body: the
# coreinfo element is found first and the
# table is built touchable-disabled and
# fill-parent before the margin guard reads
# coreinfo, so a missing coreinfo throws
# after the setup with no update lambda and
# no assignment; a hidden coreinfo never
# reads the menu state, and the margin is
# the preferred height over the scale factor
# over two, float32 left to right, unclamped.
# The update lambda is registered before the
# actions and removes the table once the
# state is the menu, leaving the last
# announcement token in place with no
# parent. The actions delay nine tenths of
# the duration then fade out one tenth, two
# separate float32 products taken verbatim,
# negative and NaN included, then remove.
# The content nests one level: a black3
# inner table with margin four holding the
# outline label, pad top ten on the outer
# cell; the label resolves a leading at-sign
# or dollar through the bundle with raw
# fallback and reads null as empty. The
# scene add runs before the last
# announcement assignment, so a throwing add
# keeps the old announcement, and a new
# toast overwrites it without removing the
# old toast. Between addDescTooltip (380)
# and hasAnnouncement (616) in Java order.
static func source_ui_show_info_toast_state(info: Variant, duration: float, bundle_texts: Dictionary, cinfo: Variant, scl_factor: float, is_menu: bool, last_announcement: Variant, scene_add_throws: bool, menu_at_update: bool) -> Dictionary:
	var ops: Array = []
	var display: String = ""
	if info != null:
		display = info
		if info.begins_with("@") or info.begins_with("$"):
			var key: String = info.substr(1)
			display = bundle_texts.get(key, info)
	var delay_duration: float = PackedFloat32Array([PackedFloat32Array([duration])[0] * PackedFloat32Array([0.9])[0]])[0]
	var fade_duration: float = PackedFloat32Array([PackedFloat32Array([duration])[0] * PackedFloat32Array([0.1])[0]])[0]
	var table := {"touchable": "disabled", "fill_parent": true, "margin_top": null, "background": "black3", "inner_margin": 4, "info": info, "info_display": display, "label_style": "outline_label", "pad_top": 10, "parent": null}
	var result := {"ops": ops, "table": table, "info_display": display, "duration": duration, "delay_duration": delay_duration, "fade_duration": fade_duration, "margin_top": null, "margin_applied": false, "is_menu_read": false, "update_registered": false, "table_removed_by_update": false, "added_to_scene": false, "last_announcement": last_announcement, "last_announcement_assigned": false, "old_toast_removed": false, "thrown_error": null, "thrown_stage": null}
	ops.append(["find_coreinfo", "coreinfo"])
	ops.append(["table_create"])
	ops.append(["touchable", "disabled"])
	ops.append(["set_fill_parent", true])
	if cinfo == null:
		result["thrown_error"] = "NullPointerException"
		result["thrown_stage"] = "cinfo_visible"
		return result
	if cinfo.get("visible") == true:
		result["is_menu_read"] = true
		if not is_menu:
			var margin_top: float = PackedFloat32Array([PackedFloat32Array([float(cinfo.get("pref_height")) / scl_factor])[0] / 2.0])[0]
			result["margin_top"] = margin_top
			result["margin_applied"] = true
			table["margin_top"] = margin_top
			ops.append(["margin_top", margin_top])
	ops.append(["update_register"])
	result["update_registered"] = true
	ops.append(["actions", ["delay", delay_duration], ["fade_out", fade_duration, "fade"], ["remove"]])
	ops.append(["top"])
	ops.append(["inner_table", "black3", 4, display, "outline_label", 10])
	ops.append(["scene_add"])
	if scene_add_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "scene_add"
		return result
	result["added_to_scene"] = true
	table["parent"] = "scene"
	ops.append(["last_announcement_assign"])
	result["last_announcement"] = table
	result["last_announcement_assigned"] = true
	if menu_at_update:
		ops.append(["update_remove"])
		table["parent"] = null
		result["table_removed_by_update"] = true
	return result

# UI.showInfoPopup(String, String, float,
# int, int, int, int, int) (N2928,
# UI.java:415-437): presentation descriptor.
# Null info is the delete leg: the id mapping
# is removed first and the returned table only
# then removed, with nothing created; a null
# id there throws inside the map removal
# before any change, a missing id is a clean
# no-op. The show leg creates the table
# first and, for a non-null id, puts it in
# the map before removing the replaced old
# table; a null id registers nothing. Setup
# runs fill-parent before touchable, then the
# update lambda and the delay, remove and
# run actions. Both the menu update and the
# expiry run remove by id, not identity, so
# a replaced popup firing late evicts the
# newer mapping. Content aligns raw, nests
# the black3 inner table and pads in
# parameter order; the scene add runs last.
# Between showInfoToast (399) and
# hasAnnouncement (616) in Java order.
static func source_ui_show_info_popup_state(info: Variant, id: Variant, duration: float, align: int, top: int, left: int, bottom: int, right: int, bundle_texts: Dictionary, popups: Dictionary, scene_add_throws: bool, menu_at_update: bool, actions_expired: bool, replaced_before_event: bool) -> Dictionary:
	var ops: Array = []
	var result_popups: Dictionary = popups.duplicate()
	var result := {"ops": ops, "table": null, "info_display": "", "duration": duration, "align": align, "pad": [top, left, bottom, right], "popups": result_popups, "popup_registered": false, "old_table_removed": false, "deleted_table": null, "deleted_table_removed": false, "update_registered": false, "table_removed_by_update": false, "mapping_evicted_by_update": false, "table_removed_by_actions": false, "mapping_evicted_by_run": false, "newer_mapping_evicted": false, "added_to_scene": false, "thrown_error": null, "thrown_stage": null}
	if info == null:
		ops.append(["popups_remove", id])
		if id == null:
			result["thrown_error"] = "NullPointerException"
			result["thrown_stage"] = "popups_remove_null_id"
			return result
		if result_popups.has(id):
			result["deleted_table"] = result_popups[id]
			result_popups.erase(id)
			ops.append(["table_remove"])
			result["deleted_table_removed"] = true
		return result
	var display: String = info
	if info.begins_with("@") or info.begins_with("$"):
		var key: String = info.substr(1)
		display = bundle_texts.get(key, info)
	var table := {"fill_parent": true, "touchable": "disabled", "background": "black3", "inner_margin": 4, "info": info, "info_display": display, "label_style": "outline_label", "align": align, "pad": [top, left, bottom, right], "parent": null}
	result["table"] = table
	result["info_display"] = display
	ops.append(["table_create"])
	if id != null:
		var had_old: bool = result_popups.has(id)
		result_popups[id] = table
		ops.append(["popups_put", id])
		result["popup_registered"] = true
		if had_old:
			ops.append(["old_table_remove"])
			result["old_table_removed"] = true
	ops.append(["set_fill_parent", true])
	ops.append(["touchable", "disabled"])
	ops.append(["update_register"])
	result["update_registered"] = true
	ops.append(["actions", ["delay", duration], ["remove"], ["run_remove_popup", id]])
	ops.append(["align", align])
	ops.append(["inner_table", "black3", 4, display, "outline_label", [top, left, bottom, right]])
	ops.append(["scene_add"])
	if scene_add_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "scene_add"
		return result
	result["added_to_scene"] = true
	table["parent"] = "scene"
	var newer_present: bool = false
	if replaced_before_event and id != null:
		result_popups[id] = {"token": "newer_table"}
		newer_present = true
	if menu_at_update:
		ops.append(["update_remove"])
		table["parent"] = null
		result["table_removed_by_update"] = true
		if id != null:
			ops.append(["popups_remove_id", id])
			if result_popups.has(id):
				result_popups.erase(id)
				result["mapping_evicted_by_update"] = true
				if newer_present:
					result["newer_mapping_evicted"] = true
					newer_present = false
	if actions_expired:
		ops.append(["actions_remove"])
		table["parent"] = null
		result["table_removed_by_actions"] = true
		if id != null:
			ops.append(["run_popups_remove_id", id])
			if result_popups.has(id):
				result_popups.erase(id)
				result["mapping_evicted_by_run"] = true
				if newer_present:
					result["newer_mapping_evicted"] = true
					newer_present = false
	return result

# UI.showLabel(String, int, float, float,
# float, int) (N2929, UI.java:440-454):
# entity descriptor. The delete leg removes
# the label from the map first, then calls
# remove on it; a missing int id is a clean
# no-op and the entry is already gone when
# the remove callee throws. The show leg
# reuses a stored non-null label as-is,
# otherwise the create supplier runs and its
# result is put, even when null, which then
# throws at the first assignment. Exactly
# five fields are overwritten in order, so
# font size, parent and z keep old values.
# Flags narrow through a byte cast and wrap.
# Text is assigned raw with no bundle pass.
# The entity add runs last. Between
# showInfoPopup (415) and hasAnnouncement
# (616) in Java order.
static func source_ui_show_label_state(info: Variant, id: int, duration: float, worldx: float, worldy: float, flags: int, labels: Dictionary, created_label: Variant, label_remove_throws: bool, label_add_throws: bool) -> Dictionary:
	var ops: Array = []
	var result_labels: Dictionary = labels.duplicate()
	var flags_byte: int = wrapi(flags, -128, 128)
	var result := {"ops": ops, "label": null, "labels": result_labels, "label_created": false, "label_reused": false, "deleted_label": null, "deleted_label_removed": false, "added": false, "flags_byte": flags_byte, "text": "", "duration": duration, "thrown_error": null, "thrown_stage": null}
	if info == null:
		ops.append(["labels_remove", id])
		if result_labels.has(id):
			result["deleted_label"] = result_labels[id]
			result_labels.erase(id)
			if result["deleted_label"] != null:
				ops.append(["label_remove"])
				if label_remove_throws:
					result["thrown_error"] = "callee_throw"
					result["thrown_stage"] = "label_remove"
					return result
				result["deleted_label_removed"] = true
		return result
	ops.append(["labels_get", id])
	var label: Variant = result_labels.get(id, null)
	if label == null:
		ops.append(["world_label_create"])
		label = created_label.duplicate() if created_label is Dictionary else created_label
		result_labels[id] = label
		ops.append(["labels_put", id])
		result["label_created"] = true
	else:
		label = label.duplicate() if label is Dictionary else label
		result_labels[id] = label
		result["label_reused"] = true
	result["label"] = label
	if label == null:
		result["thrown_error"] = "NullPointerException"
		result["thrown_stage"] = "label_x_assign"
		return result
	label["x"] = worldx
	ops.append(["assign_x", worldx])
	label["y"] = worldy
	ops.append(["assign_y", worldy])
	label["text"] = info
	ops.append(["assign_text", info])
	result["text"] = info
	label["flags"] = flags_byte
	ops.append(["assign_flags", flags_byte])
	label["duration"] = duration
	ops.append(["assign_duration", duration])
	ops.append(["label_add"])
	if label_add_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "label_add"
		return result
	result["added"] = true
	return result

# UI.showStartupInfo(String) (N2930,
# UI.java:476-483): presentation descriptor.
# An empty-title dialog is built by the
# anonymous initializer before show: the
# content cell grows horizontally, the info
# label sits in a margin 15 content table at
# width 400 wrapped, and the one-argument
# alignment call sets both the label and line
# alignment to Align.left. The ok button
# hides synchronously, back posts the hide
# before the empty callback, and there is no
# enter key handler, no hidden listener and
# no fill-parent. A null info reads as empty
# and a leading at-sign or dollar resolves
# through the bundle with the raw text as
# fallback, as does the ok button label.
# Between showLabel (440) and hasAnnouncement
# (616) in Java order; the parked dialogs at
# 456 and 466 are not ported.
static func source_ui_show_startup_info_state(info: Variant, bundle_texts: Dictionary, event: String, show_throws: bool) -> Dictionary:
	var ops: Array = []
	var bundle_lookups: Array = []
	var display: String = ""
	if info != null:
		display = info
		if display.length() > 0 and (display.begins_with("@") or display.begins_with("$")):
			var key: String = display.substr(1)
			bundle_lookups.append(key)
			display = bundle_texts.get(key, info)
	bundle_lookups.append("ok")
	var ok_display: String = bundle_texts.get("ok", "@ok")
	var dialog := {"title": "", "title_display": "", "cont_margin": 15, "info": info, "info_display": display, "label_width": 400.0, "wrap": true, "label_align": 8, "line_align": 8, "ok_text": "@ok", "ok_display": ok_display, "ok_size": [110, 50], "ok_pad": 4, "fill_parent": false, "shown": false}
	var result := {"ops": ops, "dialog": dialog, "title": "", "title_display": "", "info_display": display, "ok_display": ok_display, "cont_margin": 15, "label_width": 400.0, "wrap": true, "label_align": 8, "line_align": 8, "ok_size": [110, 50], "ok_pad": 4, "shown": false, "hidden": false, "hide_posted": false, "enter_closes": false, "hidden_listener_registered": false, "fill_parent": false, "bundle_lookups": bundle_lookups, "thrown_error": null, "thrown_stage": null}
	ops.append(["dialog_create", ""])
	ops.append(["cont_cell_grow_x"])
	ops.append(["cont_margin", 15])
	ops.append(["cont_add_text", info, display, 400.0, true])
	ops.append(["set_alignment", 8])
	ops.append(["buttons_button", "@ok", ok_display, "hide", 110, 50, 4])
	ops.append(["close_on_back"])
	ops.append(["show"])
	if show_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "show"
		return result
	result["shown"] = true
	dialog["shown"] = true
	if event == "ok":
		ops.append(["hide"])
		result["hidden"] = true
	elif event == "back":
		ops.append(["post_hide"])
		result["hide_posted"] = true
		ops.append(["close_callback_empty"])
	return result


# UI.showException(String, Throwable)
# (N2931, UI.java:504-528): presentation
# descriptor. A null loading fragment is an
# absolute no-op before text or the throwable
# are read; otherwise it hides before the
# dialog is created. The final cause message
# is read first in the initializer, then the
# fill-parent dialog builds the error title,
# scarlet image and composed text rows. An
# at-sign text resolves through bundle get
# with the marked missing-key form and no raw
# fallback, and a non-null message appends the
# lightgray suffix. The collapser starts
# collapsed with its pane built in the
# constructor; details toggles it, ok hides
# synchronously, back posts the hide, and
# there is no enter handler. Between
# showStartupInfo (476) and hasAnnouncement
# (616) in Java order.
static func source_ui_show_exception_text_state(loadfrag_present: bool, loadfrag_hide_throws: bool, text: Variant, exc_present: bool, exc_messages: Array, neat_error: String, bundle_texts: Dictionary, event: String, show_throws: bool) -> Dictionary:
	var ops: Array = []
	var bundle_lookups: Array = []
	var dialog: Dictionary = {}
	var result := {"ops": ops, "dialog": dialog, "message": null, "composed_text": null, "text_display": null, "error_title_display": null, "details_display": null, "ok_display": null, "fill_parent": false, "cont_margin": 0, "image_width": 0.0, "image_pad": 0, "image_colspan": 0, "image_height": 0.0, "image_color": null, "text_colspan": 0, "wrap": false, "grow_x": false, "label_align": 0, "collapser_collapsed": false, "collapser_margin": 0.0, "collapser_text": null, "collapser_color": null, "details_size": [], "details_checked": false, "ok_size": [], "ok_has_pad": false, "shown": false, "hidden": false, "hide_posted": false, "bundle_lookups": bundle_lookups, "thrown_error": null, "thrown_stage": null}
	if not loadfrag_present:
		return result
	ops.append(["loadfrag_hide"])
	if loadfrag_hide_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "loadfrag_hide"
		return result
	ops.append(["dialog_create", ""])
	ops.append(["get_final_message"])
	if not exc_present:
		result["thrown_error"] = "NullPointerException"
		result["thrown_stage"] = "get_final_message"
		return result
	var message: Variant = null
	for entry in exc_messages:
		if entry != null:
			message = entry
	result["message"] = message
	ops.append(["set_fill_parent", true])
	result["fill_parent"] = true
	ops.append(["cont_margin", 15])
	result["cont_margin"] = 15
	bundle_lookups.append("error.title")
	var error_title_display: String = bundle_texts.get("error.title", "@error.title")
	result["error_title_display"] = error_title_display
	ops.append(["cont_add_error_title", "@error.title", error_title_display, 2])
	ops.append(["cont_row"])
	result["image_width"] = 300.0
	result["image_pad"] = 2
	result["image_colspan"] = 2
	result["image_height"] = 4.0
	result["image_color"] = "scarlet"
	ops.append(["cont_image", 300.0, 2, 2, 4.0, "scarlet"])
	ops.append(["cont_row"])
	if text == null:
		result["thrown_error"] = "NullPointerException"
		result["thrown_stage"] = "text_starts_with"
		return result
	var composed: String = text
	if composed.begins_with("@"):
		var key: String = composed.substr(1)
		bundle_lookups.append(key)
		composed = bundle_texts.get(key, "???" + key + "???")
	if message != null:
		composed += "\n[lightgray](" + message + ")"
	result["composed_text"] = composed
	var text_display: String = composed
	if text_display.length() > 0 and (text_display.begins_with("@") or text_display.begins_with("$")):
		var label_key: String = text_display.substr(1)
		bundle_lookups.append(label_key)
		text_display = bundle_texts.get(label_key, composed)
	result["text_display"] = text_display
	result["text_colspan"] = 2
	result["wrap"] = true
	result["grow_x"] = true
	result["label_align"] = 1
	ops.append(["cont_add_text", composed, text_display, 2, true, true, 1])
	ops.append(["cont_row"])
	result["collapser_collapsed"] = true
	result["collapser_margin"] = 14.0
	result["collapser_text"] = neat_error
	result["collapser_color"] = "lightGray"
	ops.append(["collapser_create", true])
	ops.append(["collapser_pane", 14.0, neat_error, "lightGray", 8])
	bundle_lookups.append("details")
	var details_display: String = bundle_texts.get("details", "@details")
	result["details_display"] = details_display
	result["details_size"] = [180.0, 50.0]
	result["details_checked"] = false
	ops.append(["cont_button_details", "@details", details_display, "togglet", 180.0, 50.0, false, true, 16])
	bundle_lookups.append("ok")
	var ok_display: String = bundle_texts.get("ok", "@ok")
	result["ok_display"] = ok_display
	result["ok_size"] = [110, 50]
	result["ok_has_pad"] = false
	ops.append(["cont_button_ok", "@ok", ok_display, "hide", 110, 50, true, 8])
	ops.append(["cont_row"])
	ops.append(["cont_add_collapser", 2, 2])
	ops.append(["close_on_back"])
	dialog.merge({"title": "", "fill_parent": true, "cont_margin": 15, "error_title_display": error_title_display, "composed_text": composed, "text_display": text_display, "collapser_collapsed": true, "details_display": details_display, "ok_display": ok_display, "shown": false}, true)
	ops.append(["show"])
	if show_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "show"
		return result
	result["shown"] = true
	dialog["shown"] = true
	if event == "ok":
		ops.append(["hide"])
		result["hidden"] = true
	elif event == "back":
		ops.append(["post_hide"])
		result["hide_posted"] = true
		ops.append(["close_callback_empty"])
	elif event == "details":
		ops.append(["collapser_toggle"])
		result["collapser_collapsed"] = false
		result["details_checked"] = true
		dialog["collapser_collapsed"] = false
	return result


# UI.showText(String, String, int)
# (N2932, UI.java:534-544): presentation
# descriptor. The title is a real dialog
# title, so a null title throws in the
# Dialog constructor before any initializer
# op, while an at-sign or dollar title
# resolves through the bundle with the raw
# text as fallback. The initializer starts
# with an empty content row, then the accent
# image at width 400 pad 2 colspan 2 height
# 4, then the width 400 wrapped text label
# with the align value forwarded verbatim
# to both axes, unvalidated. There is no
# content margin and no fill-parent. A null
# text reads as empty and a prefixed text
# resolves with raw fallback, as does the
# ok button label at 110 by 50 pad 4, which
# hides synchronously; back posts the hide
# before the empty callback, and there is
# no enter handler or hidden listener.
# Between showException (504) and
# hasAnnouncement (616) in Java order; the
# two-argument delegate at 530 is not
# ported.
static func source_ui_show_text_align_state(title_text: Variant, text: Variant, align: int, bundle_texts: Dictionary, event: String, show_throws: bool) -> Dictionary:
	var ops: Array = []
	var bundle_lookups: Array = []
	var dialog := {"title": title_text, "title_display": "", "text": text, "text_display": "", "image_width": 400.0, "image_pad": 2, "image_colspan": 2, "image_height": 4.0, "image_color": "ffd37f", "label_width": 400.0, "wrap": true, "label_align": align, "line_align": align, "ok_text": "@ok", "ok_display": "", "ok_size": [110, 50], "ok_pad": 4, "cont_margin_set": false, "fill_parent": false, "shown": false}
	var result := {"ops": ops, "dialog": dialog, "title": title_text, "title_display": "", "text_display": "", "ok_display": "", "image_width": 400.0, "image_pad": 2, "image_colspan": 2, "image_height": 4.0, "image_color": "ffd37f", "label_width": 400.0, "wrap": true, "label_align": align, "line_align": align, "ok_size": [110, 50], "ok_pad": 4, "shown": false, "hidden": false, "hide_posted": false, "enter_closes": false, "hidden_listener_registered": false, "fill_parent": false, "cont_margin_set": false, "bundle_lookups": bundle_lookups, "thrown_error": null, "thrown_stage": null}
	if title_text == null:
		result["thrown_error"] = "illegal_argument"
		result["thrown_stage"] = "dialog_create"
		return result
	var title_display: String = title_text
	if title_display.length() > 0 and (title_display.begins_with("@") or title_display.begins_with("$")):
		var title_key: String = title_display.substr(1)
		bundle_lookups.append(title_key)
		title_display = bundle_texts.get(title_key, title_text)
	var display: String = ""
	if text != null:
		display = text
		if display.length() > 0 and (display.begins_with("@") or display.begins_with("$")):
			var key: String = display.substr(1)
			bundle_lookups.append(key)
			display = bundle_texts.get(key, text)
	bundle_lookups.append("ok")
	var ok_display: String = bundle_texts.get("ok", "@ok")
	dialog["title_display"] = title_display
	dialog["text_display"] = display
	dialog["ok_display"] = ok_display
	result["title_display"] = title_display
	result["text_display"] = display
	result["ok_display"] = ok_display
	ops.append(["dialog_create", title_text, title_display])
	ops.append(["cont_row"])
	ops.append(["cont_image", 400.0, 2, 2, 4.0, "ffd37f"])
	ops.append(["cont_row"])
	ops.append(["cont_add_text", text, display, 400.0, true])
	ops.append(["set_alignment", align, align])
	ops.append(["cont_row"])
	ops.append(["buttons_button", "@ok", ok_display, "hide", 110, 50, 4])
	ops.append(["close_on_back"])
	ops.append(["show"])
	if show_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "show"
		return result
	result["shown"] = true
	dialog["shown"] = true
	if event == "ok":
		ops.append(["hide"])
		result["hidden"] = true
	elif event == "back":
		ops.append(["post_hide"])
		result["hide_posted"] = true
		ops.append(["close_callback_empty"])
	return result


# UI.showInfoText(String, String)
# (N2933, UI.java:546-552): presentation
# descriptor. The title is a real dialog
# title, so a null title throws in the
# Dialog constructor before any initializer
# op, while an at-sign or dollar title
# resolves through the bundle with the raw
# text as fallback. The single content line
# sets margin 15, then the width 400 wrapped
# text label in a left-aligned cell with
# fixed left alignment on both label axes,
# unlike the align parameter of showText
# and with no row or accent image. A null
# text reads as empty and a prefixed text
# resolves with raw fallback, as does the
# ok button label at 110 by 50 pad 4, which
# hides synchronously; back posts the hide
# before the empty callback, and there is
# no enter handler, hidden listener or
# fill-parent. Between showText (534) and
# hasAnnouncement (616) in Java order.
static func source_ui_show_info_text_state(title_text: Variant, text: Variant, bundle_texts: Dictionary, event: String, show_throws: bool) -> Dictionary:
	var ops: Array = []
	var bundle_lookups: Array = []
	var dialog := {"title": title_text, "title_display": "", "text": text, "text_display": "", "cont_margin": 15, "label_width": 400.0, "wrap": true, "cell_align": 8, "label_align": 8, "line_align": 8, "ok_text": "@ok", "ok_display": "", "ok_size": [110, 50], "ok_pad": 4, "fill_parent": false, "shown": false}
	var result := {"ops": ops, "dialog": dialog, "title": title_text, "title_display": "", "text_display": "", "ok_display": "", "cont_margin": 15, "label_width": 400.0, "wrap": true, "cell_align": 8, "label_align": 8, "line_align": 8, "ok_size": [110, 50], "ok_pad": 4, "shown": false, "hidden": false, "hide_posted": false, "enter_closes": false, "hidden_listener_registered": false, "fill_parent": false, "bundle_lookups": bundle_lookups, "thrown_error": null, "thrown_stage": null}
	if title_text == null:
		result["thrown_error"] = "illegal_argument"
		result["thrown_stage"] = "dialog_create"
		return result
	var title_display: String = title_text
	if title_display.length() > 0 and (title_display.begins_with("@") or title_display.begins_with("$")):
		var title_key: String = title_display.substr(1)
		bundle_lookups.append(title_key)
		title_display = bundle_texts.get(title_key, title_text)
	var display: String = ""
	if text != null:
		display = text
		if display.length() > 0 and (display.begins_with("@") or display.begins_with("$")):
			var key: String = display.substr(1)
			bundle_lookups.append(key)
			display = bundle_texts.get(key, text)
	bundle_lookups.append("ok")
	var ok_display: String = bundle_texts.get("ok", "@ok")
	dialog["title_display"] = title_display
	dialog["text_display"] = display
	dialog["ok_display"] = ok_display
	result["title_display"] = title_display
	result["text_display"] = display
	result["ok_display"] = ok_display
	ops.append(["dialog_create", title_text, title_display])
	ops.append(["cont_margin_add_text", 15, text, display, 400.0, true, 8])
	ops.append(["set_alignment", 8, 8])
	ops.append(["buttons_button", "@ok", ok_display, "hide", 110, 50, 4])
	ops.append(["close_on_back"])
	ops.append(["show"])
	if show_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "show"
		return result
	result["shown"] = true
	dialog["shown"] = true
	if event == "ok":
		ops.append(["hide"])
		result["hidden"] = true
	elif event == "back":
		ops.append(["post_hide"])
		result["hide_posted"] = true
		ops.append(["close_callback_empty"])
	return result


# UI.showSmall(String, String)
# (N2934, UI.java:554-562): presentation
# descriptor. The title is a real dialog
# title, so a null title throws in the
# Dialog constructor before any initializer
# op, while an at-sign or dollar title
# resolves through the bundle with the raw
# text as fallback. The content margin is
# 10 and the text label keeps its natural
# size with no width, wrap or alignment,
# then a new title table row carries an
# accent image of height 3 growing in x
# with pad 2 under the title. A null text
# reads as empty and a prefixed text
# resolves with raw fallback, as does the
# ok button label at 110 by 50 pad 4, which
# hides synchronously; back posts the hide
# before the empty callback, and there is
# no enter handler, hidden listener or
# fill-parent. Between showInfoText (546)
# and hasAnnouncement (616) in Java order.
static func source_ui_show_small_state(title_text: Variant, text: Variant, bundle_texts: Dictionary, event: String, show_throws: bool) -> Dictionary:
	var ops: Array = []
	var bundle_lookups: Array = []
	var dialog := {"title": title_text, "title_display": "", "text": text, "text_display": "", "cont_margin": 10, "title_image_color": "ffd37f", "title_image_height": 3.0, "title_image_grow_x": true, "title_image_pad": 2.0, "ok_text": "@ok", "ok_display": "", "ok_size": [110, 50], "ok_pad": 4, "fill_parent": false, "shown": false}
	var result := {"ops": ops, "dialog": dialog, "title": title_text, "title_display": "", "text_display": "", "ok_display": "", "cont_margin": 10, "title_image_color": "ffd37f", "title_image_height": 3.0, "title_image_grow_x": true, "title_image_pad": 2.0, "ok_size": [110, 50], "ok_pad": 4, "shown": false, "hidden": false, "hide_posted": false, "enter_closes": false, "hidden_listener_registered": false, "fill_parent": false, "bundle_lookups": bundle_lookups, "thrown_error": null, "thrown_stage": null}
	if title_text == null:
		result["thrown_error"] = "illegal_argument"
		result["thrown_stage"] = "dialog_create"
		return result
	var title_display: String = title_text
	if title_display.length() > 0 and (title_display.begins_with("@") or title_display.begins_with("$")):
		var title_key: String = title_display.substr(1)
		bundle_lookups.append(title_key)
		title_display = bundle_texts.get(title_key, title_text)
	var display: String = ""
	if text != null:
		display = text
		if display.length() > 0 and (display.begins_with("@") or display.begins_with("$")):
			var key: String = display.substr(1)
			bundle_lookups.append(key)
			display = bundle_texts.get(key, text)
	bundle_lookups.append("ok")
	var ok_display: String = bundle_texts.get("ok", "@ok")
	dialog["title_display"] = title_display
	dialog["text_display"] = display
	dialog["ok_display"] = ok_display
	result["title_display"] = title_display
	result["text_display"] = display
	result["ok_display"] = ok_display
	ops.append(["dialog_create", title_text, title_display])
	ops.append(["cont_margin_add_text", 10, text, display])
	ops.append(["title_table_row"])
	ops.append(["title_table_image", "ffd37f", 3.0, true, 2.0])
	ops.append(["buttons_button", "@ok", ok_display, "hide", 110, 50, 4])
	ops.append(["close_on_back"])
	ops.append(["show"])
	if show_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "show"
		return result
	result["shown"] = true
	dialog["shown"] = true
	if event == "ok":
		ops.append(["hide"])
		result["hidden"] = true
	elif event == "back":
		ops.append(["post_hide"])
		result["hide_posted"] = true
		ops.append(["close_callback_empty"])
	return result


# UI.showConfirm(String, String, Boolp,
# Runnable) (N2935, UI.java:572-596): the
# four-argument confirm dialog, not the
# parked delegates at 564 and 568. A null
# title throws IllegalArgumentException
# in the Dialog super constructor before
# any op. The BaseDialog constructor sets
# fill-parent true, centers the title and
# adds an accent title image, and
# registers hidden and shown listeners
# with shouldPause false; the body then
# overwrites fill-parent false. The text
# label is 400 wide on mobile and 500
# otherwise, wrapped, pad 4, centered on
# both axes. Cancel, escape and back
# hide synchronously with no post, while
# ok and enter hide before the confirmed
# runnable runs, so a null or throwing
# confirmed still leaves the dialog
# hidden. The update lambda is only
# registered when hide is non-null.
# Between showSmall (554) and
# hasAnnouncement (616) in Java order.
static func source_ui_show_confirm_state(title: Variant, text: Variant, bundle_texts: Dictionary, mobile: bool, hide_present: bool, hide_result: bool, hide_throws: bool, confirmed_present: bool, confirmed_throws: bool, event: String, show_throws: bool) -> Dictionary:
	var ops: Array = []
	var bundle_lookups: Array = []
	var cont_width: float = 400.0 if mobile else 500.0
	var dialog := {"title": title, "title_display": "", "text": text, "text_display": "", "cont_width": cont_width, "label_align": 1, "line_align": 1, "buttons_default_size": [200, 54], "buttons_default_pad": 2, "fill_parent": false, "fill_parent_ctor": true, "title_align": 1, "title_image_color": "ffd37f", "title_image_height": 3.0, "title_image_pad": 4.0, "should_pause": false, "cancel_display": "", "ok_display": "", "shown": false}
	var result := {"ops": ops, "dialog": dialog, "title": title, "title_display": "", "text_display": "", "cancel_display": "", "ok_display": "", "cont_width": cont_width, "label_align": 1, "line_align": 1, "buttons_default_size": [200, 54], "buttons_default_pad": 2, "fill_parent": false, "fill_parent_ctor": true, "title_align": 1, "title_image_color": "ffd37f", "title_image_height": 3.0, "title_image_pad": 4.0, "should_pause": false, "hidden_listener_registered": true, "shown_listener_registered": true, "update_registered": hide_present, "shown": false, "hidden": false, "hide_posted": false, "confirmed_run": false, "bundle_lookups": bundle_lookups, "thrown_error": null, "thrown_stage": null}
	if title == null:
		result["thrown_error"] = "illegal_argument"
		result["thrown_stage"] = "dialog_create"
		result["hidden_listener_registered"] = false
		result["shown_listener_registered"] = false
		result["update_registered"] = false
		return result
	var title_display: String = title
	if title_display.length() > 0 and (title_display.begins_with("@") or title_display.begins_with("$")):
		var title_key: String = title_display.substr(1)
		bundle_lookups.append(title_key)
		title_display = bundle_texts.get(title_key, title)
	var display: String = ""
	if text != null:
		display = text
		if display.length() > 0 and (display.begins_with("@") or display.begins_with("$")):
			var key: String = display.substr(1)
			bundle_lookups.append(key)
			display = bundle_texts.get(key, text)
	bundle_lookups.append("cancel")
	var cancel_display: String = bundle_texts.get("cancel", "@cancel")
	bundle_lookups.append("ok")
	var ok_display: String = bundle_texts.get("ok", "@ok")
	dialog["title_display"] = title_display
	dialog["text_display"] = display
	dialog["cancel_display"] = cancel_display
	dialog["ok_display"] = ok_display
	result["title_display"] = title_display
	result["text_display"] = display
	result["cancel_display"] = cancel_display
	result["ok_display"] = ok_display
	ops.append(["base_dialog_create", title, title_display])
	ops.append(["set_fill_parent", true])
	ops.append(["title_set_alignment", 1])
	ops.append(["title_table_row"])
	ops.append(["title_image", "whiteui", "ffd37f", true, 3.0, 4.0])
	ops.append(["hidden_listener"])
	ops.append(["shown_listener"])
	ops.append(["cont_add_text", cont_width, text, display, true, 4.0])
	ops.append(["set_alignment", 1, 1])
	ops.append(["buttons_defaults", 200, 54, 2])
	ops.append(["set_fill_parent", false])
	ops.append(["buttons_button", "@cancel", cancel_display, "cancel", "hide"])
	ops.append(["buttons_button", "@ok", ok_display, "ok", "hide_then_confirmed"])
	if hide_present:
		ops.append(["update_registered"])
	ops.append(["key_down", "enter", "hide_then_confirmed"])
	ops.append(["key_down", "escape", "hide"])
	ops.append(["key_down", "back", "hide"])
	ops.append(["show"])
	if show_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "show"
		return result
	result["shown"] = true
	dialog["shown"] = true
	if event == "ok" or event == "enter":
		ops.append(["hide"])
		result["hidden"] = true
		if not confirmed_present:
			result["thrown_error"] = "null_pointer"
			result["thrown_stage"] = "confirmed_run"
			return result
		ops.append(["confirmed_run"])
		result["confirmed_run"] = true
		if confirmed_throws:
			result["thrown_error"] = "callee_throw"
			result["thrown_stage"] = "confirmed_run"
	elif event == "cancel" or event == "escape" or event == "back":
		ops.append(["hide"])
		result["hidden"] = true
	elif event == "update" and hide_present:
		ops.append(["hide_get"])
		if hide_throws:
			result["thrown_error"] = "callee_throw"
			result["thrown_stage"] = "hide_get"
			return result
		if hide_result:
			ops.append(["hide"])
			result["hidden"] = true
	return result


static func source_ui_show_custom_confirm_state(title: Variant, text: Variant, yes: Variant, no: Variant, bundle_texts: Dictionary, mobile: bool, confirmed_present: bool, confirmed_throws: bool, denied_present: bool, denied_throws: bool, event: String, show_throws: bool) -> Dictionary:
	var ops: Array = []
	var bundle_lookups: Array = []
	var cont_width: float = 400.0 if mobile else 500.0
	var dialog := {"title": title, "title_display": "", "text": text, "text_display": "", "yes": yes, "yes_display": "", "no": no, "no_display": "", "cont_width": cont_width, "label_align": 1, "line_align": 1, "buttons_default_size": [200, 54], "buttons_default_pad": 2, "fill_parent": false, "fill_parent_ctor": true, "title_align": 1, "title_image_color": "ffd37f", "title_image_height": 3.0, "title_image_pad": 4.0, "should_pause": false, "shown": false}
	var result := {"ops": ops, "dialog": dialog, "title": title, "title_display": "", "text_display": "", "yes_display": "", "no_display": "", "cont_width": cont_width, "label_align": 1, "line_align": 1, "buttons_default_size": [200, 54], "buttons_default_pad": 2, "fill_parent": false, "fill_parent_ctor": true, "title_align": 1, "title_image_color": "ffd37f", "title_image_height": 3.0, "title_image_pad": 4.0, "should_pause": false, "hidden_listener_registered": true, "shown_listener_registered": true, "shown": false, "hidden": false, "hide_posted": false, "confirmed_run": false, "denied_run": false, "bundle_lookups": bundle_lookups, "thrown_error": null, "thrown_stage": null}
	if title == null:
		result["thrown_error"] = "illegal_argument"
		result["thrown_stage"] = "dialog_create"
		result["hidden_listener_registered"] = false
		result["shown_listener_registered"] = false
		return result
	var title_display: String = title
	if title_display.length() > 0 and (title_display.begins_with("@") or title_display.begins_with("$")):
		var title_key: String = title_display.substr(1)
		bundle_lookups.append(title_key)
		title_display = bundle_texts.get(title_key, title)
	var display: String = ""
	if text != null:
		display = text
		if display.length() > 0 and (display.begins_with("@") or display.begins_with("$")):
			var key: String = display.substr(1)
			bundle_lookups.append(key)
			display = bundle_texts.get(key, text)
	var no_display: String = ""
	if no != null:
		no_display = no
		if no_display.length() > 0 and (no_display.begins_with("@") or no_display.begins_with("$")):
			var no_key: String = no_display.substr(1)
			bundle_lookups.append(no_key)
			no_display = bundle_texts.get(no_key, no)
	var yes_display: String = ""
	if yes != null:
		yes_display = yes
		if yes_display.length() > 0 and (yes_display.begins_with("@") or yes_display.begins_with("$")):
			var yes_key: String = yes_display.substr(1)
			bundle_lookups.append(yes_key)
			yes_display = bundle_texts.get(yes_key, yes)
	dialog["title_display"] = title_display
	dialog["text_display"] = display
	dialog["yes_display"] = yes_display
	dialog["no_display"] = no_display
	result["title_display"] = title_display
	result["text_display"] = display
	result["yes_display"] = yes_display
	result["no_display"] = no_display
	ops.append(["base_dialog_create", title, title_display])
	ops.append(["set_fill_parent", true])
	ops.append(["title_set_alignment", 1])
	ops.append(["title_table_row"])
	ops.append(["title_image", "whiteui", "ffd37f", true, 3.0, 4.0])
	ops.append(["hidden_listener"])
	ops.append(["shown_listener"])
	ops.append(["cont_add_text", cont_width, text, display, true, 4.0])
	ops.append(["set_alignment", 1, 1])
	ops.append(["buttons_defaults", 200, 54, 2])
	ops.append(["set_fill_parent", false])
	ops.append(["buttons_button", no, no_display, "hide_then_denied"])
	ops.append(["buttons_button", yes, yes_display, "hide_then_confirmed"])
	ops.append(["key_down", "escape", "hide"])
	ops.append(["key_down", "back", "hide"])
	ops.append(["show"])
	if show_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "show"
		return result
	result["shown"] = true
	dialog["shown"] = true
	if event == "yes":
		ops.append(["hide"])
		result["hidden"] = true
		if not confirmed_present:
			result["thrown_error"] = "null_pointer"
			result["thrown_stage"] = "confirmed_run"
			return result
		ops.append(["confirmed_run"])
		result["confirmed_run"] = true
		if confirmed_throws:
			result["thrown_error"] = "callee_throw"
			result["thrown_stage"] = "confirmed_run"
	elif event == "no":
		ops.append(["hide"])
		result["hidden"] = true
		if not denied_present:
			result["thrown_error"] = "null_pointer"
			result["thrown_stage"] = "denied_run"
			return result
		ops.append(["denied_run"])
		result["denied_run"] = true
		if denied_throws:
			result["thrown_error"] = "callee_throw"
			result["thrown_stage"] = "denied_run"
	elif event == "escape" or event == "back":
		ops.append(["hide"])
		result["hidden"] = true
	return result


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

# UI.announce(String, float) (N2913,
# UI.java:626-643): presentation descriptor.
# The black3 table is built, given the update
# lambda and the fade-out then remove actions,
# packed, and ticked once before it ever
# reaches the scene: that tick runs the fade
# (completing into the remove action when the
# duration fits inside the tick) and then the
# update lambda, which centers the table,
# brings it to front and attempts a remove
# when in the menu or the hud is hidden, the
# menu test short-circuiting the hud read. A
# missing hud fragment therefore throws during
# the tick, before the scene add and before
# the last announcement assignment, while a
# menu or hidden hud remove attempt before the
# add changes nothing and the table is added
# anyway, overwriting the previous last
# announcement without removing it. Between
# hasAnnouncement (616) and hideFollowUpMenu
# (727) in Java order.
static func source_ui_announce_duration_state(text: Variant, duration: float, bundle_texts: Dictionary, width: int, height: int, is_menu: bool, hud_shown: Variant, last_announcement: Variant, event: String) -> Dictionary:
	var ops: Array = []
	var display: String = ""
	if text != null:
		display = text
		if text.begins_with("@") or text.begins_with("$"):
			var key: String = text.substr(1)
			display = bundle_texts.get(key, text)
	var table := {"style": "black3", "touchable": "disabled", "margin_raw": 8.0, "text": text, "text_display": display, "label_style": "outline_label", "label_align": "center", "label_align_value": 1}
	var result := {"ops": ops, "table": table, "text_display": display, "duration": duration, "alpha_after_act": null, "fade_complete_before_add": false, "remove_action_ran_before_add": false, "update_ran_during_act": false, "position": null, "hud_read_during_act": false, "remove_attempted_before_add": false, "added_to_scene": false, "last_announcement": last_announcement, "previous_last_announcement": last_announcement, "old_announcement_removed": false, "thrown_error": null, "thrown_stage": null, "removed": false, "hud_read": false}
	ops.append(["table_create", "black3"])
	ops.append(["touchable", "disabled"])
	ops.append(["margin", 8.0])
	ops.append(["add_text", display, "outline_label", "center"])
	ops.append(["update_register"])
	ops.append(["actions", ["fade_out", duration, "pow4_in"], ["remove"]])
	ops.append(["pack"])
	ops.append(["act", 0.1])
	var alpha: float = 0.0
	if duration > 0.1:
		alpha = 1.0 - pow(0.1 / duration, 4.0)
	else:
		alpha = 0.0
		result["fade_complete_before_add"] = true
		result["remove_action_ran_before_add"] = true
	result["alpha_after_act"] = alpha
	ops.append(["fade_out_tick", alpha])
	if result["remove_action_ran_before_add"]:
		ops.append(["remove_action"])
	result["update_ran_during_act"] = true
	ops.append(["update_run"])
	var position: Array = [width / 2.0, height / 2.0, "center", 1]
	result["position"] = position
	ops.append(["set_position", position[0], position[1], "center", 1])
	ops.append(["to_front"])
	if is_menu:
		result["remove_attempted_before_add"] = true
		ops.append(["remove_attempt"])
	else:
		result["hud_read_during_act"] = true
		if hud_shown == null:
			result["thrown_error"] = "NullPointerException"
			result["thrown_stage"] = "act_update_hudfrag"
			return result
		if hud_shown != true:
			result["remove_attempted_before_add"] = true
			ops.append(["remove_attempt"])
	ops.append(["scene_add"])
	result["added_to_scene"] = true
	ops.append(["last_announcement_assign"])
	result["last_announcement"] = "announcement_table"
	if event == "update":
		ops.append(["update_run"])
		ops.append(["set_position", position[0], position[1], "center", 1])
		ops.append(["to_front"])
		if is_menu:
			result["removed"] = true
			ops.append(["remove"])
		else:
			result["hud_read"] = true
			if hud_shown != true:
				result["removed"] = true
				ops.append(["remove"])
	return result


static func source_ui_show_ok_text_state(title: Variant, text: Variant, bundle_texts: Dictionary, confirmed_present: bool, confirmed_throws: bool, event: String, show_throws: bool) -> Dictionary:
	var ops: Array = []
	var bundle_lookups: Array = []
	var dialog := {"title": title, "title_display": "", "text": text, "text_display": "", "ok_display": "", "cont_width": 500.0, "label_align": 1, "line_align": 1, "buttons_default_size": [200, 54], "buttons_default_pad": 2, "fill_parent": false, "fill_parent_ctor": true, "title_align": 1, "title_image_color": "ffd37f", "title_image_height": 3.0, "title_image_pad": 4.0, "should_pause": false, "shown": false}
	var result := {"ops": ops, "dialog": dialog, "title": title, "title_display": "", "text_display": "", "ok_display": "", "cont_width": 500.0, "label_align": 1, "line_align": 1, "buttons_default_size": [200, 54], "buttons_default_pad": 2, "fill_parent": false, "fill_parent_ctor": true, "title_align": 1, "title_image_color": "ffd37f", "title_image_height": 3.0, "title_image_pad": 4.0, "should_pause": false, "hidden_listener_registered": true, "shown_listener_registered": true, "shown": false, "hidden": false, "hide_posted": false, "confirmed_run": false, "bundle_lookups": bundle_lookups, "thrown_error": null, "thrown_stage": null}
	if title == null:
		result["thrown_error"] = "illegal_argument"
		result["thrown_stage"] = "dialog_create"
		result["hidden_listener_registered"] = false
		result["shown_listener_registered"] = false
		return result
	var title_display: String = title
	if title_display.length() > 0 and (title_display.begins_with("@") or title_display.begins_with("$")):
		var title_key: String = title_display.substr(1)
		bundle_lookups.append(title_key)
		title_display = bundle_texts.get(title_key, title)
	var display: String = ""
	if text != null:
		display = text
		if display.length() > 0 and (display.begins_with("@") or display.begins_with("$")):
			var key: String = display.substr(1)
			bundle_lookups.append(key)
			display = bundle_texts.get(key, text)
	bundle_lookups.append("ok")
	var ok_display: String = bundle_texts.get("ok", "@ok")
	dialog["title_display"] = title_display
	dialog["text_display"] = display
	dialog["ok_display"] = ok_display
	result["title_display"] = title_display
	result["text_display"] = display
	result["ok_display"] = ok_display
	ops.append(["base_dialog_create", title, title_display])
	ops.append(["set_fill_parent", true])
	ops.append(["title_set_alignment", 1])
	ops.append(["title_table_row"])
	ops.append(["title_image", "whiteui", "ffd37f", true, 3.0, 4.0])
	ops.append(["hidden_listener"])
	ops.append(["shown_listener"])
	ops.append(["cont_add_text", 500.0, text, display, true, 4.0])
	ops.append(["set_alignment", 1, 1])
	ops.append(["buttons_defaults", 200, 54, 2])
	ops.append(["set_fill_parent", false])
	ops.append(["buttons_button", "@ok", ok_display, "hide_then_confirmed"])
	ops.append(["show"])
	if show_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "show"
		return result
	result["shown"] = true
	dialog["shown"] = true
	if event == "ok":
		ops.append(["hide"])
		result["hidden"] = true
		if not confirmed_present:
			result["thrown_error"] = "null_pointer"
			result["thrown_stage"] = "confirmed_run"
			return result
		ops.append(["confirmed_run"])
		result["confirmed_run"] = true
		if confirmed_throws:
			result["thrown_error"] = "callee_throw"
			result["thrown_stage"] = "confirmed_run"
	return result


static func source_ui_new_menu_dialog_state(title: Variant, message: Variant, options: Variant, bundle_texts: Dictionary, listener_present: bool, listener_throws: bool, event_option: int) -> Dictionary:
	var ops: Array = []
	var bundle_lookups: Array = []
	var buttons: Array = []
	var rows: Array = []
	var dialog := {"title": title, "title_display": "", "message": message, "message_display": "", "fill_parent": true, "title_table_width": 400.0, "image_width": 400.0, "image_pad": 2, "image_colspan": 2, "image_height": 4.0, "image_color": "ffd37f", "image_bottom": true, "pane_added": false, "pane_grow_x": false, "buttons": buttons, "shown": false}
	var result := {"ops": ops, "dialog": dialog, "title": title, "title_display": "", "message": message, "message_display": "", "message_width": 400.0, "label_align": 1, "line_align": 1, "fill_parent": true, "title_table_width": 400.0, "image_width": 400.0, "image_pad": 2, "image_colspan": 2, "image_height": 4.0, "image_color": "ffd37f", "image_bottom": true, "pane_added": false, "pane_grow_x": false, "buttons": buttons, "rows": rows, "option_count": 0, "bundle_lookups": bundle_lookups, "shown": false, "returned": false, "listener_called": false, "listener_option": null, "thrown_error": null, "thrown_stage": null}
	if title == null:
		result["thrown_error"] = "illegal_argument"
		result["thrown_stage"] = "dialog_create"
		return result
	var title_display: String = title
	if title_display.length() > 0 and (title_display.begins_with("@") or title_display.begins_with("$")):
		var title_key: String = title_display.substr(1)
		bundle_lookups.append(title_key)
		title_display = bundle_texts.get(title_key, title)
	var message_display: String = ""
	if message != null:
		message_display = message
		if message_display.length() > 0 and (message_display.begins_with("@") or message_display.begins_with("$")):
			var message_key: String = message_display.substr(1)
			bundle_lookups.append(message_key)
			message_display = bundle_texts.get(message_key, message)
	dialog["title_display"] = title_display
	dialog["message_display"] = message_display
	result["title_display"] = title_display
	result["message_display"] = message_display
	ops.append(["dialog_create", title, title_display])
	ops.append(["set_fill_parent", true])
	ops.append(["remove_child_title_table"])
	ops.append(["cont_add_title_table", 400.0])
	ops.append(["cont_row"])
	ops.append(["cont_image", 400.0, 2, 2, 4.0, "ffd37f", true])
	ops.append(["cont_row"])
	ops.append(["pane_consumer_begin"])
	ops.append(["pane_add_message", 400.0, message, message_display, true])
	ops.append(["set_alignment", 1, 1])
	ops.append(["pane_row"])
	if options == null:
		result["thrown_error"] = "null_pointer"
		result["thrown_stage"] = "options_for_each"
		return result
	var option: int = 0
	for row_index in range(options.size()):
		var options_row: Variant = options[row_index]
		if options_row == null:
			result["option_count"] = option
			result["thrown_error"] = "null_pointer"
			result["thrown_stage"] = "options_row_length"
			return result
		if options_row.size() == 0:
			rows.append({"row": row_index, "length": 0, "full_width": null, "width": null, "last_width": null, "button_count": 0})
			ops.append(["row_skip_empty", row_index])
			continue
		var length: int = options_row.size()
		var full_width: int = 400 - (length - 1) * 8
		var width: int = int(float(full_width) / float(length))
		var last_width: int = full_width - width * (length - 1)
		var row_buttons: int = 0
		ops.append(["button_row_create", row_index])
		for i in range(length):
			if options_row[i] == null:
				ops.append(["cell_skip_null", row_index, i])
				continue
			var option_name: String = options_row[i]
			var display: String = option_name
			if display.length() > 0 and (display.begins_with("@") or display.begins_with("$")):
				var key: String = display.substr(1)
				bundle_lookups.append(key)
				display = bundle_texts.get(key, option_name)
			var button_width: int = last_width if i == length - 1 else width
			buttons.append({"option": option, "row": row_index, "col": i, "text": option_name, "display": display, "width": button_width, "height": 50, "pad": 4})
			ops.append(["button", option, row_index, i, option_name, display, button_width, 50, 4])
			row_buttons += 1
			option += 1
		rows.append({"row": row_index, "length": length, "full_width": full_width, "width": width, "last_width": last_width, "button_count": row_buttons})
	result["option_count"] = option
	ops.append(["cont_pane_add"])
	result["pane_added"] = true
	dialog["pane_added"] = true
	ops.append(["pane_grow_x"])
	result["pane_grow_x"] = true
	dialog["pane_grow_x"] = true
	result["returned"] = true
	if event_option >= 0:
		var found: bool = false
		for button in buttons:
			if button["option"] == event_option:
				found = true
		if found:
			if not listener_present:
				result["thrown_error"] = "null_pointer"
				result["thrown_stage"] = "listener_get"
				return result
			ops.append(["listener_get", event_option, "dialog"])
			result["listener_called"] = true
			result["listener_option"] = event_option
			if listener_throws:
				result["thrown_error"] = "callee_throw"
				result["thrown_stage"] = "listener_get"
	return result


static func source_ui_show_menu_state(title: Variant, message: Variant, options: Variant, bundle_texts: Dictionary, callback_present: bool, callback_throws: bool, event: String, event_option: int, show_throws: bool) -> Dictionary:
	var built := source_ui_new_menu_dialog_state(title, message, options, bundle_texts, true, false, -1)
	var ops: Array = built["ops"]
	var dialog: Dictionary = built["dialog"]
	var result := {"ops": ops, "dialog": dialog, "title": title, "title_display": built["title_display"], "message": message, "message_display": built["message_display"], "buttons": built["buttons"], "option_count": built["option_count"], "bundle_lookups": built["bundle_lookups"], "close_on_back_registered": false, "shown": false, "hidden": false, "hide_posted": false, "callback_called": false, "callback_option": null, "thrown_error": built["thrown_error"], "thrown_stage": built["thrown_stage"]}
	if built["thrown_error"] != null:
		return result
	ops.append(["close_on_back_registered"])
	result["close_on_back_registered"] = true
	ops.append(["show"])
	if show_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "show"
		return result
	result["shown"] = true
	dialog["shown"] = true
	if event == "button":
		var found: bool = false
		for button in built["buttons"]:
			if button["option"] == event_option:
				found = true
		if found:
			if not callback_present:
				result["thrown_error"] = "null_pointer"
				result["thrown_stage"] = "callback_get"
				return result
			ops.append(["callback_get", event_option])
			result["callback_called"] = true
			result["callback_option"] = event_option
			if callback_throws:
				result["thrown_error"] = "callee_throw"
				result["thrown_stage"] = "callback_get"
				return result
			ops.append(["hide"])
			result["hidden"] = true
			result["shown"] = false
			dialog["shown"] = false
	elif event == "escape" or event == "back":
		ops.append(["post_hide"])
		result["hide_posted"] = true
		if not callback_present:
			result["thrown_error"] = "null_pointer"
			result["thrown_stage"] = "callback_get"
			return result
		ops.append(["callback_get", -1])
		result["callback_called"] = true
		result["callback_option"] = -1
		if callback_throws:
			result["thrown_error"] = "callee_throw"
			result["thrown_stage"] = "callback_get"
	return result


static func source_ui_show_follow_up_menu_state(menu_id: int, title: Variant, message: Variant, options: Variant, bundle_texts: Dictionary, follow_up_menus: Dictionary, callback_present: bool, callback_throws: bool, state_present: bool, is_game: bool, event: String, event_option: int, show_throws: bool, old_hide_throws: bool) -> Dictionary:
	var built := source_ui_new_menu_dialog_state(title, message, options, bundle_texts, true, false, -1)
	var ops: Array = built["ops"]
	var dialog: Dictionary = built["dialog"]
	var menus: Dictionary = follow_up_menus.duplicate()
	var result := {"ops": ops, "dialog": dialog, "title": title, "title_display": built["title_display"], "message": message, "message_display": built["message_display"], "buttons": built["buttons"], "option_count": built["option_count"], "bundle_lookups": built["bundle_lookups"], "menus": menus, "menu_id": menu_id, "old_dialog": null, "old_present": false, "close_on_back_registered": false, "shown": false, "hidden": false, "hide_posted": false, "callback_called": false, "callback_option": null, "put_done": false, "thrown_error": built["thrown_error"], "thrown_stage": built["thrown_stage"]}
	if built["thrown_error"] != null:
		return result
	ops.append(["close_on_back_registered"])
	result["close_on_back_registered"] = true
	result["old_present"] = follow_up_menus.has(menu_id)
	var old_dialog: Variant = follow_up_menus.get(menu_id)
	result["old_dialog"] = old_dialog
	menus.erase(menu_id)
	ops.append(["remove_old", menu_id, old_dialog])
	if old_dialog != null:
		ops.append(["show_scene_null"])
		if show_throws:
			result["thrown_error"] = "callee_throw"
			result["thrown_stage"] = "show"
			return result
		result["shown"] = true
		dialog["shown"] = true
		ops.append(["old_hide_null", old_dialog])
		if old_hide_throws:
			result["thrown_error"] = "callee_throw"
			result["thrown_stage"] = "old_hide"
			return result
	else:
		ops.append(["show"])
		if show_throws:
			result["thrown_error"] = "callee_throw"
			result["thrown_stage"] = "show"
			return result
		result["shown"] = true
		dialog["shown"] = true
	menus[menu_id] = dialog
	ops.append(["put", menu_id])
	result["put_done"] = true
	if event == "button":
		var found: bool = false
		for button in built["buttons"]:
			if button["option"] == event_option:
				found = true
		if found:
			if not callback_present:
				result["thrown_error"] = "null_pointer"
				result["thrown_stage"] = "callback_get"
				return result
			ops.append(["callback_get", event_option])
			result["callback_called"] = true
			result["callback_option"] = event_option
			if callback_throws:
				result["thrown_error"] = "callee_throw"
				result["thrown_stage"] = "callback_get"
				return result
			if not state_present:
				result["thrown_error"] = "null_pointer"
				result["thrown_stage"] = "state_is_game"
				return result
			if not is_game:
				ops.append(["hide"])
				result["hidden"] = true
				result["shown"] = false
				dialog["shown"] = false
	elif event == "escape" or event == "back":
		ops.append(["post_hide"])
		result["hide_posted"] = true
		menus.erase(menu_id)
		ops.append(["remove", menu_id])
		if not callback_present:
			result["thrown_error"] = "null_pointer"
			result["thrown_stage"] = "callback_get"
			return result
		ops.append(["callback_get", -1])
		result["callback_called"] = true
		result["callback_option"] = -1
		if callback_throws:
			result["thrown_error"] = "callee_throw"
			result["thrown_stage"] = "callback_get"
	return result


# UI.hideFollowUpMenu(int) (N2913,
# UI.java:727-730): descriptor over the
# follow-up menu map. An absent id is an
# absolute no-op. A present id is removed from
# the map before hide runs on the removed
# dialog, so a null value or a throwing hide
# leaves the entry already gone. Between
# announce (626) and formatIcons (736) in
# Java order.
static func source_ui_hide_follow_up_menu_state(menu_id: int, follow_up_menus: Dictionary, hide_throws: bool) -> Dictionary:
	var ops: Array = [["contains_key", menu_id]]
	var menus: Dictionary = follow_up_menus.duplicate()
	var result := {"ops": ops, "menus": menus, "present": false, "removed": false, "hide_called": false, "hidden": false, "thrown_error": null, "thrown_stage": null}
	if not follow_up_menus.has(menu_id):
		return result
	result["present"] = true
	var dialog: Variant = follow_up_menus[menu_id]
	menus.erase(menu_id)
	result["removed"] = true
	ops.append(["remove", menu_id])
	result["hide_called"] = true
	ops.append(["hide", dialog])
	if dialog == null:
		result["thrown_error"] = "NullPointerException"
		result["thrown_stage"] = "hide"
		return result
	if hide_throws:
		result["thrown_error"] = "hide_throw"
		result["thrown_stage"] = "hide"
		return result
	result["hidden"] = true
	return result

# UI.formatIcons(String) (N2641, UI.java:736-760):
#     public static String formatIcons(String s){
#         if(!s.contains(":")) return s;
#         ...
#         return changed ? buffer.toString() : s;
#     }
# Tokenizer over ":" -- even tokens are literal text, odd tokens
# are icon candidates looked up in Iconc.codes, with a Fonts
# unicode-name fallback; an unmatched candidate is written back
# with its ":" and the next token is still tried as a candidate
# (checkIcon stays true). Both lookup tables travel precomputed
# (icon_codes: token -> char code, unicode_strs: token -> String).
# Java String.split(":") drops trailing empty strings; GDScript
# String.split keeps them, so trailing empties are trimmed before
# the loop. After hasAnnouncement (616) in Java order.
static func source_ui_format_icons_state(s: String, icon_codes: Dictionary, unicode_strs: Dictionary) -> Dictionary:
	if not s.contains(":"):
		return {"formatted": s}
	var buffer: String = ""
	var changed: bool = false
	var check_icon: bool = false
	var raw_tokens: PackedStringArray = s.split(":")
	var end: int = raw_tokens.size()
	while end > 0 and raw_tokens[end - 1] == "":
		end -= 1
	for i in range(end):
		var token: String = raw_tokens[i]
		if check_icon:
			if icon_codes.has(token):
				buffer += String.chr(int(icon_codes[token]))
				changed = true
				check_icon = false
			elif unicode_strs.has(token):
				buffer += String(unicode_strs[token])
				changed = true
				check_icon = false
			else:
				buffer += ":" + token
		else:
			buffer += token
			check_icon = true
	return {"formatted": buffer if changed else s}

# UI.formatTime(float) (N2641, UI.java:767-775):
#     public static String formatTime(float ticks){
#         int seconds = (int)(ticks / 60);
#         if(seconds < 60) return "0:" + (seconds < 10 ? "0" : "") + seconds;
#         ...
#         return hours + ":" + ... + ":" + ...;
#     }
# Pure arithmetic on ticks. Java (int) truncates toward zero,
# as does GD int(); Java int division/modulo and GDScript int
# division/modulo agree (truncate toward zero, % takes the
# dividend sign). Negative ticks are NOT clamped. After
# formatIcons (736) in Java order.
static func source_ui_format_time_state(ticks: float) -> Dictionary:
	var seconds: int = int(ticks / 60.0)
	if seconds < 60:
		return {"formatted": "0:" + ("0" if seconds < 10 else "") + str(seconds)}
	var minutes: int = seconds / 60
	var mod_sec: int = seconds % 60
	if minutes < 60:
		return {"formatted": str(minutes) + ":" + ("0" if mod_sec < 10 else "") + str(mod_sec)}
	var hours: int = minutes / 60
	var mod_minute: int = minutes % 60
	return {"formatted": str(hours) + ":" + ("0" if mod_minute < 10 else "") + str(mod_minute) + ":" + ("0" if mod_sec < 10 else "") + str(mod_sec)}

# UI.formatAmount(long) (N2641, UI.java:781-796):
#     public static String formatAmount(long number){
#         if(number == Long.MAX_VALUE) return "∞";
#         if(number == Long.MIN_VALUE) return "-∞";
#         ...
#     }
# Strings.fixed (arc) is precomputed per magnitude and travels
# as fixed_text; the bundle suffixes billions/millions/thousands
# (UI.java:181-183) travel as precomputed strings. GD int is
# 64-bit, so Long.MAX_VALUE / Long.MIN_VALUE are exact; the MIN
# literal is written as -9223372036854775807 - 1. Note the 10_000
# branch uses the SIGNED number / 1000 (UI.java:793), not mag.
# After formatTime (767) in Java order.
static func source_ui_format_amount_state(number: int, fixed_text: String, billions_text: String, millions_text: String, thousands_text: String) -> Dictionary:
	if number == 9223372036854775807:
		return {"formatted": "∞"}
	if number == -9223372036854775807 - 1:
		return {"formatted": "-∞"}
	var mag: int = absi(number)
	var sign: String = "-" if number < 0 else ""
	if mag >= 1000000000:
		return {"formatted": sign + fixed_text + "[gray]" + billions_text + "[]"}
	if mag >= 1000000:
		return {"formatted": sign + fixed_text + "[gray]" + millions_text + "[]"}
	if mag >= 10000:
		return {"formatted": str(number / 1000) + "[gray]" + thousands_text + "[]"}
	if mag >= 1000:
		return {"formatted": sign + fixed_text + "[gray]" + thousands_text + "[]"}
	return {"formatted": str(number)}

# UI.roundAmount(int) (N2641, UI.java:801-816):
#     public static int roundAmount(int number){
#         if(number >= 1_000_000_000){
#             return Mathf.round(number, 100_000_000);
#         } ...
#     }
# Arc Mathf.round(int, int) is (value / step) * step -- TRUNCATING
# integer division, not nearest rounding (Mathf.java:504-506).
# GD int division truncates toward zero the same way. All
# rounding branches take number >= 10, so inputs are never
# negative here. After formatAmount (781) in Java order.
static func source_ui_round_amount_state(number: int) -> Dictionary:
	if number >= 1000000000:
		return {"rounded": (number / 100000000) * 100000000}
	if number >= 1000000:
		return {"rounded": (number / 100000) * 100000}
	if number >= 10000:
		return {"rounded": (number / 1000) * 1000}
	if number >= 1000:
		return {"rounded": (number / 100) * 100}
	if number >= 100:
		return {"rounded": (number / 100) * 100}
	if number >= 10:
		return {"rounded": (number / 10) * 10}
	return {"rounded": number}
