extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_serpulo_planet_generator_raw_height_state(3, 5.0, 42.7, 1.01, 0.04, Vector3(0, 0, 0), 0.0)
	proof["zero_noise_water_floor"] = absf(r.get("height") - 0.04 / 1.04) < 0.000001
	var r2: Dictionary = state.source_serpulo_planet_generator_raw_height_state(3, 5.0, 42.7, 1.01, 0.04, Vector3(0, 0, 0), 1.0)
	proof["pow_curve"] = absf(r2.get("height") - (pow(1.01, 2.3) + 0.04) / 1.04) < 0.000001
	proof["ops_params_exact"] = r.get("ops")[0][1] == 3 and r.get("ops")[0][2] == 7 and r.get("ops")[0][3] == 0.5 and absf(r.get("ops")[0][4] - 1.0 / 3.0) < 0.000001
	var r3: Dictionary = state.source_serpulo_planet_generator_raw_height_state(3, 5.0, 42.7, 1.01, 0.04, Vector3(1, 2, 3), 0.5)
	proof["y_offset_only"] = absf(r3.get("ops")[0][6] - (10.0 + 42.7)) < 0.0001 and r3.get("ops")[0][5] == 5.0 and r3.get("ops")[0][7] == 15.0
	proof["scl_scaling"] = r3.get("ops")[0][5] == 1.0 * 5.0 and r3.get("ops")[0][7] == 3.0 * 5.0
	var r4: Dictionary = state.source_serpulo_planet_generator_raw_height_state(3, 5.0, 42.7, 1.01, 0.04, Vector3(0, 0, 0), -0.5)
	proof["negative_noise_nan"] = is_nan(r4.get("height"))
	var r5: Dictionary = state.source_serpulo_planet_generator_raw_height_state(3, 5.0, 42.7, 1.0, 0.04, Vector3(0, 0, 0), 1.0)
	proof["water_offset_normalizes"] = absf(r5.get("height") - 1.0) < 0.000001
	var r6: Dictionary = state.source_serpulo_planet_generator_raw_height_state(99, 5.0, 42.7, 1.01, 0.04, Vector3(0, 0, 0), 0.5)
	proof["seed_passthrough"] = r6.get("ops")[0][1] == 99 and r.get("ops")[0][0] == "simplex_noise3d"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SerpuloPlanetGeneratorRawHeightProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
