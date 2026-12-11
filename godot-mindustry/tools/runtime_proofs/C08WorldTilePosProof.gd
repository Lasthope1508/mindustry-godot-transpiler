extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.tile(int) (N2690): core/src/mindustry/core/World.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var tile_a: Dictionary = {"id": "a", "x": 2, "y": 3, "build": null, "floor": "stone", "build_tile": null}
	var tiles: Dictionary = {"2,3": tile_a}
	var pos: int = (2 << 16) | 3
	proof["tile_pos_basic"] = state.source_world_tile_pos_state(tiles, 10, 10, pos).get("tile") == tile_a
	proof["tile_pos_identity"] = is_same(state.source_world_tile_pos_state(tiles, 10, 10, pos).get("tile"), tile_a)
	proof["tile_pos_out_of_bounds"] = state.source_world_tile_pos_state(tiles, 10, 10, (10 << 16) | 3).get("tile") == null
	var neg_pos: int = ((-1 & 0xFFFF) << 16) | 3
	proof["tile_pos_negative_short"] = state.source_world_tile_pos_state(tiles, 10, 10, neg_pos).get("tile") == null
	proof["tile_pos_empty_slot"] = state.source_world_tile_pos_state(tiles, 10, 10, (0 << 16) | 0).get("tile") == null
	var wrap_pos: int = ((65538 & 0xFFFF) << 16) | 3
	proof["tile_pos_short_wrap"] = state.source_world_tile_pos_state(tiles, 10, 10, wrap_pos).get("tile") == tile_a
	proof["tile_pos_null_type"] = typeof(state.source_world_tile_pos_state(tiles, 10, 10, neg_pos).get("tile")) == TYPE_NIL
	proof["tile_pos_one_key"] = state.source_world_tile_pos_state(tiles, 10, 10, pos).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldTilePosProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
