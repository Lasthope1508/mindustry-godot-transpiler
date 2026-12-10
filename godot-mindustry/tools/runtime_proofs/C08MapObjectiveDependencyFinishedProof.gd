extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.MapObjective.dependencyFinished() (N2658):
	# MapObjectives.java:217-225:
	# public final boolean dependencyFinished(){
	# if(depFinished) return true;
	# for(var parent : parents){
	# if(!parent.isCompleted()) return false;
	# }
	# return depFinished = true;
	# }
	# Frame: the frame hands the memo flag plus the
	# per-parent completion flags; the memo write
	# is NOT modeled -- GD is stateless.

	var result: Dictionary = state.source_map_objectives_map_objective_dependency_finished_state(false, [true, true])
	proof["dep_memo_true"] = state.source_map_objectives_map_objective_dependency_finished_state(true, [false]).get("finished") == true
	proof["dep_all_parents_done"] = result.get("finished") == true
	proof["dep_parent_incomplete"] = state.source_map_objectives_map_objective_dependency_finished_state(false, [true, false]).get("finished") == false
	proof["dep_no_parents"] = state.source_map_objectives_map_objective_dependency_finished_state(false, []).get("finished") == true
	proof["dep_single_parent_done"] = state.source_map_objectives_map_objective_dependency_finished_state(false, [true]).get("finished") == true
	proof["dep_returns_one_key_envelope"] = result.size() == 1 and result.has("finished")
	var again: Dictionary = state.source_map_objectives_map_objective_dependency_finished_state(false, [true, true])
	proof["dep_deterministic"] = again == result
	var third: Dictionary = state.source_map_objectives_map_objective_dependency_finished_state(false, [true, true])
	proof["dep_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectiveDependencyFinishedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
