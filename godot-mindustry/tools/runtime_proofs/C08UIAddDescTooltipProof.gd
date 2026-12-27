extends Node

const state := preload("res://src/game/SourceUIState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"elem": "elem_a", "description": "@desc.key", "bundle_texts": {"desc.key": "Describe!"}, "existing_listeners": 2, "event": "none", "event_element": "elem_a", "element_pos": [30.0, 40.0], "element_height": 12.0, "event_x": 999.0, "event_y": 888.0}
	d.merge(over, true)
	return state.source_ui_add_desc_tooltip_state(d["elem"], d["description"], d["bundle_texts"], d["existing_listeners"], d["event"], d["event_element"], d["element_pos"], d["element_height"], d["event_x"], d["event_y"])


func _op_names(r: Dictionary) -> Array:
	var names: Array = []
	for op in r.get("ops"):
		names.append(op[0])
	return names


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({"description": null, "event": "set_container_position"})
	var r1b := _run({"elem": null, "description": null})
	proof["null_description_early_return_elem_untouched"] = r1.get("returned_early") == true and r1.get("ops") == [] and r1.get("tooltip") == null and r1.get("listener_added") == false and r1.get("listener_count") == 2 and r1.get("thrown_error") == null and r1b.get("returned_early") == true and r1b.get("thrown_error") == null
	var r2 := _run({"elem": null, "event": "set_container_position"})
	proof["null_elem_tooltip_built_then_npe"] = r2.get("thrown_error") == "NullPointerException" and r2.get("thrown_stage") == "add_listener" and r2.get("tooltip") != null and r2.get("tooltip").get("allow_mobile") == true and r2.get("listener_added") == false and r2.get("listener_count") == 2 and _op_names(r2).slice(-1) == ["allow_mobile"]
	var r3 := _run({})
	var r3b := _run({"existing_listeners": r3.get("listener_count")})
	proof["listener_added_no_dedupe_count"] = r3.get("listener_added") == true and r3.get("listener_count") == 3 and r3b.get("listener_count") == 4 and _op_names(r3).slice(-1) == ["add_listener"]
	var r4 := _run({})
	proof["tooltip_content_black8_margin_lightgray_bundle"] = r4.get("tooltip").get("background") == "black8" and r4.get("tooltip").get("margin_raw") == 4.0 and r4.get("tooltip").get("description") == "@desc.key" and r4.get("tooltip").get("description_display") == "Describe!" and r4.get("tooltip").get("color") == "light_gray"
	var r5 := _run({})
	proof["container_alpha_scale_touchable_allow_mobile"] = r5.get("tooltip").get("container_alpha") == 0.2 and r5.get("tooltip").get("container_scale") == 0.05 and r5.get("tooltip").get("container_touchable") == "disabled" and r5.get("tooltip").get("allow_mobile") == true and r5.get("tooltip").get("instant") == true
	var r6 := _run({"event": "set_container_position"})
	proof["set_container_position_ignores_xy_pack_first"] = r6.get("target_actor") == "elem_a" and r6.get("container_position") == [30.0, 40.0, "top_left", 10] and r6.get("container_origin") == [0.0, 12.0] and r6.get("packed_before_position") == true and _op_names(r6).slice(-5) == ["set_container_position", "local_to_stage_coordinates", "container_pack", "container_set_position", "container_set_origin"]
	var r7 := _run({"event": "set_container_position", "event_element": null})
	proof["set_container_position_null_element_npe"] = r7.get("thrown_error") == "NullPointerException" and r7.get("thrown_stage") == "local_to_stage_coordinates" and r7.get("target_actor") == null and r7.get("container_position") == null and r7.get("packed_before_position") == false and r7.get("listener_added") == true
	var r8 := _run({"description": "$desc.key"})
	var r8b := _run({"description": "@missing.key", "bundle_texts": {}})
	var r8c := _run({"description": "plain text"})
	proof["dollar_prefix_and_missing_key_raw_fallback"] = r8.get("tooltip").get("description_display") == "Describe!" and r8b.get("tooltip").get("description_display") == "@missing.key" and r8c.get("tooltip").get("description_display") == "plain text"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08UI_ADD_DESC_TOOLTIP_PROOF " + JSON.stringify(proof))
	get_tree().quit()
