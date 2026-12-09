extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapObjectives.CommandModeObjective.text() (N2638):
# MapObjectives.CommandModeObjective.text() (core/src/mindustry/game/MapObjectives.java):
# public String text(){
# return Core.bundle.get("objective.command");
# Frame: Core.bundle.get is live bundle lookup; the frame hands the resolved string.

	proof['command_mode_objective_text_value'] = map_objectives_state.source_map_objectives_command_mode_objective_text_state("Command a unit").get("text") == "Command a unit"
	proof['command_mode_objective_text_is_string'] = typeof(map_objectives_state.source_map_objectives_command_mode_objective_text_state("Command a unit").get("text")) == TYPE_STRING
	proof['command_mode_objective_text_idempotent'] = map_objectives_state.source_map_objectives_command_mode_objective_text_state("Command a unit") == map_objectives_state.source_map_objectives_command_mode_objective_text_state("Command a unit")
	proof['command_mode_objective_text_returns_string'] = typeof(map_objectives_state.source_map_objectives_command_mode_objective_text_state("Command a unit").get("text")) == TYPE_STRING
	proof['command_mode_objective_text_result_has_key'] = map_objectives_state.source_map_objectives_command_mode_objective_text_state("Command a unit").has("text")
	proof['command_mode_objective_text_result_size_one'] = map_objectives_state.source_map_objectives_command_mode_objective_text_state("Command a unit").size() == 1
	proof['command_mode_objective_text_length'] = map_objectives_state.source_map_objectives_command_mode_objective_text_state("Command a unit").get("text").length() == 14
	proof['command_mode_objective_text_passthrough'] = map_objectives_state.source_map_objectives_command_mode_objective_text_state("Some other objective text").get("text") == "Some other objective text"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08CommandModeObjectiveTextProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
