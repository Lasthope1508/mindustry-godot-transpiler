extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.MapObjective.child(MapObjective) (N2680):
	# core/src/mindustry/game/MapObjectives.java:238-242
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var child_parents: Array = ["existing_parent"]
	var children: Array = ["existing_child"]
	var result: Dictionary = state.source_map_objectives_map_objective_child_state(child_parents, children, "self_objective", "new_child")
	proof["child_appends_self_to_child_parents"] = result.get("child_parents") == ["existing_parent", "self_objective"]
	proof["child_appends_child_to_children"] = result.get("children") == ["existing_child", "new_child"]
	proof["child_returns_self_descriptor"] = result.get("objective") == "self_objective"
	proof["child_input_arrays_not_mutated"] = child_parents == ["existing_parent"] and children == ["existing_child"]
	proof["child_append_order_preserved"] = state.source_map_objectives_map_objective_child_state(["p1", "p2"], ["c1", "c2"], "self_objective", "c3").get("children") == ["c1", "c2", "c3"]
	var dup: Dictionary = state.source_map_objectives_map_objective_child_state(["self_objective"], ["new_child"], "self_objective", "new_child")
	proof["child_duplicate_child_allowed"] = dup.get("child_parents") == ["self_objective", "self_objective"] and dup.get("children") == ["new_child", "new_child"]
	var empty: Dictionary = state.source_map_objectives_map_objective_child_state([], [], "self_objective", "new_child")
	proof["child_empty_start"] = empty.get("child_parents") == ["self_objective"] and empty.get("children") == ["new_child"]
	proof["child_three_key_envelope"] = result.size() == 3 and result.has("child_parents") and result.has("children") and result.has("objective")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectiveChildProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
