extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")

func _run(over: Dictionary) -> Dictionary:
	var d := {"tiles_null": false, "tiles_token": "tiles_a", "tiles_width": 2, "tiles_height": 2, "sec_null": false, "sec_token": "sec_a", "sec_id": 7, "rect_null": false, "params_null": false, "params_seed_offset": 100, "base_seed": 5, "tiles_before": "tiles_old", "seed_before": -1, "sector_before": "sec_old", "width_before": 9, "height_before": 8, "rect_project_results": [Vector3(1, 0, 0), Vector3(2, 0, 0), Vector3(3, 0, 0), Vector3(4, 0, 0)], "gen_tile_results": [{"floor": "sand", "overlay": "ore", "block": "wall"}, {}, {}, {}], "final_generate_throws": false}
	d.merge(over, true)
	return state.source_planet_generator_generate_tiles_state(d["tiles_null"], d["tiles_token"], d["tiles_width"], d["tiles_height"], d["sec_null"], d["sec_token"], d["sec_id"], d["rect_null"], d["params_null"], d["params_seed_offset"], d["base_seed"], d["tiles_before"], d["seed_before"], d["sector_before"], d["width_before"], d["height_before"], d["rect_project_results"], d["gen_tile_results"], d["final_generate_throws"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({"params_seed_offset": 2147483647, "base_seed": 2, "sec_id": 3})
	proof["assignment_order_and_seed_wrap"] = r1.get("seed_after") == -2147483647 and r1.get("rand_seed") == -2147483644 and r1.get("ops")[0] == ["assign_tiles", "tiles_a"] and r1.get("ops")[1] == ["assign_seed", -2147483647] and r1.get("ops")[2] == ["assign_sector", "sec_a"] and r1.get("ops")[5] == ["rand_set_seed", -2147483644] and r1.get("thrown_error") == null
	var r2 := _run({"params_null": true})
	proof["params_null_partial_assignment"] = r2.get("tiles_after") == "tiles_a" and r2.get("seed_after") == -1 and r2.get("sector_after") == "sec_old" and r2.get("width_after") == 9 and r2.get("thrown_stage") == "params_seed_offset" and r2.get("final_generate_called") == false
	var r3 := _run({"tiles_null": true})
	proof["tiles_null_partial_assignment"] = r3.get("tiles_after") == null and r3.get("seed_after") == 105 and r3.get("sector_after") == "sec_a" and r3.get("width_after") == 9 and r3.get("height_after") == 8 and r3.get("rand_seed") == null and r3.get("thrown_stage") == "tiles_width"
	var r4 := _run({"sec_null": true})
	proof["sec_null_after_width_height"] = r4.get("sector_after") == null and r4.get("width_after") == 2 and r4.get("height_after") == 2 and r4.get("rand_seed") == null and r4.get("cells").is_empty() and r4.get("thrown_stage") == "sec_id" and r4.get("final_generate_called") == false
	var r5 := _run({})
	var cells5: Array = r5.get("cells")
	proof["row_order_reset_project_gentile_set"] = cells5.size() == 4 and cells5[0].get("floor") == "sand" and cells5[0].get("overlay") == "ore" and cells5[0].get("block") == "wall" and cells5[1].get("floor") == "stone" and cells5[1].get("overlay") == "air" and cells5[3].get("x") == 1 and cells5[3].get("y") == 1 and r5.get("ops")[6] == ["gen_reset", 0, 0] and r5.get("ops")[7] == ["rect_project", 0.0, 0.0] and r5.get("ops")[11] == ["rect_project", 0.5, 0.0] and r5.get("final_shared_position") == Vector3(4, 0, 0) and r5.get("final_generate_called") == true
	var r6 := _run({"gen_tile_results": [{}, {"throws": true}, {}, {}]})
	proof["gen_tile_throw_partial_cells"] = r6.get("cells").size() == 1 and r6.get("thrown_stage") == "gen_tile" and r6.get("final_generate_called") == false and r6.get("final_shared_position") == Vector3(2, 0, 0)
	var r7 := _run({"tiles_width": 0, "tiles_height": -3})
	proof["zero_dims_final_generate_only"] = r7.get("cells").is_empty() and r7.get("width_after") == 0 and r7.get("height_after") == -3 and r7.get("rand_seed") == 112 and r7.get("final_generate_called") == true and r7.get("thrown_error") == null
	var r8 := _run({"final_generate_throws": true})
	proof["final_generate_throw_after_cells"] = r8.get("cells").size() == 4 and r8.get("final_generate_called") == true and r8.get("thrown_stage") == "generate_tiles_params" and r8.get("ops")[r8.get("ops").size() - 1] == ["generate_tiles_params", "tiles_a"]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_PLANET_GENERATOR_GENERATE_TILES_PROOF " + JSON.stringify(proof))
	get_tree().quit()
