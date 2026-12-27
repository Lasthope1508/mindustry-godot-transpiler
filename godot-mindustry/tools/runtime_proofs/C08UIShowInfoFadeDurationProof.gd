extends Node

const state := preload("res://src/game/SourceUIState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"info": "@fade.key", "duration": 7.0, "bundle_texts": {"fade.key": "Fading!"}, "cinfo": {"visible": true, "pref_height": 100.0}, "scl_factor": 2.0, "is_menu": false, "last_announcement": "old_table"}
	d.merge(over, true)
	return state.source_ui_show_info_fade_duration_state(d["info"], d["duration"], d["bundle_texts"], d["cinfo"], d["scl_factor"], d["is_menu"], d["last_announcement"])


func _op_names(r: Dictionary) -> Array:
	var names: Array = []
	for op in r.get("ops"):
		names.append(op[0])
	return names


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["setup_ops_order_margin_applied_scene_add"] = _op_names(r1) == ["find_coreinfo", "table_create", "touchable", "set_fill_parent", "margin_top", "actions", "top", "add_text", "scene_add"] and r1.get("margin_applied") == true and r1.get("margin_top") == 25.0 and r1.get("is_menu_read") == true and r1.get("added_to_scene") == true and r1.get("table").get("touchable") == "disabled" and r1.get("table").get("fill_parent") == true and r1.get("table").get("margin_top") == 25.0 and r1.get("info_display") == "Fading!" and r1.get("duration") == 7.0
	var r2 := _run({"cinfo": null})
	proof["cinfo_null_npe_after_table_setup"] = r2.get("thrown_error") == "NullPointerException" and r2.get("thrown_stage") == "cinfo_visible" and _op_names(r2) == ["find_coreinfo", "table_create", "touchable", "set_fill_parent"] and r2.get("added_to_scene") == false and r2.get("margin_applied") == false and r2.get("is_menu_read") == false and r2.get("table").get("margin_top") == null
	var r3 := _run({"cinfo": {"visible": false, "pref_height": 100.0}, "is_menu": true})
	proof["cinfo_hidden_short_circuits_menu_no_margin"] = r3.get("is_menu_read") == false and r3.get("margin_applied") == false and r3.get("margin_top") == null and r3.get("added_to_scene") == true and not _op_names(r3).has("margin_top")
	var r4 := _run({"is_menu": true})
	proof["menu_visible_no_margin_menu_read"] = r4.get("is_menu_read") == true and r4.get("margin_applied") == false and r4.get("margin_top") == null and r4.get("added_to_scene") == true and r4.get("thrown_error") == null
	var r5 := _run({"cinfo": {"visible": true, "pref_height": 1.0}, "scl_factor": 3.0})
	var r5b := _run({"scl_factor": 0.0})
	var r5c := _run({"cinfo": {"visible": true, "pref_height": -100.0}})
	proof["margin_float32_division_unclamped"] = r5.get("margin_top") == PackedFloat32Array([PackedFloat32Array([1.0 / 3.0])[0] / 2.0])[0] and is_inf(r5b.get("margin_top")) and r5b.get("margin_top") > 0.0 and r5c.get("margin_top") == -25.0
	var r6 := _run({"duration": -1.5})
	var r6b := _run({"duration": NAN})
	proof["duration_forwarded_verbatim_negative_nan"] = r6.get("duration") == -1.5 and r6.get("added_to_scene") == true and is_nan(r6b.get("duration")) and r6b.get("added_to_scene") == true and r6.get("ops")[5] == ["actions", ["fade_out", -1.5, "fade"], ["remove"]]
	var r7 := _run({"info": null})
	var r7b := _run({"info": "$fade.key"})
	var r7c := _run({"info": "@missing.key", "bundle_texts": {}})
	proof["null_info_and_bundle_label_resolution"] = r7.get("info_display") == "" and r7.get("thrown_error") == null and r7.get("added_to_scene") == true and r7b.get("info_display") == "Fading!" and r7c.get("info_display") == "@missing.key"
	var r8 := _run({})
	proof["no_last_announcement_no_update_registered"] = r8.get("last_announcement") == "old_table" and r8.get("last_announcement_assigned") == false and r8.get("update_registered") == false and not _op_names(r8).has("update_register") and not _op_names(r8).has("last_announcement_assign")
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08UI_SHOW_INFO_FADE_DURATION_PROOF " + JSON.stringify(proof))
	get_tree().quit()
