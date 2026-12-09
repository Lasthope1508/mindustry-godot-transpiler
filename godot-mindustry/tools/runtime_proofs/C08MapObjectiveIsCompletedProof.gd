extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapObjectives.MapObjective.isCompleted() (N2636):
# MapObjectives.MapObjective.isCompleted() (core/src/mindustry/game/MapObjectives.java):
# public final boolean isCompleted(){
# return completed;
# Frame: The frame hands the precomputed completed flag.

	proof['map_objective_is_completed_true'] = map_objectives_state.source_map_objectives_map_objective_is_completed_state(true).get("is_completed") == true
	proof['map_objective_is_completed_false'] = map_objectives_state.source_map_objectives_map_objective_is_completed_state(false).get("is_completed") == false
	proof['map_objective_is_completed_is_bool'] = typeof(map_objectives_state.source_map_objectives_map_objective_is_completed_state(true).get("is_completed")) == TYPE_BOOL
	proof['map_objective_is_completed_echo_false'] = map_objectives_state.source_map_objectives_map_objective_is_completed_state(false).get("is_completed") == false
	proof['map_objective_is_completed_idempotent'] = map_objectives_state.source_map_objectives_map_objective_is_completed_state(true) == map_objectives_state.source_map_objectives_map_objective_is_completed_state(true)
	proof['map_objective_is_completed_returns_bool'] = typeof(map_objectives_state.source_map_objectives_map_objective_is_completed_state(false).get("is_completed")) == TYPE_BOOL
	proof['map_objective_is_completed_result_has_key'] = map_objectives_state.source_map_objectives_map_objective_is_completed_state(true).has("is_completed")
	proof['map_objective_is_completed_result_size_one'] = map_objectives_state.source_map_objectives_map_objective_is_completed_state(true).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectiveIsCompletedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
