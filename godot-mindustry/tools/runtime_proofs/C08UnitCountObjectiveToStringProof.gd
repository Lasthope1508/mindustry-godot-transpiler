extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapObjectives.UnitCountObjective.toString() (N2636):
# MapObjectives.UnitCountObjective.toString() (core/src/mindustry/game/MapObjectives.java):
# public String toString(){
# return "unitCount: " + unit + " x"  + count;
# Frame: Java concat is " x" + count with NO space after x -- the proof pins "unitCount: dagger x10".

	proof['unit_count_objective_to_string_dagger_ten'] = map_objectives_state.source_map_objectives_unit_count_objective_to_string_state("dagger", 10).get("to_string") == "unitCount: dagger x10"
	proof['unit_count_objective_to_string_nova_one'] = map_objectives_state.source_map_objectives_unit_count_objective_to_string_state("nova", 1).get("to_string") == "unitCount: nova x1"
	proof['unit_count_objective_to_string_no_space_after_x'] = map_objectives_state.source_map_objectives_unit_count_objective_to_string_state("dagger", 10).get("to_string").contains(" x10") and not map_objectives_state.source_map_objectives_unit_count_objective_to_string_state("dagger", 10).get("to_string").contains("x 10")
	proof['unit_count_objective_to_string_is_string'] = typeof(map_objectives_state.source_map_objectives_unit_count_objective_to_string_state("dagger", 10).get("to_string")) == TYPE_STRING
	proof['unit_count_objective_to_string_idempotent'] = map_objectives_state.source_map_objectives_unit_count_objective_to_string_state("dagger", 10) == map_objectives_state.source_map_objectives_unit_count_objective_to_string_state("dagger", 10)
	proof['unit_count_objective_to_string_returns_string'] = typeof(map_objectives_state.source_map_objectives_unit_count_objective_to_string_state("nova", 1).get("to_string")) == TYPE_STRING
	proof['unit_count_objective_to_string_result_has_key'] = map_objectives_state.source_map_objectives_unit_count_objective_to_string_state("dagger", 10).has("to_string")
	proof['unit_count_objective_to_string_result_size_one'] = map_objectives_state.source_map_objectives_unit_count_objective_to_string_state("dagger", 10).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnitCountObjectiveToStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
