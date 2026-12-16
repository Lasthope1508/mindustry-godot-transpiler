extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var arr: Array = []
	for row in 13:
		var cells: Array = []
		for col in 13:
			cells.append("r" + str(row) + "c" + str(col))
		arr.append(cells)
	var tars: Dictionary = {"r0c0": "shale"}
	var r: Dictionary = state.source_serpulo_planet_generator_get_block_state(3, 5.0, Vector3(0, 0, 0), 0.5, 1.0, 0.0, arr, tars, false, Vector3(0.9341721, 0, 0.3568221), [], 0.0)
	proof["arr_index_temp_height"] = r.get("block") == "r6c7" and r.get("row") == 6 and r.get("col") == 7 and absf(r.get("temp") - 0.5) < 0.000001
	var r2: Dictionary = state.source_serpulo_planet_generator_get_block_state(3, 5.0, Vector3(0, 0, 0), 1.0, 0.0, 0.0, arr, tars, false, Vector3(0.9341721, 0, 0.3568221), [], 0.0)
	proof["height_scale_clamp"] = r2.get("height") == 1.0 and r2.get("col") == 12 and r.get("height") == 0.6
	var r3: Dictionary = state.source_serpulo_planet_generator_get_block_state(3, 5.0, Vector3(0, 0, 0), 0.0, 0.0, 1.0, arr, tars, false, Vector3(0.9341721, 0, 0.3568221), [], 0.0)
	var r4: Dictionary = state.source_serpulo_planet_generator_get_block_state(3, 5.0, Vector3(0, 0, 0), 0.0, 0.0, 1.1, arr, tars, false, Vector3(0.9341721, 0, 0.3568221), [], 0.0)
	proof["tar_branch"] = absf(r3.get("tar") - 0.5) < 0.000001 and r3.get("block") == "r0c0" and r4.get("block") == "shale"
	var enemy: Array = [{"has_enemy_base": true, "tile_v": Vector3(0, 0, 0)}]
	var r5: Dictionary = state.source_serpulo_planet_generator_get_block_state(3, 5.0, Vector3(0, 0, 0), 0.0, 0.0, 0.0, arr, tars, false, Vector3(0, 0, 0), enemy, 0.0)
	proof["visual_only_gate"] = r5.get("block") == "r0c0" and r5.get("metal_checked") == false
	var r6: Dictionary = state.source_serpulo_planet_generator_get_block_state(3, 5.0, Vector3(0, 0, 0), 0.0, 0.0, 0.0, arr, tars, true, Vector3(0, 0, 0), enemy, 0.0)
	proof["metal_floor_near_base"] = r6.get("block") == "metal-floor" and r6.get("metal_checked") == true and r6.get("dst") == 0.0
	var r7: Dictionary = state.source_serpulo_planet_generator_get_block_state(3, 5.0, Vector3(0.05, 0, 0), 0.0, 0.0, 0.0, arr, tars, true, Vector3(0, 0, 0), enemy, 0.0)
	proof["dark_panel6_freq2"] = r7.get("block") == "dark-panel-6"
	var r8: Dictionary = state.source_serpulo_planet_generator_get_block_state(3, 5.0, Vector3(0, 0, 0), 0.0, 0.0, 0.0, arr, tars, true, Vector3(0, 0, 0), [], 0.0)
	proof["no_enemy_dst999"] = r8.get("block") == "r0c0" and r8.get("dst") == 999.0 and r8.get("metal_checked") == true
	var short_arr: Array = [arr[0], arr[1]]
	var r9: Dictionary = state.source_serpulo_planet_generator_get_block_state(3, 5.0, Vector3(0, 1, 0), 0.0, 1.0, 0.0, short_arr, tars, false, Vector3(0, 0, 0), [], 0.0)
	proof["row_clamp_uses_columns"] = r9.get("throws") == "ArrayIndexOutOfBoundsException" and r9.get("row") == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SerpuloPlanetGeneratorGetBlockProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
