extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapObjectives.MapObjective.qualified() (N2636):
# MapObjectives.MapObjective.qualified() (core/src/mindustry/game/MapObjectives.java):
# public boolean qualified(){
# return !completed && dependencyFinished();
# Frame: dependencyFinished() (with memoize-mutation) is NOT ported alongside; the frame hands its precomputed result.

	proof['map_objective_qualified_ready'] = map_objectives_state.source_map_objectives_map_objective_qualified_state(false, true).get("qualified") == true
	proof['map_objective_qualified_completed'] = map_objectives_state.source_map_objectives_map_objective_qualified_state(true, true).get("qualified") == false
	proof['map_objective_qualified_dep_unfinished'] = map_objectives_state.source_map_objectives_map_objective_qualified_state(false, false).get("qualified") == false
	proof['map_objective_qualified_is_bool'] = typeof(map_objectives_state.source_map_objectives_map_objective_qualified_state(false, true).get("qualified")) == TYPE_BOOL
	proof['map_objective_qualified_idempotent'] = map_objectives_state.source_map_objectives_map_objective_qualified_state(false, true) == map_objectives_state.source_map_objectives_map_objective_qualified_state(false, true)
	proof['map_objective_qualified_returns_bool'] = typeof(map_objectives_state.source_map_objectives_map_objective_qualified_state(true, false).get("qualified")) == TYPE_BOOL
	proof['map_objective_qualified_result_has_key'] = map_objectives_state.source_map_objectives_map_objective_qualified_state(false, true).has("qualified")
	proof['map_objective_qualified_result_size_one'] = map_objectives_state.source_map_objectives_map_objective_qualified_state(false, true).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectiveQualifiedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
