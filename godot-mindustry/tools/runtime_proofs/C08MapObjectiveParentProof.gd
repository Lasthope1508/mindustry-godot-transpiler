extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.MapObjective.parent(MapObjective) (N2680):
	# core/src/mindustry/game/MapObjectives.java:245-248
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var parents: Array = ["existing_parent"]
	var result: Dictionary = state.source_map_objectives_map_objective_parent_state(parents, "new_parent", "self_objective")
	proof["parent_appends_parent_to_parents"] = result.get("parents") == ["existing_parent", "new_parent"]
	proof["parent_returns_self_descriptor"] = result.get("objective") == "self_objective"
	proof["parent_input_parents_not_mutated"] = parents == ["existing_parent"]
	proof["parent_append_order_preserved"] = state.source_map_objectives_map_objective_parent_state(["p1", "p2"], "p3", "self_objective").get("parents") == ["p1", "p2", "p3"]
	proof["parent_duplicate_parent_allowed"] = state.source_map_objectives_map_objective_parent_state(["new_parent"], "new_parent", "self_objective").get("parents") == ["new_parent", "new_parent"]
	proof["parent_empty_parents_start"] = state.source_map_objectives_map_objective_parent_state([], "new_parent", "self_objective").get("parents") == ["new_parent"]
	var fresh_parents: Array = ["p1"]
	var fresh: Dictionary = state.source_map_objectives_map_objective_parent_state(fresh_parents, "p2", "self_objective")
	fresh.get("parents").append("p3")
	proof["parent_result_is_fresh_array"] = fresh_parents == ["p1"] and fresh.get("parents") == ["p1", "p2", "p3"]
	proof["parent_two_key_envelope"] = result.size() == 2 and result.has("parents") and result.has("objective")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectiveParentProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
