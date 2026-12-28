
extends Node

const state := preload("res://src/game/SourceUIState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"mobile": false, "font_count": 3, "outline_throws": false, "def_throws": false, "get_all_fonts_throws": false, "add_processor_throws": false, "insets": [1, 2, 3, 4], "insets_throws": false, "edge_padding": 10, "scl_factor": 2.0, "settings_throws": false, "graphics_width": 800, "graphics_height": 600, "margins": {"left": 0, "right": 0, "top": 0, "bottom": 0}, "load_throws_stage": null, "tooltips_throws": false, "initial_offset_y": 19.0, "cursor_throws_at": null, "invoke_text_provider": false, "tooltip_text": null, "invoke_error_handler": false, "invoke_clicked": false}
	d.merge(over, true)
	return state.source_ui_load_sync_state(d["mobile"], d["font_count"], d["outline_throws"], d["def_throws"], d["get_all_fonts_throws"], d["add_processor_throws"], d["insets"], d["insets_throws"], d["edge_padding"], d["scl_factor"], d["settings_throws"], d["graphics_width"], d["graphics_height"], d["margins"], d["load_throws_stage"], d["tooltips_throws"], d["initial_offset_y"], d["cursor_throws_at"], d["invoke_text_provider"], d["tooltip_text"], d["invoke_error_handler"], d["invoke_clicked"])


func _op_names(r: Dictionary) -> Array:
	var names: Array = []
	for op in r.get("ops"):
		names.append(op[0])
	return names


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["full_desktop_order_and_state"] = _op_names(r1) == ["fonts_outline_markup", "fonts_def_markup", "fonts_def_owns_texture", "assets_get_all_fonts", "fonts_set_use_integer_positions", "scene_create_assign", "input_add_processor", "update_margins", "tex_load", "icon_load", "styles_load", "tex_load_styles", "fonts_load_content_icons", "dialog_set_show_action", "dialog_set_hide_action", "tooltips_animations", "tooltips_text_provider_register", "settings_set_error_handler", "click_listener_clicked_register", "fonts_cursor_scale", "graphics_new_cursor", "fonts_cursor_scale", "graphics_new_cursor", "fonts_cursor_scale", "graphics_new_cursor", "fonts_cursor_scale", "graphics_new_cursor"] and r1.get("outline_markup_enabled") == true and r1.get("def_markup_enabled") == true and r1.get("def_owns_texture") == false and r1.get("fonts_integer_positions") == 3 and r1.get("scene_assigned") == true and r1.get("processor_added") == true and r1.get("margins") == {"left": 21, "right": 22, "top": 3, "bottom": 4} and r1.get("custom_padding") == 20 and r1.get("portrait") == false and r1.get("loads_completed") == ["tex_load", "icon_load", "styles_load", "tex_load_styles", "fonts_load_content_icons"] and r1.get("show_action") == ["sequence", [["alpha", 0.0], ["fade_in", 0.1]]] and r1.get("hide_action") == ["sequence", [["fade_out", 0.1]]] and r1.get("tooltips_animations") == false and r1.get("offset_y") == 19.0 and r1.get("cursors") == {"drill": 1, "unload": 1, "target": 1, "repair": 1} and r1.get("thrown_error") == null
	var r2 := _run({"mobile": true, "initial_offset_y": 139.0})
	proof["mobile_offset_accumulates_scl"] = r2.get("offset_y") == 259.0 and r2.get("ops")[17] == ["tooltips_offset_y_add", 120.0, 259.0] and _op_names(r2).size() == 28
	var r3a := _run({"outline_throws": true})
	var r3b := _run({"def_throws": true})
	var r3c := _run({"get_all_fonts_throws": true, "font_count": 7})
	var r3d := _run({"add_processor_throws": true})
	proof["early_throw_stages_keep_prior_ops"] = r3a.get("thrown_stage") == "fonts_outline" and r3a.get("outline_markup_enabled") == false and _op_names(r3a) == ["fonts_outline_markup"] and r3b.get("thrown_stage") == "fonts_def" and r3b.get("outline_markup_enabled") == true and r3b.get("def_owns_texture") == null and r3c.get("thrown_stage") == "assets_get_all_fonts" and r3c.get("fonts_integer_positions") == 0 and r3c.get("scene_assigned") == false and r3d.get("thrown_stage") == "input_add_processor" and r3d.get("scene_assigned") == true and r3d.get("processor_added") == false and r3d.get("update_margins_called") == false
	var r4 := _run({"insets": [5, 6]})
	proof["update_margins_callee_throw_after_scene"] = r4.get("thrown_stage") == "update_margins" and r4.get("callee_thrown_stage") == "insets_index" and r4.get("thrown_error") == "ArrayIndexOutOfBoundsException" and r4.get("scene_assigned") == true and r4.get("processor_added") == true and r4.get("margins") == {"left": 5, "right": 6, "top": 0, "bottom": 0} and r4.get("loads_completed") == [] and not _op_names(r4).has("tex_load")
	var r5a := _run({"load_throws_stage": "tex_load"})
	var r5b := _run({"load_throws_stage": "styles_load"})
	var r5c := _run({"load_throws_stage": "fonts_load_content_icons"})
	proof["load_stage_throws_stop_later_loads"] = r5a.get("thrown_stage") == "tex_load" and r5a.get("loads_completed") == [] and r5a.get("show_action") == null and r5b.get("thrown_stage") == "styles_load" and r5b.get("loads_completed") == ["tex_load", "icon_load"] and not _op_names(r5b).has("tex_load_styles") and r5c.get("loads_completed") == ["tex_load", "icon_load", "styles_load", "tex_load_styles"] and r5c.get("text_provider_registered") == false
	var r6a := _run({"tooltips_throws": true, "mobile": true})
	var r6b := _run({"cursor_throws_at": "target"})
	proof["tooltips_and_cursor_throw_asymmetry"] = r6a.get("thrown_stage") == "tooltips" and r6a.get("show_action") != null and r6a.get("tooltips_animations") == null and r6a.get("text_provider_registered") == false and r6a.get("offset_y") == 19.0 and r6a.get("error_handler_registered") == false and r6b.get("thrown_stage") == "graphics_new_cursor_target" and r6b.get("cursors") == {"drill": 1, "unload": 1} and r6b.get("clicked_registered") == true and _op_names(r6b).count("fonts_cursor_scale") == 3
	var r7 := _run({"invoke_text_provider": true, "tooltip_text": "hello", "invoke_error_handler": true, "invoke_clicked": true})
	proof["lambda_events_text_error_clicked"] = r7.get("ops").slice(-4) == [["tooltip_create", "hello", "black8", 4.0], ["log_err"], ["app_post_show_error_message", "Failed to access local storage.\nSettings will not be saved."], ["sounds_ui_button_play"]] and r7.get("thrown_error") == null
	var r8a := _run({"load_throws_stage": "icon_load", "invoke_text_provider": true, "invoke_error_handler": true, "invoke_clicked": true})
	var r8b := _run({"cursor_throws_at": "drill", "invoke_clicked": true, "invoke_error_handler": true})
	proof["lambda_events_unregistered_never_fire"] = not _op_names(r8a).has("tooltip_create") and not _op_names(r8a).has("log_err") and not _op_names(r8a).has("sounds_ui_button_play") and r8a.get("thrown_stage") == "icon_load" and _op_names(r8b).slice(-3) == ["log_err", "app_post_show_error_message", "sounds_ui_button_play"] and r8b.get("cursors") == {}
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08UI_LOAD_SYNC_PROOF " + JSON.stringify(proof))
	get_tree().quit()
