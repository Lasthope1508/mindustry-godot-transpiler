extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.wallSolidFull(int, int) (N2702): core/src/mindustry/core/World.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var tiles: Dictionary = {"1,1": {"solid": false, "passable": false, "block_solid": true, "fills_tile": true}, "2,1": {"solid": false, "passable": false, "block_solid": true, "fills_tile": false}, "3,1": {"solid": false, "passable": false, "block_solid": false, "fills_tile": true}, "4,1": {"solid": false, "passable": false, "block_solid": false, "fills_tile": false}}
	proof["wall_solid_full_null_tile_true"] = state.source_world_wall_solid_full_state(tiles, 0, 0).get("wall_solid_full") == true
	proof["wall_solid_full_solid_and_fills_true"] = state.source_world_wall_solid_full_state(tiles, 1, 1).get("wall_solid_full") == true
	proof["wall_solid_full_solid_not_fills_false"] = state.source_world_wall_solid_full_state(tiles, 2, 1).get("wall_solid_full") == false
	proof["wall_solid_full_fills_not_solid_false"] = state.source_world_wall_solid_full_state(tiles, 3, 1).get("wall_solid_full") == false
	proof["wall_solid_full_neither_false"] = state.source_world_wall_solid_full_state(tiles, 4, 1).get("wall_solid_full") == false
	proof["wall_solid_full_negative_coords_null_true"] = state.source_world_wall_solid_full_state(tiles, -1, -2).get("wall_solid_full") == true
	proof["wall_solid_full_result_bool_type"] = typeof(state.source_world_wall_solid_full_state(tiles, 1, 1).get("wall_solid_full")) == TYPE_BOOL
	proof["wall_solid_full_one_key"] = state.source_world_wall_solid_full_state(tiles, 1, 1).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldWallSolidFullProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
