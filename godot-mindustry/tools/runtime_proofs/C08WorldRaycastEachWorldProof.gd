extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.raycastEachWorld(float, float, float, float, Raycaster) (N2715): core/src/mindustry/core/World.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	proof["raycast_each_world_delegates_visited_order"] = state.source_world_raycast_each_world_state(0, 0, 3, 1, []).get("visited") == [[0, 0], [1, 0], [2, 1], [3, 1]]
	proof["raycast_each_world_accept_stops_early"] = state.source_world_raycast_each_world_state(0, 0, 0, 3, [[0, 2]]).get("visited") == [[0, 0], [0, 1], [0, 2]]
	proof["raycast_each_world_same_tile_single_visit"] = state.source_world_raycast_each_world_state(2, 2, 2, 2, []).get("visited") == [[2, 2]]
	proof["raycast_each_world_reverse_diagonal_order"] = state.source_world_raycast_each_world_state(3, 3, 0, 0, [[1, 1]]).get("visited") == [[3, 3], [2, 2], [1, 1]]
	proof["raycast_each_world_steep_line_order"] = state.source_world_raycast_each_world_state(0, 0, 1, 3, []).get("visited") == [[0, 0], [0, 1], [1, 2], [1, 3]]
	proof["raycast_each_world_accept_at_start"] = state.source_world_raycast_each_world_state(0, 0, 3, 1, [[0, 0]]).get("visited") == [[0, 0]]
	proof["raycast_each_world_visited_pairs_int_type"] = typeof(state.source_world_raycast_each_world_state(0, 0, 3, 1, []).get("visited")[0][0]) == TYPE_INT
	proof["raycast_each_world_one_key"] = state.source_world_raycast_each_world_state(0, 0, 3, 1, []).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldRaycastEachWorldProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
