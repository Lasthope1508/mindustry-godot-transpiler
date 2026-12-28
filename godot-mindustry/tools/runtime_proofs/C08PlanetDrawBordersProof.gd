extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var corners: Array = [Vector3(1, 0, 0), Vector3(0, 1, 0), Vector3(0, 0, 1)]
	var base := {"batch_null": false, "sector_null": false, "tile_null": false, "corners_null": false, "corners": corners, "base_null": false, "base": Color(0.2, 0.4, 0.6, 0.5), "alpha": 2.0, "global_time": 0.0, "radius": 2.0, "outline_rad": 1.5, "prior_color": Color(9, 9, 9, 9), "prior_tmp31": Vector3(9, 9, 9), "prior_tmp32": Vector3(8, 8, 8), "prior_tmp33": Vector3(7, 7, 7), "throw_at": "", "throw_call": -1}
	var run := func(over: Dictionary) -> Dictionary:
		var d := base.duplicate()
		d.merge(over, true)
		return state.source_planet_draw_borders_state(d["batch_null"], d["sector_null"], d["tile_null"], d["corners_null"], d["corners"], d["base_null"], d["base"], d["alpha"], d["global_time"], d["radius"], d["outline_rad"], d["prior_color"], d["prior_tmp31"], d["prior_tmp32"], d["prior_tmp33"], d["throw_at"], d["throw_call"])
	var r1: Dictionary = run.call({})
	# r1=2, r2=3.001; 3 corners wrap -> 6 tri2; first tri (3.001,0,0),(0,3.001,0),(2,0,0); second (0,3.001,0),(0,2,0),(2,0,0)
	proof["tri2_wrap_order"] = r1.get("ops").size() == 6 and r1.get("ops")[0][1].is_equal_approx(Vector3(3.001, 0, 0)) and r1.get("ops")[0][2].is_equal_approx(Vector3(0, 3.001, 0)) and r1.get("ops")[0][3].is_equal_approx(Vector3(2, 0, 0)) and r1.get("ops")[1][1].is_equal_approx(Vector3(0, 3.001, 0)) and r1.get("ops")[1][2].is_equal_approx(Vector3(0, 2, 0)) and absf(r1.get("r2") - 3.001) < 0.000001 and r1.get("thrown_error") == null
	# absin(0,5,0.3)=0.15; alpha=(0.5+0.3+0.15)*2=1.9 unclamped, rgb copied
	var col: Color = r1.get("color")
	proof["color_alpha_unclamped"] = absf(col.a - 1.9) < 0.001 and absf(col.r - 0.2) < 0.000001 and absf(col.g - 0.4) < 0.000001
	var r3: Dictionary = run.call({"base_null": true, "sector_null": true})
	proof["base_null_explodes_first"] = r3.get("thrown_stage") == "color_set" and r3.get("color") == Color(9, 9, 9, 9) and r3.get("r1") == null and r3.get("ops") == []
	var r4: Dictionary = run.call({"sector_null": true})
	proof["sector_null_after_color"] = r4.get("thrown_stage") == "sector_tile" and absf(r4.get("color").a - 1.9) < 0.001 and absf(r4.get("r1") - 2.0) < 0.000001 and r4.get("ops") == []
	var r5: Dictionary = run.call({"batch_null": true})
	proof["batch_null_keeps_tmp"] = r5.get("thrown_stage") == "batch_tri2" and r5.get("ops") == [] and r5.get("tmp31").is_equal_approx(Vector3(3.001, 0, 0)) and r5.get("tmp33").is_equal_approx(Vector3(2, 0, 0))
	var r6: Dictionary = run.call({"corners": [Vector3(1, 0, 0), null, Vector3(0, 0, 1)]})
	proof["corner_null_partial_tmp"] = r6.get("thrown_stage") == "next_v" and r6.get("tmp31").is_equal_approx(Vector3(3.001, 0, 0)) and r6.get("tmp32") == Vector3(8, 8, 8) and r6.get("ops") == []
	var r7: Dictionary = run.call({"corners": [], "batch_null": true})
	proof["empty_corners_noop"] = r7.get("thrown_error") == null and r7.get("ops") == [] and r7.get("tmp31") == Vector3(9, 9, 9)
	var r8: Dictionary = run.call({"throw_at": "tri2", "throw_call": 1})
	proof["tri2_throw_keeps_ops"] = r8.get("thrown_stage") == "tri2" and r8.get("ops").size() == 2
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_PLANET_DRAW_BORDERS_PROOF " + JSON.stringify(proof))
	get_tree().quit()
