extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapObjectives.UnitCountObjective.update() (N2637):
# MapObjectives.UnitCountObjective.update() (core/src/mindustry/game/MapObjectives.java):
# public boolean update(){
# return state.rules.defaultTeam.data().countType(unit) >= count;
# Frame: state.rules.defaultTeam.data().countType(unit) is live; the frame hands the precomputed unit count.

	proof['unit_count_objective_update_met'] = map_objectives_state.source_map_objectives_unit_count_objective_update_state(5, 5).get("update") == true
	proof['unit_count_objective_update_above'] = map_objectives_state.source_map_objectives_unit_count_objective_update_state(7, 5).get("update") == true
	proof['unit_count_objective_update_below'] = map_objectives_state.source_map_objectives_unit_count_objective_update_state(4, 5).get("update") == false
	proof['unit_count_objective_update_zero_target'] = map_objectives_state.source_map_objectives_unit_count_objective_update_state(0, 0).get("update") == true
	proof['unit_count_objective_update_is_bool'] = typeof(map_objectives_state.source_map_objectives_unit_count_objective_update_state(5, 5).get("update")) == TYPE_BOOL
	proof['unit_count_objective_update_idempotent'] = map_objectives_state.source_map_objectives_unit_count_objective_update_state(5, 5) == map_objectives_state.source_map_objectives_unit_count_objective_update_state(5, 5)
	proof['unit_count_objective_update_result_has_key'] = map_objectives_state.source_map_objectives_unit_count_objective_update_state(5, 5).has("update")
	proof['unit_count_objective_update_result_size_one'] = map_objectives_state.source_map_objectives_unit_count_objective_update_state(5, 5).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnitCountObjectiveUpdateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
