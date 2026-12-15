extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	proof["raw_temp_at_pole"] = absf(float(state.source_erekir_planet_generator_raw_temp_state(2, Vector3(0, 0, 1), 0.0).get("temp"))) < 0.000001
	proof["raw_temp_opposite_pole"] = absf(float(state.source_erekir_planet_generator_raw_temp_state(2, Vector3(0, 0, -1), 0.0).get("temp")) - 4.4) < 0.00001
	proof["raw_temp_equator"] = absf(float(state.source_erekir_planet_generator_raw_temp_state(2, Vector3(1, 0, 0), 0.0).get("temp")) - sqrt(2.0) * 2.2) < 0.00001
	proof["raw_temp_noise_subtracted"] = absf(float(state.source_erekir_planet_generator_raw_temp_state(2, Vector3(0, 0, 1), 0.5).get("temp")) + 1.45) < 0.00001
	var op: Array = state.source_erekir_planet_generator_raw_temp_state(2, Vector3(0.1, 0.2, 0.3), 0.0).get("ops")[0]
	proof["raw_temp_op_params"] = op[0] == "simplex_noise3d" and op[1] == 2 and op[2] == 8 and absf(float(op[3]) - 0.54) < 0.000001 and absf(float(op[4]) - 1.4) < 0.000001
	proof["raw_temp_op_offsets"] = absf(float(op[5]) - 10.1) < 0.00001 and absf(float(op[6]) - 10.2) < 0.00001 and absf(float(op[7]) - 10.3) < 0.00001
	proof["raw_temp_negative_result"] = float(state.source_erekir_planet_generator_raw_temp_state(2, Vector3(0, 0, 1), 1.0).get("temp")) < 0.0
	proof["raw_temp_nan_propagates"] = is_nan(float(state.source_erekir_planet_generator_raw_temp_state(2, Vector3(0, 0, 1), NAN).get("temp")))

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ErekirPlanetGeneratorRawTempProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
