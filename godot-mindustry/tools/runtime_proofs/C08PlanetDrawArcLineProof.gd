extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var base := {"batch_null": false, "a_null": false, "a": Vector3(1, 0, 0), "b_null": false, "b": Vector3(0, 1, 0), "from_null": false, "from": Color(0, 0, 0, 0), "to_null": false, "to": Color(1, 1, 1, 1), "length": 0.5, "time_scale": 1.0, "point_count": 2, "global_time": 0.0, "radius": 2.0, "outline_rad": 1.5, "prior_color": Color(9, 9, 9, 9), "prior_tmp31": Vector3(9, 9, 9), "prior_tmp32": Vector3(8, 8, 8), "prior_tmp33": Vector3(7, 7, 7), "prior_tmp34": Vector3(6, 6, 6), "prior_points": [Vector3(5, 5, 5)], "throw_at": "", "throw_call": -1, "stroke": 0.5, "prior_normal": Vector3(4, 4, 4), "prior_cull_face_enabled": true}
	var run := func(over: Dictionary) -> Dictionary:
		var d := base.duplicate()
		d.merge(over, true)
		return state.source_planet_draw_arc_line_state(d["batch_null"], d["a_null"], d["a"], d["b_null"], d["b"], d["from_null"], d["from"], d["to_null"], d["to"], d["length"], d["time_scale"], d["point_count"], d["global_time"], d["radius"], d["outline_rad"], d["prior_color"], d["prior_tmp31"], d["prior_tmp32"], d["prior_tmp33"], d["prior_tmp34"], d["prior_points"], d["throw_at"], d["throw_call"], d["stroke"], d["prior_normal"], d["prior_cull_face_enabled"])
	var r1: Dictionary = run.call({})
	# 3 samples x color/vertex/color/vertex, then gl_disable 2884, flush triangleStrip=5, gl_enable
	var ops: Array = r1.get("ops")
	proof["arc_line_ops_order"] = ops.size() == 15 and ops[0][0] == "color" and ops[1][0] == "vertex" and ops[2][0] == "color" and ops[3][0] == "vertex" and ops[12][0] == "gl_disable" and ops[12][1] == 2884 and ops[13][0] == "flush" and ops[13][1] == 5 and ops[14][0] == "gl_enable" and ops[14][1] == 2884 and r1.get("cull_face_enabled") == true and r1.get("thrown_error") == null
	proof["normal_cross"] = r1.get("normal").is_equal_approx(Vector3(0, 0, -1))
	proof["vertex_pair_stroke"] = ops[1][1].is_equal_approx(Vector3(0, 3, -0.5)) and ops[3][1].is_equal_approx(Vector3(0, 3, 0.5)) and r1.get("tmp32").is_equal_approx(Vector3(3, 0, 0.5))
	var r_flush: Dictionary = run.call({"throw_at": "flush"})
	proof["cull_face_flush_throw"] = r_flush.get("thrown_stage") == "flush" and r_flush.get("cull_face_enabled") == false and r_flush.get("ops").size() == 14 and r_flush.get("ops")[13][0] == "flush"
	var r_neg: Dictionary = run.call({"point_count": -1})
	proof["point_count_negative_flush"] = r_neg.get("ops").size() == 3 and r_neg.get("ops")[0][0] == "gl_disable" and r_neg.get("ops")[1][0] == "flush" and r_neg.get("ops")[2][0] == "gl_enable" and r_neg.get("cull_face_enabled") == true and r_neg.get("color") == Color(9, 9, 9, 9)
	var r_batch: Dictionary = run.call({"batch_null": true})
	var r_batch_neg: Dictionary = run.call({"batch_null": true, "point_count": -1})
	proof["batch_null_no_gl"] = r_batch.get("thrown_stage") == "batch_color" and r_batch.get("ops") == [] and r_batch.get("cull_face_enabled") == true and r_batch_neg.get("thrown_stage") == "batch_flush" and r_batch_neg.get("ops").size() == 1 and r_batch_neg.get("cull_face_enabled") == false
	var r_from: Dictionary = run.call({"from_null": true})
	proof["from_null_points_mutated"] = r_from.get("thrown_stage") == "color_set" and r_from.get("points").size() == 3 and r_from.get("normal").is_equal_approx(Vector3(0, 0, -1)) and r_from.get("ops") == [] and r_from.get("cull_face_enabled") == true
	proof["color_set_twice"] = ops[0][1] == ops[2][1] and ops[4][1] == ops[6][1] and absf(ops[4][1].r - 0.5) < 0.000001
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_PLANET_DRAW_ARC_LINE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
