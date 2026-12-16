extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var arr: Array = [["redmat", "redmat", "darksand", "bluemat", "bluemat"]]
	var r: Dictionary = state.source_tantros_planet_generator_get_block_state(1, Vector3(0.25, -0.5, 0.75), 0.0, 0.5, arr)
	proof["arr_cell_redmat"] = r.get("block") == "redmat" and r.get("col") == 0
	var r2: Dictionary = state.source_tantros_planet_generator_get_block_state(1, Vector3.ZERO, 0.5, 0.5, arr)
	proof["col_index_height"] = r2.get("col") == 3 and r2.get("block") == "bluemat"
	var r3: Dictionary = state.source_tantros_planet_generator_get_block_state(1, Vector3.ZERO, 1.0, 0.5, arr)
	proof["height_scale_clamp"] = r3.get("height") == 1.0 and r3.get("col") == 4 and absf(r2.get("height") - 0.6) < 0.000001
	proof["temp_row_zero"] = r.get("row") == 0 and r.get("temp") == 0.5
	var r4: Dictionary = state.source_tantros_planet_generator_get_block_state(1, Vector3.ZERO, 0.0, 1.0, arr)
	proof["temp_ge_one_throws"] = r4.get("throws") == "ArrayIndexOutOfBoundsException" and r4.get("row") == 1
	var r5: Dictionary = state.source_tantros_planet_generator_get_block_state(1, Vector3.ZERO, 0.0, -0.5, arr)
	proof["negative_temp_row_clamp"] = r5.get("row") == 0 and r5.get("throws") == ""
	proof["ops_temp_coords_doubled"] = r.get("ops")[1] == ["simplex_noise3d", 1, 8, 0.6, 0.5, 0.5, 98.0, 1.5]
	var r6: Dictionary = state.source_tantros_planet_generator_get_block_state(1, Vector3.ZERO, NAN, 0.5, arr)
	proof["height_nan_col_zero"] = r6.get("col") == 0 and r6.get("block") == "redmat"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TantrosPlanetGeneratorGetBlockProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
