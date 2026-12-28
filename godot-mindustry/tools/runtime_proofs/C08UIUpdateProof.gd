
extends Node

const state := preload("res://src/game/SourceUIState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"disable_ui": false, "scene_present": true, "ui_draw_begin_throws": false, "scene_act_throws": false, "scene_draw_throws": false, "key_tap": false, "has_field": false, "hover_kind": null, "get_hover_throws": false, "set_keyboard_focus_throws": false, "ui_draw_end_throws": false}
	d.merge(over, true)
	return state.source_ui_update_state(d["disable_ui"], d["scene_present"], d["ui_draw_begin_throws"], d["scene_act_throws"], d["scene_draw_throws"], d["key_tap"], d["has_field"], d["hover_kind"], d["get_hover_throws"], d["set_keyboard_focus_throws"], d["ui_draw_end_throws"])


func _op_names(r: Dictionary) -> Array:
	var names: Array = []
	for op in r.get("ops"):
		names.append(op[0])
	return names


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({"disable_ui": true, "scene_present": false, "scene_act_throws": true, "key_tap": true, "has_field": true})
	proof["disable_ui_returns_early_scene_unread"] = r1.get("ops") == [["disable_ui_check", true]] and r1.get("scene_read") == false and r1.get("returned_early") == true and r1.get("perf_began") == false and r1.get("scene_act_called") == false and r1.get("key_tap_read") == false and r1.get("thrown_error") == null
	var r2 := _run({"scene_present": false, "scene_act_throws": true})
	proof["scene_null_returns_early_no_ops"] = r2.get("ops") == [["disable_ui_check", false], ["scene_null_check", false]] and r2.get("scene_read") == true and r2.get("returned_early") == true and r2.get("perf_began") == false and r2.get("ui_draw_begin_fired") == false and r2.get("perf_ended") == false and r2.get("thrown_error") == null
	var r3 := _run({"has_field": true, "hover_kind": "element"})
	proof["full_order_no_tap_short_circuits_has_field"] = _op_names(r3) == ["disable_ui_check", "scene_null_check", "perf_counter_ui_begin", "events_fire", "scene_act", "scene_draw", "key_tap", "events_fire", "perf_counter_ui_end"] and r3.get("ops")[3] == ["events_fire", "uiDrawBegin"] and r3.get("ops")[6] == ["key_tap", "mouseLeft", false] and r3.get("ops")[7] == ["events_fire", "uiDrawEnd"] and r3.get("has_field_read") == false and r3.get("has_field") == null and r3.get("hover_read") == false and r3.get("keyboard_focus_cleared") == false and r3.get("perf_began") == true and r3.get("perf_ended") == true and r3.get("returned_early") == false and r3.get("thrown_error") == null
	var r4 := _run({"key_tap": true, "has_field": false, "hover_kind": "element"})
	proof["tap_no_field_keeps_focus"] = _op_names(r4) == ["disable_ui_check", "scene_null_check", "perf_counter_ui_begin", "events_fire", "scene_act", "scene_draw", "key_tap", "scene_has_field", "events_fire", "perf_counter_ui_end"] and r4.get("has_field_read") == true and r4.get("has_field") == false and r4.get("hover_read") == false and r4.get("hover_kind") == null and r4.get("keyboard_focus_cleared") == false and r4.get("perf_ended") == true
	var r5 := _run({"key_tap": true, "has_field": true, "hover_kind": "element"})
	proof["tap_hover_element_clears_focus"] = _op_names(r5) == ["disable_ui_check", "scene_null_check", "perf_counter_ui_begin", "events_fire", "scene_act", "scene_draw", "key_tap", "scene_has_field", "scene_get_hover_element", "scene_set_keyboard_focus", "events_fire", "perf_counter_ui_end"] and r5.get("ops")[9] == ["scene_set_keyboard_focus", null] and r5.get("hover_read") == true and r5.get("hover_kind") == "element" and r5.get("keyboard_focus_cleared") == true and r5.get("ui_draw_end_fired") == true and r5.get("perf_ended") == true
	var r6a := _run({"key_tap": true, "has_field": true, "hover_kind": "text_field"})
	var r6b := _run({"key_tap": true, "has_field": true, "hover_kind": null})
	proof["tap_hover_text_field_keeps_null_clears"] = r6a.get("hover_kind") == "text_field" and r6a.get("keyboard_focus_cleared") == false and not _op_names(r6a).has("scene_set_keyboard_focus") and r6a.get("perf_ended") == true and r6b.get("hover_kind") == null and r6b.get("keyboard_focus_cleared") == true and _op_names(r6b).has("scene_set_keyboard_focus") and r6b.get("perf_ended") == true
	var r7a := _run({"ui_draw_begin_throws": true})
	var r7b := _run({"scene_act_throws": true})
	var r7c := _run({"scene_draw_throws": true, "key_tap": true, "has_field": true})
	proof["begin_act_draw_throw_skips_end"] = r7a.get("thrown_stage") == "events_fire_ui_draw_begin" and r7a.get("ui_draw_begin_fired") == true and r7a.get("scene_act_called") == false and r7a.get("perf_ended") == false and r7b.get("thrown_stage") == "scene_act" and r7b.get("scene_act_called") == true and r7b.get("scene_draw_called") == false and r7b.get("ui_draw_end_fired") == false and r7b.get("perf_ended") == false and r7c.get("thrown_stage") == "scene_draw" and r7c.get("scene_draw_called") == true and r7c.get("key_tap_read") == false and r7c.get("ui_draw_end_fired") == false and r7c.get("perf_ended") == false and r7c.get("thrown_error") == "callee_throw"
	var r8a := _run({"key_tap": true, "has_field": true, "get_hover_throws": true})
	var r8b := _run({"key_tap": true, "has_field": true, "hover_kind": "element", "set_keyboard_focus_throws": true})
	var r8c := _run({"ui_draw_end_throws": true})
	proof["hover_focus_end_throw_asymmetry"] = r8a.get("thrown_stage") == "scene_get_hover_element" and r8a.get("hover_read") == true and r8a.get("keyboard_focus_cleared") == false and r8a.get("ui_draw_end_fired") == false and r8a.get("perf_ended") == false and r8b.get("thrown_stage") == "scene_set_keyboard_focus" and r8b.get("keyboard_focus_cleared") == false and r8b.get("ui_draw_end_fired") == false and r8b.get("perf_ended") == false and r8c.get("thrown_stage") == "events_fire_ui_draw_end" and r8c.get("ui_draw_end_fired") == true and r8c.get("perf_ended") == false and not _op_names(r8c).has("perf_counter_ui_end")
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08UI_UPDATE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
