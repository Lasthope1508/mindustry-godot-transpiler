extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var base := {"unit_null": false, "shield_alpha": 0.5, "hit_size": 10.0, "unit_x": 100.0, "unit_y": 200.0, "type_null": false, "shield_color_null": false, "shield_color": Color(0.2, 0.4, 0.6, 0.9), "hit_time": 1.0, "tmp_c2_prior": "prior_token", "fill_light_throws": false}
	var run := func(over: Dictionary) -> Dictionary:
		var d := base.duplicate()
		d.merge(over, true)
		return state.source_unit_type_draw_shield_state(d["unit_null"], d["shield_alpha"], d["hit_size"], d["unit_x"], d["unit_y"], d["type_null"], d["shield_color_null"], d["shield_color"], d["hit_time"], d["tmp_c2_prior"], d["fill_light_throws"])
	var r1: Dictionary = run.call({})
	# radius=13, vertices=11+int(13*0.4)=16, lerp clamp(0.5): (0.6,0.7,0.8), a=0.7*0.5=0.35
	proof["light_op_formula"] = r1.get("ops").size() == 1 and r1.get("ops")[0][0] == "fill_light" and r1.get("ops")[0][1] == 100.0 and r1.get("ops")[0][2] == 200.0 and absf(r1.get("radius") - 13.0) < 0.000001 and r1.get("thrown_error") == null
	proof["vertices_circle_precision"] = r1.get("vertices") == 16 and r1.get("ops")[0][3] == 16
	var c: Array = r1.get("color")
	proof["lerp_clamped_and_alpha_overwritten"] = absf(c[0] - 0.6) < 0.00001 and absf(c[1] - 0.7) < 0.00001 and absf(c[2] - 0.8) < 0.00001 and absf(c[3] - 0.35) < 0.00001
	var r2: Dictionary = run.call({"unit_null": true})
	proof["unit_null_explodes_first"] = r2.get("thrown_error") == "NullPointerException" and r2.get("thrown_stage") == "shield_alpha" and r2.get("ops") == [] and r2.get("radius") == null
	var r3: Dictionary = run.call({"type_null": true})
	proof["type_null_after_vertices"] = r3.get("thrown_stage") == "unit_type" and r3.get("vertices") == 16 and r3.get("ops") == [] and r3.get("tmp_c2") == "prior_token"
	var r4: Dictionary = run.call({"shield_color_null": true})
	proof["shield_color_null_keeps_tmp"] = r4.get("thrown_stage") == "tmp_c2_set" and r4.get("tmp_c2") == "prior_token" and r4.get("color") == null and r4.get("ops") == []
	var r5: Dictionary = run.call({"hit_time": -4.0})
	var c5: Array = r5.get("color")
	proof["hit_time_negative_clamps_zero"] = absf(c5[0] - 0.2) < 0.00001 and absf(c5[3] - 0.35) < 0.00001
	var r6: Dictionary = run.call({"fill_light_throws": true})
	proof["fill_light_throw_op_recorded"] = r6.get("thrown_error") == "FillLightThrow" and r6.get("thrown_stage") == "fill_light" and r6.get("ops").size() == 1
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_UNIT_TYPE_DRAW_SHIELD_PROOF " + JSON.stringify(proof))
	get_tree().quit()
