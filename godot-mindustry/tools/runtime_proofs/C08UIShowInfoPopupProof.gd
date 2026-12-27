extends Node

const state := preload("res://src/game/SourceUIState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"info": "@popup.key", "id": "p1", "duration": 5.0, "align": 10, "top": 1, "left": 2, "bottom": 3, "right": 4, "bundle_texts": {"popup.key": "Popped!"}, "popups": {"p1": "old_table", "other": "other_table"}, "scene_add_throws": false, "menu_at_update": false, "actions_expired": false, "replaced_before_event": false}
	d.merge(over, true)
	return state.source_ui_show_info_popup_state(d["info"], d["id"], d["duration"], d["align"], d["top"], d["left"], d["bottom"], d["right"], d["bundle_texts"], d["popups"], d["scene_add_throws"], d["menu_at_update"], d["actions_expired"], d["replaced_before_event"])


func _op_names(r: Dictionary) -> Array:
	var names: Array = []
	for op in r.get("ops"):
		names.append(op[0])
	return names


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["show_ops_put_before_old_remove_align_pad_scene_add"] = _op_names(r1) == ["table_create", "popups_put", "old_table_remove", "set_fill_parent", "touchable", "update_register", "actions", "align", "inner_table", "scene_add"] and r1.get("popups").get("p1") == r1.get("table") and r1.get("popups").get("other") == "other_table" and r1.get("old_table_removed") == true and r1.get("popup_registered") == true and r1.get("update_registered") == true and r1.get("added_to_scene") == true and r1.get("table").get("fill_parent") == true and r1.get("table").get("touchable") == "disabled" and r1.get("table").get("parent") == "scene" and r1.get("info_display") == "Popped!" and r1.get("ops")[7] == ["align", 10] and r1.get("ops")[8] == ["inner_table", "black3", 4, "Popped!", "outline_label", [1, 2, 3, 4]]
	var r2 := _run({"info": null})
	proof["delete_leg_removes_by_id_then_table_no_create"] = _op_names(r2) == ["popups_remove", "table_remove"] and r2.get("deleted_table") == "old_table" and r2.get("deleted_table_removed") == true and not r2.get("popups").has("p1") and r2.get("popups").get("other") == "other_table" and r2.get("table") == null and r2.get("popup_registered") == false and r2.get("added_to_scene") == false and r2.get("thrown_error") == null
	var r3 := _run({"info": null, "id": null})
	var r3b := _run({"info": null, "id": "missing"})
	proof["delete_null_id_npe_objectmap_missing_id_noop"] = r3.get("thrown_error") == "NullPointerException" and r3.get("thrown_stage") == "popups_remove_null_id" and _op_names(r3) == ["popups_remove"] and r3.get("popups").get("p1") == "old_table" and r3.get("deleted_table") == null and r3.get("deleted_table_removed") == false and _op_names(r3b) == ["popups_remove"] and r3b.get("deleted_table") == null and r3b.get("deleted_table_removed") == false and r3b.get("thrown_error") == null and r3b.get("popups").size() == 2
	var r4 := _run({"id": null})
	var r4b := _run({"id": null, "info": "second"})
	proof["anonymous_null_id_not_registered_still_shown"] = _op_names(r4) == ["table_create", "set_fill_parent", "touchable", "update_register", "actions", "align", "inner_table", "scene_add"] and r4.get("popup_registered") == false and r4.get("old_table_removed") == false and r4.get("popups").get("p1") == "old_table" and r4.get("added_to_scene") == true and r4b.get("added_to_scene") == true and r4b.get("popups").size() == 2
	var r5 := _run({"menu_at_update": true})
	var r5b := _run({"id": null, "menu_at_update": true})
	proof["update_lambda_menu_removes_table_and_evicts_id"] = r5.get("table_removed_by_update") == true and r5.get("mapping_evicted_by_update") == true and not r5.get("popups").has("p1") and r5.get("table").get("parent") == null and _op_names(r5).slice(10) == ["update_remove", "popups_remove_id"] and r1.get("table_removed_by_update") == false and r1.get("popups").has("p1") and r5b.get("table_removed_by_update") == true and r5b.get("mapping_evicted_by_update") == false and r5b.get("popups").get("p1") == "old_table"
	var r6 := _run({"actions_expired": true, "duration": -2.5, "align": 999, "top": -1, "left": 0, "bottom": 7, "right": -8})
	var r6b := _run({"actions_expired": true, "duration": NAN})
	proof["actions_delay_remove_run_evicts_duration_align_pad_verbatim"] = r6.get("ops")[6] == ["actions", ["delay", -2.5], ["remove"], ["run_remove_popup", "p1"]] and r6.get("duration") == -2.5 and r6.get("align") == 999 and r6.get("pad") == [-1, 0, 7, -8] and r6.get("table_removed_by_actions") == true and r6.get("mapping_evicted_by_run") == true and not r6.get("popups").has("p1") and _op_names(r6).slice(10) == ["actions_remove", "run_popups_remove_id"] and is_nan(r6b.get("duration")) and r6b.get("mapping_evicted_by_run") == true
	var r7 := _run({"menu_at_update": true, "replaced_before_event": true})
	var r7b := _run({"actions_expired": true, "replaced_before_event": true})
	proof["replaced_old_lambda_evicts_newer_mapping_by_id"] = r7.get("newer_mapping_evicted") == true and r7.get("mapping_evicted_by_update") == true and not r7.get("popups").has("p1") and r7.get("table_removed_by_update") == true and r7b.get("newer_mapping_evicted") == true and r7b.get("mapping_evicted_by_run") == true and not r7b.get("popups").has("p1") and r7b.get("table_removed_by_actions") == true
	var r8 := _run({"scene_add_throws": true, "menu_at_update": true, "actions_expired": true})
	var r8b := _run({"info": "@missing.key", "bundle_texts": {}})
	proof["scene_add_throw_map_new_old_removed_bundle"] = r8.get("thrown_error") == "callee_throw" and r8.get("thrown_stage") == "scene_add" and r8.get("added_to_scene") == false and r8.get("popups").get("p1") == r8.get("table") and typeof(r8.get("popups").get("p1")) == TYPE_DICTIONARY and r8.get("old_table_removed") == true and r8.get("table_removed_by_update") == false and r8.get("table_removed_by_actions") == false and r8b.get("info_display") == "@missing.key" and r8b.get("table").get("background") == "black3" and r8b.get("table").get("inner_margin") == 4 and r8b.get("table").get("label_style") == "outline_label"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08UI_SHOW_INFO_POPUP_PROOF " + JSON.stringify(proof))
	get_tree().quit()
