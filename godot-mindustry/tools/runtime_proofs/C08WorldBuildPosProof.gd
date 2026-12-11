extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.build(int) (N2690): core/src/mindustry/core/World.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var build_a: Dictionary = {"id": "build_a"}
	var tile_a: Dictionary = {"id": "a", "x": 2, "y": 3, "build": build_a, "floor": "stone", "build_tile": null}
	var tile_b: Dictionary = {"id": "b", "x": 1, "y": 1, "build": null, "floor": "stone", "build_tile": null}
	var tiles: Dictionary = {"2,3": tile_a, "1,1": tile_b}
	proof["build_pos_basic"] = state.source_world_build_pos_state(tiles, 10, 10, (2 << 16) | 3).get("build") == build_a
	proof["build_pos_identity"] = is_same(state.source_world_build_pos_state(tiles, 10, 10, (2 << 16) | 3).get("build"), build_a)
	proof["build_pos_no_build"] = state.source_world_build_pos_state(tiles, 10, 10, (1 << 16) | 1).get("build") == null
	proof["build_pos_out_of_bounds"] = state.source_world_build_pos_state(tiles, 10, 10, (10 << 16) | 3).get("build") == null
	proof["build_pos_negative_short"] = state.source_world_build_pos_state(tiles, 10, 10, ((-1 & 0xFFFF) << 16) | 3).get("build") == null
	proof["build_pos_empty_slot"] = state.source_world_build_pos_state(tiles, 10, 10, 0).get("build") == null
	proof["build_pos_null_type"] = typeof(state.source_world_build_pos_state(tiles, 10, 10, (1 << 16) | 1).get("build")) == TYPE_NIL
	proof["build_pos_one_key"] = state.source_world_build_pos_state(tiles, 10, 10, (2 << 16) | 3).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldBuildPosProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
