extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapObjectives.DestroyCoreObjective.update() (N2637):
# MapObjectives.DestroyCoreObjective.update() (core/src/mindustry/game/MapObjectives.java):
# public boolean update(){
# return state.rules.waveTeam.cores().size == 0;
# Frame: state.rules.waveTeam.cores().size is live; the frame hands the precomputed core count.

	proof['destroy_core_objective_update_no_cores'] = map_objectives_state.source_map_objectives_destroy_core_objective_update_state(0).get("update") == true
	proof['destroy_core_objective_update_one_core'] = map_objectives_state.source_map_objectives_destroy_core_objective_update_state(1).get("update") == false
	proof['destroy_core_objective_update_many_cores'] = map_objectives_state.source_map_objectives_destroy_core_objective_update_state(5).get("update") == false
	proof['destroy_core_objective_update_is_bool'] = typeof(map_objectives_state.source_map_objectives_destroy_core_objective_update_state(0).get("update")) == TYPE_BOOL
	proof['destroy_core_objective_update_idempotent'] = map_objectives_state.source_map_objectives_destroy_core_objective_update_state(0) == map_objectives_state.source_map_objectives_destroy_core_objective_update_state(0)
	proof['destroy_core_objective_update_returns_bool'] = typeof(map_objectives_state.source_map_objectives_destroy_core_objective_update_state(1).get("update")) == TYPE_BOOL
	proof['destroy_core_objective_update_result_has_key'] = map_objectives_state.source_map_objectives_destroy_core_objective_update_state(0).has("update")
	proof['destroy_core_objective_update_result_size_one'] = map_objectives_state.source_map_objectives_destroy_core_objective_update_state(0).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DestroyCoreObjectiveUpdateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
