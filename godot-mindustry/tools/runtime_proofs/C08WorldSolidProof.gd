extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.solid(int, int) (N2702): core/src/mindustry/core/World.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var tiles: Dictionary = {"2,3": {"solid": true, "passable": false, "block_solid": false, "fills_tile": false}, "4,3": {"solid": false, "passable": true, "block_solid": true, "fills_tile": true}}
	proof["solid_null_tile_true"] = state.source_world_solid_state(tiles, 0, 0).get("solid") == true
	proof["solid_tile_solid_true"] = state.source_world_solid_state(tiles, 2, 3).get("solid") == true
	proof["solid_tile_not_solid_false"] = state.source_world_solid_state(tiles, 4, 3).get("solid") == false
	proof["solid_block_solid_irrelevant"] = state.source_world_solid_state(tiles, 4, 3).get("solid") == false
	proof["solid_negative_coords_null_true"] = state.source_world_solid_state(tiles, -1, -2).get("solid") == true
	proof["solid_result_bool_type"] = typeof(state.source_world_solid_state(tiles, 2, 3).get("solid")) == TYPE_BOOL
	proof["solid_one_key"] = state.source_world_solid_state(tiles, 2, 3).size() == 1
	proof["solid_input_not_mutated"] = tiles.size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldSolidProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
