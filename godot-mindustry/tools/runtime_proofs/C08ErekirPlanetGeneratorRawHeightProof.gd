extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var result: Dictionary = state.source_erekir_planet_generator_raw_height_state(2, 8.0, 0.7, 0.9, Vector3(0.1, -0.2, 0.3), 0.42)
	var op: Array = result.get("ops")[0]
	proof["raw_height_returns_noise"] = float(result.get("height")) == 0.42
	proof["raw_height_op_seed"] = op[0] == "simplex_noise3d" and op[1] == 2
	proof["raw_height_op_octaves_persistence"] = op[2] == 8.0 and absf(float(op[3]) - 0.7) < 0.000001
	proof["raw_height_op_scale_inverse"] = absf(float(op[4]) - 1.0 / 0.9) < 0.000001
	proof["raw_height_op_offsets"] = absf(float(op[5]) - 10.1) < 0.00001 and absf(float(op[6]) - 9.8) < 0.00001 and absf(float(op[7]) - 10.3) < 0.00001
	proof["raw_height_negative_noise"] = float(state.source_erekir_planet_generator_raw_height_state(2, 8.0, 0.7, 0.9, Vector3.ZERO, -0.35).get("height")) == -0.35
	var custom: Dictionary = state.source_erekir_planet_generator_raw_height_state(7, 4.0, 0.5, 2.0, Vector3(1, 1, 1), 0.1)
	proof["raw_height_custom_fields"] = custom.get("ops")[0][1] == 7 and custom.get("ops")[0][4] == 0.5
	var zero: Dictionary = state.source_erekir_planet_generator_raw_height_state(2, 8.0, 0.7, 0.9, Vector3.ZERO, 0.0)
	proof["raw_height_zero_position_offsets"] = zero.get("ops")[0][5] == 10.0 and zero.get("ops")[0][6] == 10.0 and zero.get("ops")[0][7] == 10.0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ErekirPlanetGeneratorRawHeightProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
