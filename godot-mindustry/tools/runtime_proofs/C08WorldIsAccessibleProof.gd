extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.isAccessible(int, int) (N2702): core/src/mindustry/core/World.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var open_tile: Dictionary = {"solid": false, "passable": true, "block_solid": false, "fills_tile": false}
	var wall_tile: Dictionary = {"solid": true, "passable": false, "block_solid": true, "fills_tile": true}
	proof["is_accessible_all_null_false"] = state.source_world_is_accessible_state({}, 5, 5).get("is_accessible") == false
	proof["is_accessible_down_open_true"] = state.source_world_is_accessible_state({"5,4": open_tile}, 5, 5).get("is_accessible") == true
	proof["is_accessible_up_open_true"] = state.source_world_is_accessible_state({"5,6": open_tile}, 5, 5).get("is_accessible") == true
	proof["is_accessible_left_open_true"] = state.source_world_is_accessible_state({"4,5": open_tile}, 5, 5).get("is_accessible") == true
	proof["is_accessible_right_open_true"] = state.source_world_is_accessible_state({"6,5": open_tile}, 5, 5).get("is_accessible") == true
	proof["is_accessible_all_walled_false"] = state.source_world_is_accessible_state({"5,4": wall_tile, "5,6": wall_tile, "4,5": wall_tile, "6,5": wall_tile}, 5, 5).get("is_accessible") == false
	proof["is_accessible_center_irrelevant"] = state.source_world_is_accessible_state({"5,5": open_tile}, 5, 5).get("is_accessible") == false
	proof["is_accessible_one_key"] = state.source_world_is_accessible_state({}, 5, 5).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldIsAccessibleProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
