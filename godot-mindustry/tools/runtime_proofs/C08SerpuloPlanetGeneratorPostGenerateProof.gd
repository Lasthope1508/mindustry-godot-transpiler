extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var tiles: Dictionary = {"w": 10}
	var none: Dictionary = state.source_serpulo_planet_generator_post_generate_state(tiles, false, 0, 0.5, 3, true)
	proof["post_generate_no_enemy_base"] = none.get("ops").is_empty() and none.get("spawns_set") == false
	var with_ground: Dictionary = state.source_serpulo_planet_generator_post_generate_state(tiles, true, 2, 0.5, 3, true)
	proof["post_generate_basegen_op"] = with_ground.get("ops") == [["basegen_post_generate"]]
	var waves: Dictionary = state.source_serpulo_planet_generator_post_generate_state(tiles, true, 0, 0.5, 3, true)
	proof["post_generate_waves_when_no_ground"] = waves.get("spawns_set") == true and waves.get("ops").size() == 2
	proof["post_generate_no_waves_with_ground"] = with_ground.get("spawns_set") == false
	proof["post_generate_waves_args"] = waves.get("ops")[1] == ["waves_generate", 0.5, 3, true, true, false]
	proof["post_generate_tiles_identity"] = is_same(waves.get("tiles"), tiles)
	proof["post_generate_op_order"] = waves.get("ops")[0] == ["basegen_post_generate"] and waves.get("ops")[1][0] == "waves_generate"
	proof["post_generate_negative_ground_no_waves"] = state.source_serpulo_planet_generator_post_generate_state(tiles, true, -1, 0.5, 3, false).get("spawns_set") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SerpuloPlanetGeneratorPostGenerateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
