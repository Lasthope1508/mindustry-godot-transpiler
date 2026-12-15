extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_planet_generator_noise_state(0.5, 0.25, 7.0, 0.5, 4.0, 2.5, Vector3(1, 2, 3), 0.4)
	var ops: Array = r.get("ops")
	proof["value_product"] = absf(r.get("value") - 1.0) < 0.000001
	proof["project_op_first"] = ops[0] == ["project", 0.5, 0.25]
	proof["simplex_seed_zero"] = ops[1][0] == "simplex_noise3d" and ops[1][1] == 0
	proof["scale_inverted"] = ops[1][4] == 0.25
	proof["projected_coords_in_op"] = ops[1][5] == 1.0 and ops[1][6] == 2.0 and ops[1][7] == 3.0
	proof["octaves_falloff_passthrough"] = ops[1][2] == 7.0 and ops[1][3] == 0.5
	var neg: Dictionary = state.source_planet_generator_noise_state(0.0, 0.0, 1.0, 0.5, 1.0, 3.0, Vector3.ZERO, -0.5)
	proof["negative_noise_scales"] = neg.get("value") == -1.5
	proof["zero_mag_zero"] = state.source_planet_generator_noise_state(0.0, 0.0, 1.0, 0.5, 1.0, 0.0, Vector3.ZERO, 0.9).get("value") == 0.0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetGeneratorNoiseProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
