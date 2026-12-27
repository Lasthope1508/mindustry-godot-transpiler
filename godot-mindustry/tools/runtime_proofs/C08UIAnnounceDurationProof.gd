extends Node

const state := preload("res://src/game/SourceUIState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"text": "@announce.key", "duration": 2.0, "bundle_texts": {"announce.key": "Hello!"}, "width": 800, "height": 600, "is_menu": false, "hud_shown": true, "last_announcement": "old_table", "event": "none"}
	d.merge(over, true)
	return state.source_ui_announce_duration_state(d["text"], d["duration"], d["bundle_texts"], d["width"], d["height"], d["is_menu"], d["hud_shown"], d["last_announcement"], d["event"])


func _op_names(r: Dictionary) -> Array:
	var names: Array = []
	for op in r.get("ops"):
		names.append(op[0])
	return names


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["setup_ops_act_before_add_last_overwrites_old"] = _op_names(r1) == ["table_create", "touchable", "margin", "add_text", "update_register", "actions", "pack", "act", "fade_out_tick", "update_run", "set_position", "to_front", "scene_add", "last_announcement_assign"] and r1.get("added_to_scene") == true and r1.get("last_announcement") == "announcement_table" and r1.get("previous_last_announcement") == "old_table" and r1.get("old_announcement_removed") == false and r1.get("table").get("style") == "black3" and r1.get("table").get("margin_raw") == 8.0 and r1.get("duration") == 2.0 and abs(r1.get("alpha_after_act") - 0.99999375) < 0.0000001
	var r2 := _run({})
	proof["act_update_positions_center_to_front"] = r2.get("update_ran_during_act") == true and r2.get("position") == [400.0, 300.0, "center", 1] and r2.get("hud_read_during_act") == true and r2.get("remove_attempted_before_add") == false and r2.get("fade_complete_before_add") == false
	var r3 := _run({"is_menu": true, "hud_shown": null})
	proof["menu_short_circuits_hud_remove_attempted_then_added"] = r3.get("hud_read_during_act") == false and r3.get("remove_attempted_before_add") == true and r3.get("thrown_error") == null and r3.get("added_to_scene") == true and r3.get("last_announcement") == "announcement_table"
	var r4 := _run({"hud_shown": false})
	proof["hud_hidden_remove_attempted_before_add"] = r4.get("hud_read_during_act") == true and r4.get("remove_attempted_before_add") == true and r4.get("added_to_scene") == true and r4.get("removed") == false
	var r5 := _run({"hud_shown": null})
	proof["hud_null_npe_during_act_never_added"] = r5.get("thrown_error") == "NullPointerException" and r5.get("thrown_stage") == "act_update_hudfrag" and r5.get("added_to_scene") == false and r5.get("last_announcement") == "old_table" and r5.get("position") == [400.0, 300.0, "center", 1] and _op_names(r5).slice(-2) == ["set_position", "to_front"]
	var r6 := _run({"duration": 0.05})
	var r6b := _run({"duration": -1.0})
	proof["short_duration_fade_and_remove_action_before_add"] = r6.get("fade_complete_before_add") == true and r6.get("remove_action_ran_before_add") == true and r6.get("alpha_after_act") == 0.0 and r6.get("added_to_scene") == true and r6b.get("fade_complete_before_add") == true and r6b.get("alpha_after_act") == 0.0 and r6b.get("duration") == -1.0
	var r7 := _run({"text": null})
	var r7b := _run({"text": "$announce.key"})
	var r7c := _run({"text": "@missing.key", "bundle_texts": {}})
	proof["null_text_and_bundle_label_resolution"] = r7.get("text_display") == "" and r7.get("thrown_error") == null and r7b.get("text_display") == "Hello!" and r7c.get("text_display") == "@missing.key" and _run({}).get("text_display") == "Hello!"
	var r8 := _run({"event": "update", "is_menu": true, "hud_shown": null})
	var r8b := _run({"event": "update", "hud_shown": false})
	var r8c := _run({"event": "update"})
	proof["event_update_removes_when_menu_or_hud_hidden"] = r8.get("removed") == true and r8.get("hud_read") == false and r8b.get("removed") == true and r8b.get("hud_read") == true and r8c.get("removed") == false and r8c.get("hud_read") == true
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08UI_ANNOUNCE_DURATION_PROOF " + JSON.stringify(proof))
	get_tree().quit()
