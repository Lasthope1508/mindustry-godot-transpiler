extends Node

const state := preload("res://src/game/SourceGameHeadlessState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"assets_present": true, "saves_update_throws": false, "assets_update_throw_kind": "none", "input_update_state_throws": false, "sound_update_throws": false, "key_fullscreen": false, "settings_fullscreen": false, "settings_get_fullscreen_throws": false, "set_fullscreen_throws": false, "settings_put_fullscreen_throws": false, "player_x": 5.0, "player_y": 6.0, "player_set_throws": false, "player_dead": false, "player_unit_present": true, "unit_kill_throws": false, "camera_x": 10.0, "camera_y": 20.0, "unit_width": 800.0, "unit_height": 400.0, "unit_width_throws": false, "unit_height_throws": false, "state_name": "playing", "input_update_throws": false, "input_update_select_throws": false, "indicators_update_throws": false, "timer_get": false, "timer_get_throws": false, "update_rpc_throws": false, "core_present": true, "core_lookup_throws": false, "net_client": false, "is_campaign": true, "core_items": ["copper", "lead"], "core_items_each_throw_index": -1, "background_paused": false, "settings_backgroundpause": true, "settings_get_backgroundpause_throws": false, "net_active": false, "pause_disabled": false, "renderer_cutscene": false, "key_pause": false, "after_game_over": false, "scene_has_dialog": false, "scene_has_keyboard": false, "restart_shown": false, "show_pause_disabled_throws": false, "state_set_throws": false, "key_menu": false, "minimap_shown": false, "chat_shown": false, "chat_hide_throws": false, "paused_shown": false, "paused_show_throws": false, "mobile": false, "key_screenshot": false, "scene_has_field": false, "take_screenshot_throws": false, "time_update_throws": false, "root_children": ["element"], "key_back": false, "platform_hide_throws": false}
	d.merge(over, true)
	return state.source_control_update_state(d["assets_present"], d["saves_update_throws"], d["assets_update_throw_kind"], d["input_update_state_throws"], d["sound_update_throws"], d["key_fullscreen"], d["settings_fullscreen"], d["settings_get_fullscreen_throws"], d["set_fullscreen_throws"], d["settings_put_fullscreen_throws"], d["player_x"], d["player_y"], d["player_set_throws"], d["player_dead"], d["player_unit_present"], d["unit_kill_throws"], d["camera_x"], d["camera_y"], d["unit_width"], d["unit_height"], d["unit_width_throws"], d["unit_height_throws"], d["state_name"], d["input_update_throws"], d["input_update_select_throws"], d["indicators_update_throws"], d["timer_get"], d["timer_get_throws"], d["update_rpc_throws"], d["core_present"], d["core_lookup_throws"], d["net_client"], d["is_campaign"], d["core_items"], d["core_items_each_throw_index"], d["background_paused"], d["settings_backgroundpause"], d["settings_get_backgroundpause_throws"], d["net_active"], d["pause_disabled"], d["renderer_cutscene"], d["key_pause"], d["after_game_over"], d["scene_has_dialog"], d["scene_has_keyboard"], d["restart_shown"], d["show_pause_disabled_throws"], d["state_set_throws"], d["key_menu"], d["minimap_shown"], d["chat_shown"], d["chat_hide_throws"], d["paused_shown"], d["paused_show_throws"], d["mobile"], d["key_screenshot"], d["scene_has_field"], d["take_screenshot_throws"], d["time_update_throws"], d["root_children"], d["key_back"], d["platform_hide_throws"])


func _op_names(r: Dictionary) -> Array:
	var names: Array = []
	for op in r.get("ops"):
		names.append(op[0])
	return names


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({"assets_present": false, "key_fullscreen": true})
	proof["assets_null_early_return"] = r1.get("returned_early") == true and r1.get("ops") == [] and r1.get("state_name") == "playing" and r1.get("thrown_stage") == null
	var r2a := _run({"assets_update_throw_kind": "exception", "key_fullscreen": true, "settings_fullscreen": true})
	var r2b := _run({"assets_update_throw_kind": "error"})
	var r2c := _run({"key_fullscreen": true, "set_fullscreen_throws": true})
	proof["saves_assets_exception_error_fullscreen"] = r2a.get("assets_exception_ignored") == true and r2a.get("settings_fullscreen") == false and _op_names(r2a).slice(0, 6) == ["saves_update", "assets_update", "input_update_state", "sound_update", "set_fullscreen", "settings_put_fullscreen"] and r2a.get("ops")[4] == ["set_fullscreen", false] and r2b.get("thrown_stage") == "assets_update" and _op_names(r2b) == ["saves_update", "assets_update"] and r2c.get("thrown_stage") == "set_fullscreen" and r2c.get("settings_fullscreen") == false
	var r3a := _run({"player_x": NAN, "camera_x": NAN, "camera_y": NAN})
	var r3b := _run({"player_y": NAN, "player_dead": true})
	var r3c := _run({"player_x": NAN, "player_unit_present": false})
	proof["nan_player_camera"] = r3a.get("player_x") == 0.0 and r3a.get("player_y") == 0.0 and r3a.get("camera_x") == 400.0 and r3a.get("camera_y") == 200.0 and not r3a.get("evaluated").has("player_y_read") and _op_names(r3a).has("unit_kill") and r3b.get("evaluated").has("player_y_read") and not _op_names(r3b).has("unit_kill") and r3c.get("thrown_stage") == "player_unit" and r3c.get("player_x") == 0.0
	var r4a := _run({"timer_get": true})
	var r4b := _run({"state_name": "paused", "net_client": true})
	var r4c := _run({"core_present": false})
	var r4d := _run({"core_items_each_throw_index": 1})
	proof["game_branch_unlock_rpc_indicators"] = _op_names(r4a).slice(4, 10) == ["input_update", "input_update_select_quadtree", "indicators_update", "timer_get", "update_rpc", "core_lookup"] and r4a.get("ops")[7] == ["timer_get", 0, 300] and r4a.get("unlocked") == ["copper", "lead"] and not _op_names(r4b).has("indicators_update") and r4b.get("unlocked") == [] and not r4b.get("evaluated").has("unlock_core_present") and r4c.get("evaluated").has("unlock_core_present") and not r4c.get("evaluated").has("unlock_is_campaign") and r4d.get("unlocked") == ["copper"] and r4d.get("thrown_stage") == "core_items_each"
	var r5a := _run({"background_paused": true})
	var r5b := _run({"state_name": "paused", "renderer_cutscene": true})
	var r5c := _run({"key_pause": true})
	var r5d := _run({"key_pause": true, "pause_disabled": true})
	var r5e := _run({"key_pause": true, "scene_has_dialog": true})
	proof["background_cutscene_pause_key"] = r5a.get("state_name") == "paused" and r5b.get("state_name") == "playing" and r5c.get("state_name") == "paused" and r5d.get("state_name") == "playing" and _op_names(r5d).has("show_pause_disabled") and r5e.get("state_name") == "playing" and r5e.get("evaluated").has("pause_has_dialog") and not r5e.get("evaluated").has("pause_has_keyboard")
	var r6a := _run({"state_name": "paused", "key_pause": true, "after_game_over": true})
	var r6b := _run({"key_menu": true, "chat_shown": true})
	var r6c := _run({"key_menu": true})
	var r6d := _run({"key_screenshot": true})
	var r6e := _run({"key_screenshot": true, "mobile": true})
	proof["after_game_over_menu_screenshot"] = r6a.get("state_name") == "paused" and not r6a.get("evaluated").has("pause_cutscene") and _op_names(r6b).has("chat_hide") and not _op_names(r6b).has("paused_show") and _op_names(r6c).has("paused_show") and r6c.get("state_name") == "paused" and _op_names(r6d).has("take_map_screenshot") and not _op_names(r6e).has("take_map_screenshot") and not r6e.get("evaluated").has("screenshot_key")
	var r7a := _run({"state_name": "menu", "key_back": true})
	var r7b := _run({"state_name": "menu", "key_back": true, "root_children": ["element", "dialog"]})
	var r7c := _run({"state_name": "menu", "key_back": true, "root_children": []})
	proof["menu_branch_back_chain"] = _op_names(r7a).slice(-2) == ["time_update", "platform_hide"] and not _op_names(r7b).has("platform_hide") and not r7b.get("evaluated").has("back_key") and not _op_names(r7c).has("platform_hide") and not r7c.get("evaluated").has("back_peek_dialog")
	var r8a := _run({"saves_update_throws": true})
	var r8b := _run({"input_update_throws": true})
	var r8c := _run({"take_screenshot_throws": true, "key_screenshot": true})
	proof["stage_throws_cut_rest"] = r8a.get("thrown_stage") == "saves_update" and _op_names(r8a) == ["saves_update"] and r8b.get("thrown_stage") == "input_update" and not _op_names(r8b).has("indicators_update") and r8c.get("thrown_stage") == "take_map_screenshot"
	var matches := true
	for key in proof:
		if proof[key] != true:
			matches = false
	proof["matches"] = matches
	print("C_08CONTROL_UPDATE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
