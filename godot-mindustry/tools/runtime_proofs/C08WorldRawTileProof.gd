extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.rawTile(int, int) (N2690): core/src/mindustry/core/World.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var tile_a: Dictionary = {"id": "a", "x": 2, "y": 3, "build": null, "floor": "stone", "build_tile": null}
	var tiles: Dictionary = {"2,3": tile_a}
	proof["raw_tile_basic"] = state.source_world_raw_tile_state(tiles, 10, 10, 2, 3).get("tile") == tile_a
	proof["raw_tile_identity"] = is_same(state.source_world_raw_tile_state(tiles, 10, 10, 2, 3).get("tile"), tile_a)
	var empty: Dictionary = state.source_world_raw_tile_state(tiles, 10, 10, 0, 0)
	proof["raw_tile_empty_slot"] = empty.get("tile") == null and empty.get("error") == null
	proof["raw_tile_oob_error"] = state.source_world_raw_tile_state(tiles, 10, 10, 10, 3).get("error") == "10, 3 out of bounds: width=10, height=10"
	proof["raw_tile_negative_error"] = state.source_world_raw_tile_state(tiles, 10, 10, -1, 0).get("error") == "-1, 0 out of bounds: width=10, height=10"
	proof["raw_tile_edge_in_bounds"] = state.source_world_raw_tile_state(tiles, 10, 10, 9, 9).get("error") == null
	proof["raw_tile_error_null_type"] = typeof(state.source_world_raw_tile_state(tiles, 10, 10, 2, 3).get("error")) == TYPE_NIL
	proof["raw_tile_two_keys"] = state.source_world_raw_tile_state(tiles, 10, 10, 2, 3).size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldRawTileProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
