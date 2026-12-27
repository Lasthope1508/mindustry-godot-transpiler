extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")

func _run(over: Dictionary) -> Dictionary:
	var d := {"unit_null": false, "unit_x": 10.0, "unit_y": 20.0, "unit_rotation": 90.0, "alpha": 0.5, "delegate_throws": false}
	d.merge(over, true)
	return state.source_unit_type_draw_soft_shadow_alpha_state(d["unit_null"], d["unit_x"], d["unit_y"], d["unit_rotation"], d["alpha"], d["delegate_throws"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["xy_rotation_alpha_forwarded"] = r1.get("ops") == [["draw_soft_shadow_xy", 10.0, 20.0, 90.0, 0.5]] and r1.get("thrown_error") == null
	var r2 := _run({"alpha": 2.5})
	proof["alpha_above_one_unclamped"] = r2.get("alpha_forwarded") == 2.5 and r2.get("ops")[0][4] == 2.5
	var r3 := _run({"alpha": -0.25})
	proof["alpha_negative_unclamped"] = r3.get("alpha_forwarded") == -0.25
	proof["rotation_not_minus_90"] = r1.get("rotation_forwarded") == 90.0 and r1.get("ops")[0][3] == 90.0
	proof["alpha_not_scaled_point_four"] = r1.get("alpha_forwarded") == 0.5
	var r4 := _run({"unit_null": true})
	proof["unit_null_throws_at_x"] = r4.get("thrown_error") == "NullPointerException" and r4.get("thrown_stage") == "unit_x" and r4.get("ops") == []
	proof["unit_null_alpha_not_read"] = r4.get("alpha_forwarded") == null and r4.get("rotation_forwarded") == null
	var r5 := _run({"delegate_throws": true})
	proof["delegate_throw_after_forward"] = r5.get("thrown_error") == "DelegateThrow" and r5.get("ops") == r1.get("ops")
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_UNIT_TYPE_DRAW_SOFT_SHADOW_ALPHA_PROOF " + JSON.stringify(proof))
	get_tree().quit()
