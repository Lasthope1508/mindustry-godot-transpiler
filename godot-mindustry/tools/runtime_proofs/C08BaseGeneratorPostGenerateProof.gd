extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}


	var tiles: Array = [
		{"id": 1, "is_center": true, "team": "wave", "block_kind": "power_node", "power_status": 0.0},
		{"id": 2, "is_center": true, "team": "wave", "block_kind": "battery", "power_status": 0.25},
		{"id": 3, "is_center": false, "team": "wave", "block_kind": "battery", "power_status": 0.5},
		{"id": 4, "is_center": true, "team": "player", "block_kind": "power_node", "power_status": 0.0},
		{"id": 5, "is_center": true, "team": "wave", "block_kind": "wall", "power_status": 0.0},
	]
	var early: Dictionary = state.source_base_generator_post_generate_state(false, tiles, "wave")
	proof["base_generator_post_generate_null_tiles_early"] = early.get("returned_early") == true and early.get("ops").is_empty() and early.get("tiles").is_empty()
	var result: Dictionary = state.source_base_generator_post_generate_state(true, tiles, "wave")
	proof["base_generator_post_generate_power_node_ops"] = result.get("ops")[0] == ["configure_any", 1, []] and result.get("ops")[1] == ["placed", 1]
	proof["base_generator_post_generate_battery_status"] = result.get("ops")[2] == ["set_power_status", 2, 1.0] and result.get("tiles")[1].get("power_status") == 1.0
	proof["base_generator_post_generate_skips_non_center"] = result.get("tiles")[2].get("power_status") == 0.5
	proof["base_generator_post_generate_skips_other_team"] = result.get("ops").size() == 3
	proof["base_generator_post_generate_skips_other_block"] = result.get("tiles").size() == 5 and result.get("returned_early") == false
	proof["base_generator_post_generate_visited_order"] = result.get("ops")[0][1] == 1 and result.get("ops")[2][1] == 2
	proof["base_generator_post_generate_input_not_mutated"] = tiles[1].get("power_status") == 0.25

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BaseGeneratorPostGenerateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
