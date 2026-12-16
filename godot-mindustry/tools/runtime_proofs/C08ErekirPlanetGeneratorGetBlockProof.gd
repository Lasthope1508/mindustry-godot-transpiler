extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var terrain: Array = ["regolith", "regolith", "regolith", "regolith", "yellow-stone", "rhyolite", "rhyolite", "carbon-stone"]
	var r: Dictionary = state.source_erekir_planet_generator_get_block_state(2, Vector3(0.25, -0.5, 0.75), 1.0, 0.5, 0.0, 0.0, terrain, 8, 2, 0.9, 0.3, 7, 2, 0.83, 0.28, 3.1, 0.3)
	proof["terrain_index_height"] = r.get("index") == 4 and r.get("block") == "yellow-stone" and absf(r.get("height") - 0.6) < 0.000001
	var r2: Dictionary = state.source_erekir_planet_generator_get_block_state(2, Vector3.ZERO, 0.29, 0.5, 0.0, 0.0, terrain, 8, 2, 0.9, 0.3, 7, 2, 0.83, 0.28, 3.1, 0.3)
	proof["crystalline_return"] = r2.get("block") == "crystalline-stone" and r2.get("ark_checked") == false
	var r3: Dictionary = state.source_erekir_planet_generator_get_block_state(2, Vector3.ZERO, 0.3, 0.0, 0.0, 0.0, terrain, 8, 2, 0.9, 0.3, 7, 2, 0.83, 0.28, 3.1, 0.3)
	proof["crystalline_threshold_strict"] = r3.get("block") == "carbon-stone"
	var r4: Dictionary = state.source_erekir_planet_generator_get_block_state(2, Vector3.ZERO, 0.59, 0.65, 0.0, 0.0, terrain, 8, 2, 0.9, 0.3, 7, 2, 0.83, 0.28, 3.1, 0.3)
	proof["carbon_return"] = r4.get("index") == 6 and r4.get("block") == "carbon-stone"
	var r5: Dictionary = state.source_erekir_planet_generator_get_block_state(2, Vector3.ZERO, 0.6, 0.65, 0.0, 0.0, terrain, 8, 2, 0.9, 0.3, 7, 2, 0.83, 0.28, 3.1, 0.3)
	proof["carbon_threshold_strict"] = r5.get("block") == "rhyolite"
	var r6: Dictionary = state.source_erekir_planet_generator_get_block_state(2, Vector3.ZERO, 1.0, 0.0, 0.0, 0.5, terrain, 8, 2, 0.9, 0.3, 7, 2, 0.83, 0.28, 3.1, 0.3)
	proof["ark_beryllic"] = r6.get("block") == "beryllic-stone" and r6.get("ark_checked") == true
	var r7: Dictionary = state.source_erekir_planet_generator_get_block_state(2, Vector3.ZERO, 2.9, 0.0, 0.0, 0.5, terrain, 8, 2, 0.9, 0.3, 7, 2, 0.83, 0.28, 3.1, 0.3)
	proof["ark_short_circuit_and_regolith"] = r7.get("ark_checked") == false and r7.get("block") == "regolith"
	var r8: Dictionary = state.source_erekir_planet_generator_get_block_state(2, Vector3.ZERO, 3.2, 0.0, 0.0, 0.5, terrain, 8, 2, 0.9, 0.3, 7, 2, 0.83, 0.28, 3.1, 0.3)
	proof["red_stone_override"] = r8.get("block") == "red-stone" and r8.get("ark_checked") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ErekirPlanetGeneratorGetBlockProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
