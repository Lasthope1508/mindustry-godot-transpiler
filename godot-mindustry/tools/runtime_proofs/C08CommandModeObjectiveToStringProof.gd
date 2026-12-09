extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapObjectives.CommandModeObjective.toString() (N2637):
# MapObjectives.CommandModeObjective.toString() (core/src/mindustry/game/MapObjectives.java):
# public String toString(){
# return "commandMode";
# Frame: The toString is a constant; no inputs.

	proof['command_mode_objective_to_string_value'] = map_objectives_state.source_map_objectives_command_mode_objective_to_string_state().get("to_string") == "commandMode"
	proof['command_mode_objective_to_string_is_string'] = typeof(map_objectives_state.source_map_objectives_command_mode_objective_to_string_state().get("to_string")) == TYPE_STRING
	proof['command_mode_objective_to_string_idempotent'] = map_objectives_state.source_map_objectives_command_mode_objective_to_string_state() == map_objectives_state.source_map_objectives_command_mode_objective_to_string_state()
	proof['command_mode_objective_to_string_returns_string'] = typeof(map_objectives_state.source_map_objectives_command_mode_objective_to_string_state().get("to_string")) == TYPE_STRING
	proof['command_mode_objective_to_string_result_has_key'] = map_objectives_state.source_map_objectives_command_mode_objective_to_string_state().has("to_string")
	proof['command_mode_objective_to_string_result_size_one'] = map_objectives_state.source_map_objectives_command_mode_objective_to_string_state().size() == 1
	proof['command_mode_objective_to_string_length'] = map_objectives_state.source_map_objectives_command_mode_objective_to_string_state().get("to_string").length() == 11
	proof['command_mode_objective_to_string_not_empty'] = not map_objectives_state.source_map_objectives_command_mode_objective_to_string_state().get("to_string").is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08CommandModeObjectiveToStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
