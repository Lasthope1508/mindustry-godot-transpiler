extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapObjectives.CommandModeObjective.update() (N2637):
# MapObjectives.CommandModeObjective.update() (core/src/mindustry/game/MapObjectives.java):
# public boolean update(){
# return headless || control.input.selectedUnits.contains(u -> u.isCommandable() && u.command().hasCommand());
# Frame: control.input.selectedUnits.contains(...) is live input selection; the frame hands the precomputed bool.

	proof['command_mode_objective_update_headless'] = map_objectives_state.source_map_objectives_command_mode_objective_update_state(true, false).get("update") == true
	proof['command_mode_objective_update_selected'] = map_objectives_state.source_map_objectives_command_mode_objective_update_state(false, true).get("update") == true
	proof['command_mode_objective_update_neither'] = map_objectives_state.source_map_objectives_command_mode_objective_update_state(false, false).get("update") == false
	proof['command_mode_objective_update_both'] = map_objectives_state.source_map_objectives_command_mode_objective_update_state(true, true).get("update") == true
	proof['command_mode_objective_update_is_bool'] = typeof(map_objectives_state.source_map_objectives_command_mode_objective_update_state(true, false).get("update")) == TYPE_BOOL
	proof['command_mode_objective_update_idempotent'] = map_objectives_state.source_map_objectives_command_mode_objective_update_state(true, false) == map_objectives_state.source_map_objectives_command_mode_objective_update_state(true, false)
	proof['command_mode_objective_update_result_has_key'] = map_objectives_state.source_map_objectives_command_mode_objective_update_state(true, false).has("update")
	proof['command_mode_objective_update_result_size_one'] = map_objectives_state.source_map_objectives_command_mode_objective_update_state(true, false).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08CommandModeObjectiveUpdateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
