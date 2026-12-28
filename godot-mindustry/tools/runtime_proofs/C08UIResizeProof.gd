
extends Node

const state := preload("res://src/game/SourceUIState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"scene_present": true, "width": 800, "height": 600, "insets": [1, 2, 3, 4], "insets_throws": false, "edge_padding": 10, "scl_factor": 1.5, "settings_throws": false, "graphics_width": 800, "graphics_height": 600, "margins": {"left": 100, "right": 200, "top": 300, "bottom": 400}, "scene_resize_throws": false, "event_listener_throws": false}
	d.merge(over, true)
	return state.source_ui_resize_state(d["scene_present"], d["width"], d["height"], d["insets"], d["insets_throws"], d["edge_padding"], d["scl_factor"], d["settings_throws"], d["graphics_width"], d["graphics_height"], d["margins"], d["scene_resize_throws"], d["event_listener_throws"])


func _op_names(r: Dictionary) -> Array:
	var names: Array = []
	for op in r.get("ops"):
		names.append(op[0])
	return names


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({"scene_present": false, "insets_throws": true, "scene_resize_throws": true, "event_listener_throws": true})
	proof["scene_null_returns_early_no_callee_no_event"] = r1.get("ops") == [["scene_null_check"]] and r1.get("returned_early") == true and r1.get("update_margins_called") == false and r1.get("scene_resize_called") == false and r1.get("event_fired") == false and r1.get("event_type") == null and r1.get("margins") == {"left": 100, "right": 200, "top": 300, "bottom": 400} and r1.get("custom_padding") == null and r1.get("portrait") == null and r1.get("thrown_error") == null
	var r2 := _run({})
	proof["ops_order_margins_then_scene_resize_then_event"] = _op_names(r2) == ["scene_null_check", "get_safe_insets", "settings_get_int", "scl", "margin_assign", "margin_assign", "margin_assign", "margin_assign", "get_height", "get_width", "margin_add", "margin_add", "scene_resize", "events_fire"] and r2.get("ops")[-2] == ["scene_resize", 800, 600] and r2.get("ops")[-1] == ["events_fire", "ResizeEvent"] and r2.get("margins") == {"left": 16, "right": 17, "top": 3, "bottom": 4} and r2.get("custom_padding") == 15 and r2.get("portrait") == false and r2.get("returned_early") == false and r2.get("update_margins_called") == true and r2.get("scene_resize_called") == true and r2.get("resize_width") == 800 and r2.get("resize_height") == 600 and r2.get("event_fired") == true and r2.get("event_type") == "ResizeEvent" and r2.get("thrown_error") == null
	var r3 := _run({"graphics_width": 600, "graphics_height": 800})
	proof["portrait_margins_top_bottom_padding"] = r3.get("portrait") == true and r3.get("margins") == {"left": 1, "right": 2, "top": 18, "bottom": 19} and r3.get("ops")[-3] == ["margin_add", "bottom", 15] and r3.get("event_fired") == true
	var r4a := _run({"width": -5, "height": 0})
	var r4b := _run({"width": 2147483647, "height": -2147483648})
	proof["width_height_verbatim_negative_zero"] = r4a.get("ops")[-2] == ["scene_resize", -5, 0] and r4a.get("resize_width") == -5 and r4a.get("resize_height") == 0 and r4a.get("width") == -5 and r4a.get("height") == 0 and r4a.get("event_fired") == true and r4b.get("ops")[-2] == ["scene_resize", 2147483647, -2147483648] and r4b.get("thrown_error") == null
	var r5a := _run({"insets_throws": true})
	var r5b := _run({"insets": null})
	proof["update_margins_throw_stops_resize_and_event"] = _op_names(r5a) == ["scene_null_check", "get_safe_insets"] and r5a.get("update_margins_called") == true and r5a.get("thrown_error") == "callee_throw" and r5a.get("thrown_stage") == "get_safe_insets" and r5a.get("scene_resize_called") == false and r5a.get("event_fired") == false and r5a.get("margins") == {"left": 100, "right": 200, "top": 300, "bottom": 400} and r5b.get("thrown_error") == "NullPointerException" and r5b.get("thrown_stage") == "insets_index" and r5b.get("custom_padding") == 15 and r5b.get("scene_resize_called") == false and r5b.get("event_fired") == false
	var r6a := _run({"settings_throws": true})
	var r6b := _run({"insets": [7, 8]})
	proof["settings_throw_and_short_insets_partial_margins"] = _op_names(r6a) == ["scene_null_check", "get_safe_insets", "settings_get_int"] and r6a.get("thrown_stage") == "settings_get_int" and r6a.get("custom_padding") == null and r6a.get("scene_resize_called") == false and r6b.get("thrown_error") == "ArrayIndexOutOfBoundsException" and r6b.get("thrown_stage") == "insets_index" and r6b.get("margins") == {"left": 7, "right": 8, "top": 300, "bottom": 400} and r6b.get("portrait") == null and r6b.get("event_fired") == false
	var r7 := _run({"scene_resize_throws": true})
	proof["scene_resize_throw_event_not_fired"] = r7.get("ops")[-1] == ["scene_resize", 800, 600] and r7.get("scene_resize_called") == true and r7.get("resize_width") == 800 and r7.get("thrown_error") == "callee_throw" and r7.get("thrown_stage") == "scene_resize" and r7.get("event_fired") == false and r7.get("event_type") == null and r7.get("margins") == {"left": 16, "right": 17, "top": 3, "bottom": 4}
	var r8a := _run({"event_listener_throws": true})
	var r8b := _run({"edge_padding": 7, "scl_factor": 1.5})
	proof["event_listener_throw_after_resize_event_fired"] = r8a.get("ops")[-2] == ["scene_resize", 800, 600] and r8a.get("ops")[-1] == ["events_fire", "ResizeEvent"] and r8a.get("event_fired") == true and r8a.get("event_type") == "ResizeEvent" and r8a.get("thrown_error") == "callee_throw" and r8a.get("thrown_stage") == "events_fire" and r8b.get("custom_padding") == 10 and r8b.get("margins") == {"left": 11, "right": 12, "top": 3, "bottom": 4} and r8b.get("thrown_error") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08UI_RESIZE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
