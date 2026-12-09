extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapObjectives.TimerObjective.toString() (N2636):
# MapObjectives.TimerObjective.toString() (core/src/mindustry/game/MapObjectives.java):
# public String toString(){
# return "timer: " + duration;
# Frame: duration is a float; GD str(2.0) is "2" while Java Float.toString gives "2.0" -- the frame hands the precomputed Java string, GD never formats the float.

	proof['timer_objective_to_string_two'] = map_objectives_state.source_map_objectives_timer_objective_to_string_state("2.0").get("to_string") == "timer: 2.0"
	proof['timer_objective_to_string_half'] = map_objectives_state.source_map_objectives_timer_objective_to_string_state("0.5").get("to_string") == "timer: 0.5"
	proof['timer_objective_to_string_keeps_trailing_zero'] = map_objectives_state.source_map_objectives_timer_objective_to_string_state("2.0").get("to_string").ends_with("2.0")
	proof['timer_objective_to_string_is_string'] = typeof(map_objectives_state.source_map_objectives_timer_objective_to_string_state("2.0").get("to_string")) == TYPE_STRING
	proof['timer_objective_to_string_idempotent'] = map_objectives_state.source_map_objectives_timer_objective_to_string_state("2.0") == map_objectives_state.source_map_objectives_timer_objective_to_string_state("2.0")
	proof['timer_objective_to_string_returns_string'] = typeof(map_objectives_state.source_map_objectives_timer_objective_to_string_state("0.5").get("to_string")) == TYPE_STRING
	proof['timer_objective_to_string_result_has_key'] = map_objectives_state.source_map_objectives_timer_objective_to_string_state("2.0").has("to_string")
	proof['timer_objective_to_string_result_size_one'] = map_objectives_state.source_map_objectives_timer_objective_to_string_state("2.0").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TimerObjectiveToStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
