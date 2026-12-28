extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var base := {"unit_null": false, "light_radius": 60.0, "unit_x": 10.0, "unit_y": 20.0, "light_color": "light_token", "light_opacity": 0.6, "light_throws": false}
	var run := func(over: Dictionary) -> Dictionary:
		var d := base.duplicate()
		d.merge(over, true)
		return state.source_unit_type_draw_light_state(d["unit_null"], d["light_radius"], d["unit_x"], d["unit_y"], d["light_color"], d["light_opacity"], d["light_throws"])
	var r1: Dictionary = run.call({})
	proof["positive_radius_draws"] = r1.get("light_called") == true and r1.get("ops") == [["drawf_light", 10.0, 20.0, 60.0, "light_token", 0.6]] and r1.get("thrown_error") == null
	var r2: Dictionary = run.call({"light_radius": 0.0, "unit_null": true})
	proof["zero_radius_no_op"] = r2.get("ops") == [] and r2.get("light_called") == false and r2.get("thrown_error") == null
	var r3: Dictionary = run.call({"light_radius": -1.0, "unit_null": true})
	proof["negative_radius_no_op"] = r3.get("ops") == [] and r3.get("thrown_error") == null
	var r4: Dictionary = run.call({"light_radius": NAN, "unit_null": true})
	proof["nan_radius_no_op_null_unit"] = r4.get("ops") == [] and r4.get("light_called") == false and r4.get("thrown_error") == null
	proof["args_forwarded_verbatim"] = r1.get("ops")[0] == ["drawf_light", 10.0, 20.0, 60.0, "light_token", 0.6]
	var r5: Dictionary = run.call({"unit_null": true})
	proof["unit_null_explodes_inside_guard"] = r5.get("thrown_error") == "NullPointerException" and r5.get("thrown_stage") == "unit_x" and r5.get("ops") == [] and r5.get("light_called") == false
	var r6: Dictionary = run.call({"light_throws": true})
	proof["light_throw_after_op"] = r6.get("ops").size() == 1 and r6.get("thrown_stage") == "drawf_light" and r6.get("light_called") == true
	var r7: Dictionary = run.call({"light_opacity": 2.5})
	proof["opacity_unclamped"] = r7.get("ops")[0][5] == 2.5
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_UNIT_TYPE_DRAW_LIGHT_PROOF " + JSON.stringify(proof))
	get_tree().quit()
