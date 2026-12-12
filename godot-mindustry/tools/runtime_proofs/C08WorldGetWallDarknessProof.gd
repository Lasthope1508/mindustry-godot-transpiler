extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.getWallDarkness(Tile) (N2715): core/src/mindustry/core/World.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var grid: Array = []
	for i in range(81):
		grid.append(true)
	proof["wall_darkness_not_darkened_zero"] = state.source_world_get_wall_darkness_state(9, 9, grid, 4, 4, false).get("wall_darkness") == 0
	proof["wall_darkness_all_darkened_center_four"] = state.source_world_get_wall_darkness_state(9, 9, grid, 4, 4, true).get("wall_darkness") == 4
	proof["wall_darkness_all_darkened_corner_four"] = state.source_world_get_wall_darkness_state(9, 9, grid, 0, 0, true).get("wall_darkness") == 4
	var open_two: Array = grid.duplicate()
	open_two[4 * 9 + 6] = false
	proof["wall_darkness_open_at_distance_two_one"] = state.source_world_get_wall_darkness_state(9, 9, open_two, 4, 4, true).get("wall_darkness") == 1
	var open_adjacent: Array = grid.duplicate()
	open_adjacent[4 * 9 + 5] = false
	proof["wall_darkness_open_adjacent_zero"] = state.source_world_get_wall_darkness_state(9, 9, open_adjacent, 4, 4, true).get("wall_darkness") == 0
	var big: Array = []
	for i in range(169):
		big.append(true)
	big[11 * 13 + 6] = false
	proof["wall_darkness_open_beyond_radius_four"] = state.source_world_get_wall_darkness_state(13, 13, big, 6, 6, true).get("wall_darkness") == 4
	proof["wall_darkness_result_int_type"] = typeof(state.source_world_get_wall_darkness_state(9, 9, grid, 4, 4, true).get("wall_darkness")) == TYPE_INT
	proof["wall_darkness_one_key"] = state.source_world_get_wall_darkness_state(9, 9, grid, 4, 4, true).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldGetWallDarknessProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
