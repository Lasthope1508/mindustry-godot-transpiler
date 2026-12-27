extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")

func _run(over: Dictionary) -> Dictionary:
	var d := {"sector_null": false, "tile_null": false, "tile_v": Vector3(1, 0, 0), "out_null": false, "out_before": Vector3(9, 9, 9), "outline_rad": 1.17, "radius": 10.0, "rotation": 0.0, "position": Vector3(100, 200, 300), "cam_null": false, "cam_project_result": "projected_token", "cam_project_throws": false}
	d.merge(over, true)
	return state.source_planet_project_state(d["sector_null"], d["tile_null"], d["tile_v"], d["out_null"], d["out_before"], d["outline_rad"], d["radius"], d["rotation"], d["position"], d["cam_null"], d["cam_project_result"], d["cam_project_throws"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	var scaled: float = PackedFloat32Array([1.17 * 10.0])[0]
	proof["project_scales_rotates_adds"] = r1.get("scaled_length") == scaled and r1.get("out_after") == Vector3(100.0 + scaled, 200, 300) and r1.get("thrown_error") == null
	var r2 := _run({"rotation": 90.0})
	var out2: Vector3 = r2.get("out_after")
	proof["negated_rotation_sign"] = absf(out2.x - 100.0) < 0.001 and absf(out2.z - (300.0 + scaled)) < 0.001 and out2.y == 200.0
	var r3 := _run({"tile_v": Vector3.ZERO})
	proof["zero_tile_v_stays_zero"] = r3.get("out_after") == Vector3(100, 200, 300) and r3.get("scaled_length") == scaled
	var r4 := _run({"sector_null": true})
	proof["sector_null_out_untouched"] = r4.get("out_after") == Vector3(9, 9, 9) and r4.get("scaled_length") == null and r4.get("thrown_stage") == "sector_tile"
	var r5 := _run({"out_null": true})
	proof["out_null_after_tile_read"] = r5.get("out_after") == null and r5.get("scaled_length") == null and r5.get("thrown_stage") == "out_set"
	var r6 := _run({"cam_null": true})
	proof["cam_null_after_out_mutated"] = r6.get("out_after") == Vector3(100.0 + scaled, 200, 300) and r6.get("result") == null and r6.get("thrown_stage") == "cam_project"
	proof["result_is_callee_result"] = r1.get("result") == "projected_token" and typeof(r1.get("result")) == TYPE_STRING and typeof(r1.get("out_after")) == TYPE_VECTOR3
	var r7 := _run({"tile_v": Vector3(scaled, 0, 0)})
	proof["already_at_length_unscaled"] = r7.get("out_after") == Vector3(100.0 + scaled, 200, 300)
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_PLANET_PROJECT_PROOF " + JSON.stringify(proof))
	get_tree().quit()
