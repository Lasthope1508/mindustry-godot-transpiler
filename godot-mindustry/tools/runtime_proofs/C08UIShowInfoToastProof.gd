extends Node

const state := preload("res://src/game/SourceUIState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"info": "@toast.key", "duration": 10.0, "bundle_texts": {"toast.key": "Toasted!"}, "cinfo": {"visible": true, "pref_height": 100.0}, "scl_factor": 2.0, "is_menu": false, "last_announcement": "old_table", "scene_add_throws": false, "menu_at_update": false}
	d.merge(over, true)
	return state.source_ui_show_info_toast_state(d["info"], d["duration"], d["bundle_texts"], d["cinfo"], d["scl_factor"], d["is_menu"], d["last_announcement"], d["scene_add_throws"], d["menu_at_update"])


func _op_names(r: Dictionary) -> Array:
	var names: Array = []
	for op in r.get("ops"):
		names.append(op[0])
	return names


func _f32(v: float) -> float:
	return PackedFloat32Array([v])[0]


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["setup_ops_order_update_before_actions_margin_scene_add_assign"] = _op_names(r1) == ["find_coreinfo", "table_create", "touchable", "set_fill_parent", "margin_top", "update_register", "actions", "top", "inner_table", "scene_add", "last_announcement_assign"] and r1.get("margin_applied") == true and r1.get("margin_top") == 25.0 and r1.get("is_menu_read") == true and r1.get("update_registered") == true and r1.get("added_to_scene") == true and r1.get("last_announcement_assigned") == true and r1.get("last_announcement") == r1.get("table") and r1.get("table").get("touchable") == "disabled" and r1.get("table").get("fill_parent") == true and r1.get("info_display") == "Toasted!"
	var r2 := _run({"cinfo": null})
	proof["cinfo_null_npe_after_table_setup_no_update_no_assign"] = r2.get("thrown_error") == "NullPointerException" and r2.get("thrown_stage") == "cinfo_visible" and _op_names(r2) == ["find_coreinfo", "table_create", "touchable", "set_fill_parent"] and r2.get("update_registered") == false and r2.get("added_to_scene") == false and r2.get("last_announcement") == "old_table" and r2.get("last_announcement_assigned") == false and r2.get("is_menu_read") == false
	var r3 := _run({"cinfo": {"visible": false, "pref_height": 100.0}, "is_menu": true})
	var r3b := _run({"is_menu": true})
	proof["cinfo_hidden_short_circuits_menu_no_margin_still_toast"] = r3.get("is_menu_read") == false and r3.get("margin_applied") == false and r3.get("margin_top") == null and r3.get("added_to_scene") == true and r3.get("last_announcement_assigned") == true and not _op_names(r3).has("margin_top") and r3b.get("is_menu_read") == true and r3b.get("margin_applied") == false and r3b.get("added_to_scene") == true
	var r4 := _run({"duration": 7.0})
	var r4b := _run({"duration": -5.0})
	var r4c := _run({"duration": NAN})
	var r4d := _run({"duration": INF})
	proof["delay_fade_float32_split_negative_nan_inf"] = r4.get("delay_duration") == _f32(_f32(7.0) * _f32(0.9)) and r4.get("fade_duration") == _f32(_f32(7.0) * _f32(0.1)) and r4.get("ops")[6] == ["actions", ["delay", r4.get("delay_duration")], ["fade_out", r4.get("fade_duration"), "fade"], ["remove"]] and r4b.get("delay_duration") == _f32(_f32(-5.0) * _f32(0.9)) and r4b.get("fade_duration") < 0.0 and r4b.get("added_to_scene") == true and is_nan(r4c.get("delay_duration")) and is_nan(r4c.get("fade_duration")) and is_inf(r4d.get("delay_duration")) and is_inf(r4d.get("fade_duration"))
	var r5 := _run({"info": null})
	var r5b := _run({"info": "$toast.key"})
	var r5c := _run({"info": "@missing.key", "bundle_texts": {}})
	proof["inner_black3_margin4_outline_pad_top10_null_bundle"] = r1.get("table").get("background") == "black3" and r1.get("table").get("inner_margin") == 4 and r1.get("table").get("label_style") == "outline_label" and r1.get("table").get("pad_top") == 10 and r1.get("ops")[8] == ["inner_table", "black3", 4, "Toasted!", "outline_label", 10] and r5.get("info_display") == "" and r5.get("thrown_error") == null and r5.get("added_to_scene") == true and r5b.get("info_display") == "Toasted!" and r5c.get("info_display") == "@missing.key"
	var r6 := _run({"menu_at_update": true})
	var r6b := _run({})
	proof["update_lambda_removes_in_menu_announcement_kept"] = r6.get("table_removed_by_update") == true and r6.get("table").get("parent") == null and r6.get("last_announcement") == r6.get("table") and r6.get("last_announcement_assigned") == true and _op_names(r6).has("update_remove") and r6b.get("table_removed_by_update") == false and r6b.get("table").get("parent") == "scene"
	var r7 := _run({"scene_add_throws": true})
	proof["scene_add_throw_keeps_old_last_announcement"] = r7.get("thrown_error") == "callee_throw" and r7.get("thrown_stage") == "scene_add" and r7.get("added_to_scene") == false and r7.get("last_announcement") == "old_table" and r7.get("last_announcement_assigned") == false and r7.get("update_registered") == true and not _op_names(r7).has("last_announcement_assign")
	var r8 := _run({"info": "second"})
	proof["new_toast_overwrites_without_removing_old"] = r8.get("last_announcement") == r8.get("table") and typeof(r8.get("last_announcement")) == TYPE_DICTIONARY and r8.get("old_toast_removed") == false and r8.get("info_display") == "second" and not _op_names(r8).has("old_toast_remove")
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08UI_SHOW_INFO_TOAST_PROOF " + JSON.stringify(proof))
	get_tree().quit()
