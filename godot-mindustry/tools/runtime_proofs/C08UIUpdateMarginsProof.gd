extends Node

const state := preload("res://src/game/SourceUIState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"insets": [1, 2, 3, 4], "insets_throws": false, "edge_padding": 10, "scl_factor": 1.5, "settings_throws": false, "width": 100, "height": 200, "margins": {"left": 90, "right": 91, "top": 92, "bottom": 93}}
	d.merge(over, true)
	return state.source_ui_update_margins_state(d["insets"], d["insets_throws"], d["edge_padding"], d["scl_factor"], d["settings_throws"], d["width"], d["height"], d["margins"])


func _op_names(r: Dictionary) -> Array:
	var names: Array = []
	for op in r.get("ops"):
		names.append(op[0])
	return names


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	var r1b := _run({"margins": r1.get("margins")})
	proof["portrait_padding_top_bottom_and_reset"] = r1.get("portrait") == true and r1.get("custom_padding") == 15 and r1.get("margins") == {"left": 1, "right": 2, "top": 18, "bottom": 19} and r1b.get("margins") == r1.get("margins") and _op_names(r1) == ["get_safe_insets", "settings_get_int", "scl", "margin_assign", "margin_assign", "margin_assign", "margin_assign", "get_height", "get_width", "margin_add", "margin_add"]
	var r2 := _run({"width": 200, "height": 100})
	var r2b := _run({"width": 100, "height": 100})
	proof["landscape_square_padding_left_right"] = r2.get("portrait") == false and r2.get("margins") == {"left": 16, "right": 17, "top": 3, "bottom": 4} and r2b.get("portrait") == false and r2b.get("margins") == {"left": 16, "right": 17, "top": 3, "bottom": 4}
	var r3 := _run({"edge_padding": -7, "scl_factor": 1.5})
	var r3b := _run({"edge_padding": 7, "scl_factor": 0.5})
	proof["negative_padding_truncates_toward_zero"] = r3.get("custom_padding") == -10 and r3.get("margins") == {"left": 1, "right": 2, "top": -7, "bottom": -6} and r3b.get("custom_padding") == 3
	var r4 := _run({"insets": [5, 6]})
	proof["short_insets_partial_assign_then_bounds"] = r4.get("thrown_error") == "ArrayIndexOutOfBoundsException" and r4.get("thrown_stage") == "insets_index" and r4.get("margins") == {"left": 5, "right": 6, "top": 92, "bottom": 93} and r4.get("custom_padding") == 15 and r4.get("portrait") == null
	var r5 := _run({"insets": null})
	proof["null_insets_after_custom_padding"] = r5.get("thrown_error") == "NullPointerException" and r5.get("thrown_stage") == "insets_index" and r5.get("custom_padding") == 15 and r5.get("margins") == {"left": 90, "right": 91, "top": 92, "bottom": 93} and r5.get("settings_read") == true
	var r6 := _run({"insets_throws": true})
	proof["insets_throw_before_settings"] = r6.get("thrown_error") == "callee_throw" and r6.get("thrown_stage") == "get_safe_insets" and r6.get("insets_read") == false and r6.get("settings_read") == false and r6.get("custom_padding") == null and _op_names(r6) == ["get_safe_insets"] and r6.get("margins") == {"left": 90, "right": 91, "top": 92, "bottom": 93}
	var r7 := _run({"settings_throws": true})
	proof["settings_throw_margins_unchanged"] = r7.get("thrown_error") == "callee_throw" and r7.get("thrown_stage") == "settings_get_int" and r7.get("insets_read") == true and r7.get("settings_read") == false and r7.get("custom_padding") == null and r7.get("margins") == {"left": 90, "right": 91, "top": 92, "bottom": 93}
	var input_margins := {"left": 90, "right": 91, "top": 92, "bottom": 93}
	var r8 := _run({"insets": [1, 2, 3, 4, 99, 98], "margins": input_margins})
	proof["extra_insets_ignored_and_input_not_mutated"] = r8.get("thrown_error") == null and r8.get("margins") == {"left": 1, "right": 2, "top": 18, "bottom": 19} and input_margins == {"left": 90, "right": 91, "top": 92, "bottom": 93}
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08UI_UPDATE_MARGINS_PROOF " + JSON.stringify(proof))
	get_tree().quit()
