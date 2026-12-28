extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var corners: Array = [Vector3(1, 0, 0), Vector3(0, 1, 0), Vector3(0, 0, 1)]
	var base := {"batch_null": false, "sector_null": false, "tile_null": false, "corners_null": false, "corners": corners, "tile_v": Vector3(0, 0, 0), "color": Color(1, 0, 0, 1), "stroke": 0.5, "length": 0.5, "outline_rad": 1.0, "radius": 2.0, "prior_tmp31": Vector3(9, 9, 9), "prior_tmp32": Vector3(8, 8, 8), "throw_at": "", "throw_call": -1}
	var run := func(over: Dictionary) -> Dictionary:
		var d := base.duplicate()
		d.merge(over, true)
		return state.source_planet_draw_selection_state(d["batch_null"], d["sector_null"], d["tile_null"], d["corners_null"], d["corners"], d["tile_v"], d["color"], d["stroke"], d["length"], d["outline_rad"], d["radius"], d["prior_tmp31"], d["prior_tmp32"], d["throw_at"], d["throw_call"])
	var r1: Dictionary = run.call({})
	# arad=(1+0.5)*2=3; quad(curr*3, next*3, inner_next, inner_curr); inner = setLength(3-0.5)=2.5 along axis
	proof["quad_order_restore"] = absf(r1.get("arad") - 3.0) < 0.000001 and r1.get("ops").size() == 3 and r1.get("ops")[0][1].is_equal_approx(Vector3(3, 0, 0)) and r1.get("ops")[0][2].is_equal_approx(Vector3(0, 3, 0)) and r1.get("ops")[0][3].is_equal_approx(Vector3(0, 2.5, 0)) and r1.get("ops")[0][4].is_equal_approx(Vector3(2.5, 0, 0))
	proof["mutate_restore_exact"] = r1.get("corners_after")[0].is_equal_approx(Vector3(1, 0, 0)) and r1.get("corners_after")[1].is_equal_approx(Vector3(0, 1, 0)) and r1.get("tile_v_after") == Vector3(0, 0, 0) and r1.get("thrown_error") == null
	var r3: Dictionary = run.call({"throw_at": "quad", "throw_call": 0})
	proof["quad_throw_keeps_scaled"] = r3.get("thrown_stage") == "quad" and r3.get("ops").size() == 1 and r3.get("corners_after")[0].is_equal_approx(Vector3(3, 0, 0)) and r3.get("corners_after")[1].is_equal_approx(Vector3(0, 3, 0))
	var r4: Dictionary = run.call({"length": -1.0})
	proof["arad_zero_nan"] = r4.get("arad") == 0.0 and is_nan(r4.get("corners_after")[0].x) and r4.get("ops").size() == 3
	var r5: Dictionary = run.call({"stroke": 5.0})
	# dst=3, setLength(-2) scales to length 2 same direction
	proof["stroke_over_dst"] = r5.get("ops")[0][4].is_equal_approx(Vector3(2, 0, 0)) and r5.get("ops")[0][3].is_equal_approx(Vector3(0, 2, 0))
	var r6: Dictionary = run.call({"batch_null": true})
	proof["batch_null_scaled"] = r6.get("thrown_stage") == "batch_quad" and r6.get("ops") == [] and r6.get("corners_after")[0].is_equal_approx(Vector3(3, 0, 0))
	var r7: Dictionary = run.call({"sector_null": true})
	proof["sector_null_explodes"] = r7.get("thrown_stage") == "sector_tile" and r7.get("ops") == [] and absf(r7.get("arad") - 3.0) < 0.000001
	var r8: Dictionary = run.call({"corners": [], "batch_null": true})
	proof["empty_corners_noop"] = r8.get("thrown_error") == null and r8.get("ops") == [] and r8.get("tmp31") == Vector3(9, 9, 9)
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_PLANET_DRAW_SELECTION_PROOF " + JSON.stringify(proof))
	get_tree().quit()
