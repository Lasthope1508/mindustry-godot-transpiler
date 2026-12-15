extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var plain: Dictionary = state.source_erekir_planet_generator_get_color_state("regolith", Color(0.5, 0.25, 0.125, 1.0), 0.2, Color(0.9, 0.8, 0.7, 1.0), 0.1)
	proof["get_color_plain_block"] = plain.get("block") == "regolith" and plain.get("swapped") == false
	proof["get_color_alpha_from_albedo"] = plain.get("color") == Color(0.5, 0.25, 0.125, 0.8)
	var swapped: Dictionary = state.source_erekir_planet_generator_get_color_state("crystalline-stone", Color(0.5, 0.25, 0.125, 1.0), 0.2, Color(0.9, 0.8, 0.7, 1.0), 0.1)
	proof["get_color_crystalline_swaps"] = swapped.get("block") == "crystal-floor" and swapped.get("swapped") == true
	proof["get_color_swap_uses_crystal_color"] = swapped.get("color") == Color(0.9, 0.8, 0.7, 0.9)
	var crystal: Dictionary = state.source_erekir_planet_generator_get_color_state("crystal-floor", Color(0.9, 0.8, 0.7, 1.0), 0.1, Color(0.1, 0.1, 0.1, 1.0), 0.5)
	proof["get_color_crystal_floor_no_swap"] = crystal.get("block") == "crystal-floor" and crystal.get("swapped") == false and crystal.get("color") == Color(0.9, 0.8, 0.7, 0.9)
	proof["get_color_zero_albedo_alpha_one"] = state.source_erekir_planet_generator_get_color_state("rhyolite", Color(0.2, 0.3, 0.4, 0.0), 0.0, Color.BLACK, 0.0).get("color") == Color(0.2, 0.3, 0.4, 1.0)
	proof["get_color_full_albedo_alpha_zero"] = state.source_erekir_planet_generator_get_color_state("rhyolite", Color(0.2, 0.3, 0.4, 1.0), 1.0, Color.BLACK, 0.0).get("color") == Color(0.2, 0.3, 0.4, 0.0)
	var rgb: Color = state.source_erekir_planet_generator_get_color_state("carbon-stone", Color(0.11, 0.22, 0.33, 0.44), 0.3, Color.BLACK, 0.0).get("color")
	proof["get_color_rgb_preserved"] = rgb.r == Color(0.11, 0.22, 0.33).r and rgb.g == Color(0.11, 0.22, 0.33).g and rgb.b == Color(0.11, 0.22, 0.33).b

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ErekirPlanetGeneratorGetColorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
