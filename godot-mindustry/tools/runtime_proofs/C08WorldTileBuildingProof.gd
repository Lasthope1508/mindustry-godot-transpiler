extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.tileBuilding(int, int) (N2690): core/src/mindustry/core/World.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var build_tile: Dictionary = {"id": "center", "x": 2, "y": 3, "build": {"id": "build_a"}, "floor": "stone", "build_tile": null}
	var tile_a: Dictionary = {"id": "a", "x": 3, "y": 3, "build": {"id": "build_a"}, "floor": "stone", "build_tile": build_tile}
	var tile_b: Dictionary = {"id": "b", "x": 1, "y": 1, "build": null, "floor": "stone", "build_tile": null}
	var tiles: Dictionary = {"3,3": tile_a, "1,1": tile_b}
	proof["tile_building_with_build"] = state.source_world_tile_building_state(tiles, 10, 10, 3, 3).get("tile") == build_tile
	proof["tile_building_build_tile_identity"] = is_same(state.source_world_tile_building_state(tiles, 10, 10, 3, 3).get("tile"), build_tile)
	proof["tile_building_no_build_self"] = state.source_world_tile_building_state(tiles, 10, 10, 1, 1).get("tile") == tile_b
	proof["tile_building_self_identity"] = is_same(state.source_world_tile_building_state(tiles, 10, 10, 1, 1).get("tile"), tile_b)
	proof["tile_building_out_of_bounds"] = state.source_world_tile_building_state(tiles, 10, 10, 10, 3).get("tile") == null
	proof["tile_building_empty_slot"] = state.source_world_tile_building_state(tiles, 10, 10, 0, 0).get("tile") == null
	proof["tile_building_null_type"] = typeof(state.source_world_tile_building_state(tiles, 10, 10, 0, 0).get("tile")) == TYPE_NIL
	proof["tile_building_one_key"] = state.source_world_tile_building_state(tiles, 10, 10, 3, 3).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldTileBuildingProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
