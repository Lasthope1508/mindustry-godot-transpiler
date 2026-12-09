extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapObjectives.FlagObjective.toString() (N2637):
# MapObjectives.FlagObjective.toString() (core/src/mindustry/game/MapObjectives.java):
# public String toString(){
# return "flag: " + flag;
# Frame: flag is the objective flag name (MapObjectives.java:688); the frame hands the precomputed name.

	proof['flag_objective_to_string_named'] = map_objectives_state.source_map_objectives_flag_objective_to_string_state("alpha").get("to_string") == "flag: alpha"
	proof['flag_objective_to_string_empty_flag'] = map_objectives_state.source_map_objectives_flag_objective_to_string_state("").get("to_string") == "flag: "
	proof['flag_objective_to_string_prefix'] = map_objectives_state.source_map_objectives_flag_objective_to_string_state("alpha").get("to_string").begins_with("flag: ")
	proof['flag_objective_to_string_is_string'] = typeof(map_objectives_state.source_map_objectives_flag_objective_to_string_state("alpha").get("to_string")) == TYPE_STRING
	proof['flag_objective_to_string_idempotent'] = map_objectives_state.source_map_objectives_flag_objective_to_string_state("alpha") == map_objectives_state.source_map_objectives_flag_objective_to_string_state("alpha")
	proof['flag_objective_to_string_returns_string'] = typeof(map_objectives_state.source_map_objectives_flag_objective_to_string_state("").get("to_string")) == TYPE_STRING
	proof['flag_objective_to_string_result_has_key'] = map_objectives_state.source_map_objectives_flag_objective_to_string_state("alpha").has("to_string")
	proof['flag_objective_to_string_result_size_one'] = map_objectives_state.source_map_objectives_flag_objective_to_string_state("alpha").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FlagObjectiveToStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
