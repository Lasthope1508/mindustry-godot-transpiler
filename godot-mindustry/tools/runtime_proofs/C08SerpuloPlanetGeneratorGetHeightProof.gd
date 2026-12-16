extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var water: float = 2.0 / 13.0
	proof["below_water_clamped"] = state.source_serpulo_planet_generator_get_height_state(0.1, water).get("height") == water
	proof["above_water_kept"] = state.source_serpulo_planet_generator_get_height_state(0.5, water).get("height") == 0.5
	proof["equal_kept"] = state.source_serpulo_planet_generator_get_height_state(water, water).get("height") == water
	proof["negative_clamped"] = state.source_serpulo_planet_generator_get_height_state(-1.0, water).get("height") == water
	proof["nan_raw_propagates"] = is_nan(state.source_serpulo_planet_generator_get_height_state(NAN, water).get("height"))
	proof["nan_water_propagates"] = is_nan(state.source_serpulo_planet_generator_get_height_state(0.5, NAN).get("height"))
	proof["zero_water"] = state.source_serpulo_planet_generator_get_height_state(0.5, 0.0).get("height") == 0.5 and state.source_serpulo_planet_generator_get_height_state(-1.0, 0.0).get("height") == 0.0
	proof["large_height_kept"] = state.source_serpulo_planet_generator_get_height_state(10.0, water).get("height") == 10.0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SerpuloPlanetGeneratorGetHeightProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
