extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var floor_in: Array = ["target", "other", "target", "other"]
	var block_in: Array = ["target", "target", "other", "other"]
	var result: Dictionary = state.source_basic_generator_scatter_state(2, 2, floor_in, block_in, "target", "dst", 0.5, [true, true, false, true])
	var floor: Array = result.get("floor")
	var block: Array = result.get("block")
	proof["scatter_floor_replaced"] = floor[0] == "dst"
	proof["scatter_block_replaced"] = block[1] == "dst" and floor[1] == "other"
	proof["scatter_floor_wins_else_if"] = floor[0] == "dst" and block[0] == "target"
	proof["scatter_chance_false_skips"] = floor[2] == "target"
	proof["scatter_no_target_keeps"] = floor[3] == "other" and block[3] == "other"
	proof["scatter_both_target_floor_only"] = block[0] == "target"
	proof["scatter_visited_x_major"] = result.get("visited") == [[0, 0], [0, 1], [1, 0], [1, 1]]
	proof["scatter_input_unmutated"] = floor_in[0] == "target" and block_in[1] == "target"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorScatterProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
