extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapObjectives.BuildCountObjective.toString() (N2636):
# MapObjectives.BuildCountObjective.toString() (core/src/mindustry/game/MapObjectives.java):
# public String toString(){
# return "buildCount: " + block + " x"  + count;
# Frame: Java concat is " x" + count with NO space after x -- the proof pins "buildCount: conveyor x3".

	proof['build_count_objective_to_string_conveyor_three'] = map_objectives_state.source_map_objectives_build_count_objective_to_string_state("conveyor", 3).get("to_string") == "buildCount: conveyor x3"
	proof['build_count_objective_to_string_router_one'] = map_objectives_state.source_map_objectives_build_count_objective_to_string_state("router", 1).get("to_string") == "buildCount: router x1"
	proof['build_count_objective_to_string_no_space_after_x'] = map_objectives_state.source_map_objectives_build_count_objective_to_string_state("conveyor", 3).get("to_string").contains(" x3") and not map_objectives_state.source_map_objectives_build_count_objective_to_string_state("conveyor", 3).get("to_string").contains("x 3")
	proof['build_count_objective_to_string_is_string'] = typeof(map_objectives_state.source_map_objectives_build_count_objective_to_string_state("conveyor", 3).get("to_string")) == TYPE_STRING
	proof['build_count_objective_to_string_idempotent'] = map_objectives_state.source_map_objectives_build_count_objective_to_string_state("conveyor", 3) == map_objectives_state.source_map_objectives_build_count_objective_to_string_state("conveyor", 3)
	proof['build_count_objective_to_string_returns_string'] = typeof(map_objectives_state.source_map_objectives_build_count_objective_to_string_state("router", 1).get("to_string")) == TYPE_STRING
	proof['build_count_objective_to_string_result_has_key'] = map_objectives_state.source_map_objectives_build_count_objective_to_string_state("conveyor", 3).has("to_string")
	proof['build_count_objective_to_string_result_size_one'] = map_objectives_state.source_map_objectives_build_count_objective_to_string_state("conveyor", 3).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BuildCountObjectiveToStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
