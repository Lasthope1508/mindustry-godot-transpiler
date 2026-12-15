extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	proof["get_height_default_pow_mult"] = absf(float(state.source_erekir_planet_generator_get_height_state(0.5, 3.0, 1.6).get("height")) - 0.2) < 0.000001
	proof["get_height_zero"] = float(state.source_erekir_planet_generator_get_height_state(0.0, 3.0, 1.6).get("height")) == 0.0
	proof["get_height_one"] = absf(float(state.source_erekir_planet_generator_get_height_state(1.0, 3.0, 1.6).get("height")) - 1.6) < 0.000001
	proof["get_height_negative_raw"] = absf(float(state.source_erekir_planet_generator_get_height_state(-0.5, 3.0, 1.6).get("height")) + 0.2) < 0.000001
	proof["get_height_fractional_pow"] = absf(float(state.source_erekir_planet_generator_get_height_state(0.25, 0.5, 2.0).get("height")) - 1.0) < 0.000001
	proof["get_height_custom_fields"] = absf(float(state.source_erekir_planet_generator_get_height_state(2.0, 2.0, 0.5).get("height")) - 2.0) < 0.000001
	proof["get_height_nan_propagates"] = is_nan(float(state.source_erekir_planet_generator_get_height_state(NAN, 3.0, 1.6).get("height")))
	proof["get_height_above_one"] = absf(float(state.source_erekir_planet_generator_get_height_state(1.5, 3.0, 1.6).get("height")) - 5.4) < 0.00001

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ErekirPlanetGeneratorGetHeightProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
