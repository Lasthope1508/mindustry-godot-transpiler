extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.buildWorld(float, float) (N2690): core/src/mindustry/core/World.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var build_a: Dictionary = {"id": "build_a"}
	var tile_a: Dictionary = {"id": "a", "x": 2, "y": 3, "build": build_a, "floor": "stone", "build_tile": null}
	var tile_origin: Dictionary = {"id": "origin", "x": 0, "y": 0, "build": {"id": "build_origin"}, "floor": "stone", "build_tile": null}
	var tiles: Dictionary = {"2,3": tile_a, "0,0": tile_origin}
	proof["build_world_xy_center"] = state.source_world_build_world_xy_state(tiles, 10, 10, 16.0, 24.0, 8).get("build") == build_a
	proof["build_world_xy_rounds_down"] = state.source_world_build_world_xy_state(tiles, 10, 10, 19.0, 27.0, 8).get("build") == build_a
	proof["build_world_xy_rounds_up"] = state.source_world_build_world_xy_state(tiles, 10, 10, 13.0, 21.0, 8).get("build") == build_a
	proof["build_world_xy_half_up"] = state.source_world_build_world_xy_state(tiles, 10, 10, 12.0, 20.0, 8).get("build") == build_a
	proof["build_world_xy_negative_half"] = state.source_world_build_world_xy_state(tiles, 10, 10, -4.0, -4.0, 8).get("build") == tile_origin.get("build")
	proof["build_world_xy_tilesize_frame"] = state.source_world_build_world_xy_state(tiles, 10, 10, 32.0, 48.0, 16).get("build") == build_a
	proof["build_world_xy_out_of_bounds"] = state.source_world_build_world_xy_state(tiles, 10, 10, 800.0, 24.0, 8).get("build") == null
	proof["build_world_xy_one_key"] = state.source_world_build_world_xy_state(tiles, 10, 10, 16.0, 24.0, 8).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldBuildWorldXyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
