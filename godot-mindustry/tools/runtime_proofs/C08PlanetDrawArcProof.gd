extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var base := {"batch_null": false, "a_null": false, "a": Vector3(1, 0, 0), "b_null": false, "b": Vector3(0, 1, 0), "from_null": false, "from": Color(0, 0, 0, 0), "to_null": false, "to": Color(1, 1, 1, 1), "length": 0.5, "time_scale": 1.0, "point_count": 2, "global_time": 0.0, "radius": 2.0, "outline_rad": 1.5, "prior_color": Color(9, 9, 9, 9), "prior_tmp31": Vector3(9, 9, 9), "prior_tmp32": Vector3(8, 8, 8), "prior_tmp33": Vector3(7, 7, 7), "prior_tmp34": Vector3(6, 6, 6), "prior_points": [Vector3(5, 5, 5)], "throw_at": "", "throw_call": -1}
	var run := func(over: Dictionary) -> Dictionary:
		var d := base.duplicate()
		d.merge(over, true)
		return state.source_planet_draw_arc_state(d["batch_null"], d["a_null"], d["a"], d["b_null"], d["b"], d["from_null"], d["from"], d["to_null"], d["to"], d["length"], d["time_scale"], d["point_count"], d["global_time"], d["radius"], d["outline_rad"], d["prior_color"], d["prior_tmp31"], d["prior_tmp32"], d["prior_tmp33"], d["prior_tmp34"], d["prior_points"], d["throw_at"], d["throw_call"])
	var r1: Dictionary = run.call({})
	# scaled=3, dot=0.5, avg len 3.675 diag; 3 samples color/vertex pairs then flush lineStrip=3
	var ops: Array = r1.get("ops")
	proof["arc_ops_order"] = ops.size() == 7 and ops[0][0] == "color" and ops[1][0] == "vertex" and ops[1][1].is_equal_approx(Vector3(0, 3, 0)) and ops[3][1].distance_to(Vector3(2.0494, 2.0494, 0)) < 0.001 and ops[5][1].is_equal_approx(Vector3(3, 0, 0)) and ops[6][0] == "flush" and ops[6][1] == 3 and absf(r1.get("dot") - 0.5) < 0.000001 and absf(r1.get("scaled_outline_rad") - 3.0) < 0.000001 and r1.get("thrown_error") == null
	var r_opp: Dictionary = run.call({"b": Vector3(-1, 0, 0)})
	var r_same: Dictionary = run.call({"a": Vector3(2, 0, 0), "b": Vector3(2, 0, 0)})
	proof["dot_opposite_same"] = absf(r_opp.get("dot") - 1.0) < 0.000001 and r_opp.get("avg") == Vector3.ZERO and absf(r_same.get("dot")) < 0.000001 and r_same.get("avg").is_equal_approx(Vector3(3, 0, 0))
	proof["avg_alias_points"] = r1.get("points").size() == 3 and r1.get("points")[0].is_equal_approx(Vector3(0, 3, 0)) and r1.get("points")[1] == r1.get("avg") and r1.get("points")[1] == r1.get("tmp31") and r1.get("points")[2].is_equal_approx(Vector3(3, 0, 0)) and absf(r1.get("avg").length() - 3.675) < 0.001
	# t=(0-0.25)%1=-0.25 remainder sign, lerp clamps to 0; t=1.25%1=0.25
	var r_neg: Dictionary = run.call({"global_time": -0.25, "point_count": 1})
	var r_wrap: Dictionary = run.call({"global_time": 1.25, "point_count": 1})
	proof["color_lerp_clamp_remainder"] = r_neg.get("ops")[0][1] == Color(0, 0, 0, 0) and absf(r_wrap.get("ops")[0][1].r - 0.25) < 0.000001 and absf(r1.get("ops")[2][1].r - 0.5) < 0.000001
	var r_a: Dictionary = run.call({"a_null": true, "b_null": true})
	var r_b: Dictionary = run.call({"b_null": true})
	proof["a_null_first"] = r_a.get("thrown_stage") == "a_set" and r_a.get("tmp32") == Vector3(8, 8, 8) and r_a.get("points") == [Vector3(5, 5, 5)] and r_a.get("dot") == null and r_b.get("thrown_stage") == "b_set" and r_b.get("tmp32").is_equal_approx(Vector3(1, 0, 0)) and r_b.get("tmp33") == Vector3(7, 7, 7)
	var r_from: Dictionary = run.call({"from_null": true})
	var r_to: Dictionary = run.call({"to_null": true})
	proof["from_to_null_stages"] = r_from.get("thrown_stage") == "color_set" and r_from.get("color") == Color(9, 9, 9, 9) and r_from.get("points").size() == 3 and r_to.get("thrown_stage") == "color_lerp" and r_to.get("color") == Color(0, 0, 0, 0) and r_from.get("ops") == [] and r_to.get("ops") == []
	var r_batch: Dictionary = run.call({"batch_null": true})
	var r_batch_neg: Dictionary = run.call({"batch_null": true, "point_count": -1})
	proof["batch_null_after_color"] = r_batch.get("thrown_stage") == "batch_color" and r_batch.get("ops") == [] and r_batch.get("color") == Color(0, 0, 0, 0) and r_batch_neg.get("thrown_stage") == "batch_flush"
	var r_zero: Dictionary = run.call({"point_count": 0})
	proof["point_count_zero_nan"] = r_zero.get("ops").size() == 3 and is_nan(r_zero.get("ops")[1][1].x) and is_nan(r_zero.get("color").r) and r_zero.get("thrown_error") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_PLANET_DRAW_ARC_PROOF " + JSON.stringify(proof))
	get_tree().quit()
