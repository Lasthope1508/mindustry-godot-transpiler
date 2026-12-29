extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var base := {"unit_null": false, "elevation": 0.5, "shadow_elevation": 0.11, "shadow_elevation_scl": 1.0, "drown_time": 0.0, "unit_x": 100.0, "unit_y": 200.0, "floor_null": false, "floor_can_shadow": true, "shadow_alpha": -1.0, "time_delta": 1.0, "shadow_region": "shadow_token", "unit_rotation": 120.0, "rect_throws": false}
	var run := func(over: Dictionary) -> Dictionary:
		var d := base.duplicate()
		d.merge(over, true)
		return state.source_unit_type_draw_shadow_state(d["unit_null"], d["elevation"], d["shadow_elevation"], d["shadow_elevation_scl"], d["drown_time"], d["unit_x"], d["unit_y"], d["floor_null"], d["floor_can_shadow"], d["shadow_alpha"], d["time_delta"], d["shadow_region"], d["unit_rotation"], d["rect_throws"])
	var r1: Dictionary = run.call({})
	# e=clamp(0.5,0.11,1)*1*1=0.5, x=100-12*0.5=94, y=200-13*0.5=193.5
	proof["e_formula_clamped"] = absf(r1.get("e") - 0.5) < 0.000001 and absf(r1.get("x") - 94.0) < 0.000001 and absf(r1.get("y") - 193.5) < 0.000001 and r1.get("thrown_error") == null
	proof["dest_snap_when_negative_alpha"] = r1.get("dest") == 1.0 and r1.get("shadow_alpha") == 1.0
	var r2: Dictionary = run.call({"shadow_alpha": 0.5, "time_delta": 2.0})
	# approachDelta: 0.5 + clamp(0.5, -0.22, 0.22) = 0.72
	proof["approach_delta_toward_dest"] = absf(r2.get("shadow_alpha") - 0.72) < 0.00001
	var r3: Dictionary = run.call({"floor_null": true, "shadow_alpha": 0.5})
	proof["floor_null_keeps_alpha"] = r3.get("thrown_error") == "NullPointerException" and r3.get("thrown_stage") == "floor_can_shadow" and r3.get("shadow_alpha") == 0.5 and r3.get("ops") == [] and r3.get("reset_called") == false
	var r4: Dictionary = run.call({"floor_can_shadow": false})
	proof["can_shadow_false_dest_zero"] = r4.get("dest") == 0.0 and r4.get("shadow_alpha") == 0.0 and r4.get("color_alpha") == 0.0
	proof["color_alpha_pal_shadow"] = absf(r1.get("color_alpha") - 0.22) < 0.00001 and r1.get("ops")[0][0] == "draw_color" and r1.get("rect_angle") == 30.0 and r1.get("reset_called") == true
	var r5: Dictionary = run.call({"rect_throws": true})
	proof["rect_throw_skips_reset"] = r5.get("thrown_error") == "DrawRectThrow" and r5.get("thrown_stage") == "draw_rect" and r5.get("reset_called") == false and r5.get("ops").size() == 2
	var r6: Dictionary = run.call({"unit_null": true})
	proof["unit_null_explodes_elevation"] = r6.get("thrown_error") == "NullPointerException" and r6.get("thrown_stage") == "unit_elevation" and r6.get("ops") == [] and r6.get("e") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_UNIT_TYPE_DRAW_SHADOW_PROOF " + JSON.stringify(proof))
	get_tree().quit()
