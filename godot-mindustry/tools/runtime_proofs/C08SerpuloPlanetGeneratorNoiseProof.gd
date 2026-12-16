extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_serpulo_planet_generator_noise_state(3, 10.0, 20.0, 7.0, 0.5, 4.0, 2.0, Vector3(1, 2, 3), 0.25)
	proof["value_mag_multiply"] = r.get("value") == 0.5
	proof["projected_scaled_5"] = r.get("ops")[1][5] == 5.0 and r.get("ops")[1][6] == 10.0 and r.get("ops")[1][7] == 15.0
	proof["inverse_scl"] = r.get("ops")[1][4] == 0.25
	proof["seed_passthrough"] = r.get("ops")[1][1] == 3 and r.get("ops")[1][0] == "simplex_noise3d"
	proof["octaves_falloff_passthrough"] = r.get("ops")[1][2] == 7.0 and r.get("ops")[1][3] == 0.5
	proof["project_op_xy"] = r.get("ops")[0] == ["project", 10.0, 20.0]
	var r2: Dictionary = state.source_serpulo_planet_generator_noise_state(3, 10.0, 20.0, 7.0, 0.5, 4.0, 0.0, Vector3(1, 2, 3), 0.25)
	proof["zero_mag"] = r2.get("value") == 0.0
	var r3: Dictionary = state.source_serpulo_planet_generator_noise_state(3, 10.0, 20.0, 7.0, 0.5, 4.0, 2.0, Vector3(1, 2, 3), -0.25)
	proof["negative_noise_sign"] = r3.get("value") == -0.5

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SerpuloPlanetGeneratorNoiseProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
