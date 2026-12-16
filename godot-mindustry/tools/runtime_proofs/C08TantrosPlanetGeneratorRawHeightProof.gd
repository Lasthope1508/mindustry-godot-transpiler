extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_tantros_planet_generator_raw_height_state(1, Vector3(0.25, -0.5, 0.75), 0.42)
	proof["height_passthrough"] = r.get("height") == 0.42
	var r2: Dictionary = state.source_tantros_planet_generator_raw_height_state(1, Vector3.ZERO, -0.87)
	proof["negative_passthrough"] = r2.get("height") == -0.87
	proof["ops_seed"] = r.get("ops")[0][1] == 1
	proof["ops_octaves_persistence_scale"] = r.get("ops")[0][2] == 8 and r.get("ops")[0][3] == 0.7 and r.get("ops")[0][4] == 1.0
	proof["ops_position_components"] = r.get("ops")[0][5] == 0.25 and r.get("ops")[0][6] == -0.5 and r.get("ops")[0][7] == 0.75
	var r3: Dictionary = state.source_tantros_planet_generator_raw_height_state(7, Vector3.ZERO, 0.0)
	proof["zero_noise"] = r3.get("height") == 0.0 and r3.get("ops")[0][1] == 7
	var r4: Dictionary = state.source_tantros_planet_generator_raw_height_state(1, Vector3.ZERO, 0.123456)
	proof["fractional_noise"] = absf(r4.get("height") - 0.123456) < 0.0000001
	proof["ops_count_one"] = r.get("ops").size() == 1 and r.get("ops")[0][0] == "simplex_noise3d"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TantrosPlanetGeneratorRawHeightProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
