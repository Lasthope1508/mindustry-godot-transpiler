extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapObjectives.DestroyUnitsObjective.toString() (N2636):
# MapObjectives.DestroyUnitsObjective.toString() (core/src/mindustry/game/MapObjectives.java):
# public String toString(){
# return "destroyUnits: " + count;
# Frame: count is the target number of enemy units destroyed; the frame hands the precomputed count.

	proof['destroy_units_objective_to_string_ten'] = map_objectives_state.source_map_objectives_destroy_units_objective_to_string_state(10).get("to_string") == "destroyUnits: 10"
	proof['destroy_units_objective_to_string_zero'] = map_objectives_state.source_map_objectives_destroy_units_objective_to_string_state(0).get("to_string") == "destroyUnits: 0"
	proof['destroy_units_objective_to_string_prefix'] = map_objectives_state.source_map_objectives_destroy_units_objective_to_string_state(10).get("to_string").begins_with("destroyUnits: ")
	proof['destroy_units_objective_to_string_is_string'] = typeof(map_objectives_state.source_map_objectives_destroy_units_objective_to_string_state(10).get("to_string")) == TYPE_STRING
	proof['destroy_units_objective_to_string_idempotent'] = map_objectives_state.source_map_objectives_destroy_units_objective_to_string_state(10) == map_objectives_state.source_map_objectives_destroy_units_objective_to_string_state(10)
	proof['destroy_units_objective_to_string_returns_string'] = typeof(map_objectives_state.source_map_objectives_destroy_units_objective_to_string_state(0).get("to_string")) == TYPE_STRING
	proof['destroy_units_objective_to_string_result_has_key'] = map_objectives_state.source_map_objectives_destroy_units_objective_to_string_state(10).has("to_string")
	proof['destroy_units_objective_to_string_result_size_one'] = map_objectives_state.source_map_objectives_destroy_units_objective_to_string_state(10).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DestroyUnitsObjectiveToStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
