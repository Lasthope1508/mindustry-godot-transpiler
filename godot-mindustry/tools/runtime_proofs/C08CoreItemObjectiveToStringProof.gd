extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapObjectives.CoreItemObjective.toString() (N2636):
# MapObjectives.CoreItemObjective.toString() (core/src/mindustry/game/MapObjectives.java):
# public String toString(){
# return "coreItem: " + item + " x"  + amount;
# Frame: Java concat is " x" + amount with NO space after x -- the proof pins "coreItem: copper x5".

	proof['core_item_objective_to_string_copper_five'] = map_objectives_state.source_map_objectives_core_item_objective_to_string_state("copper", 5).get("to_string") == "coreItem: copper x5"
	proof['core_item_objective_to_string_silicon_one'] = map_objectives_state.source_map_objectives_core_item_objective_to_string_state("silicon", 1).get("to_string") == "coreItem: silicon x1"
	proof['core_item_objective_to_string_no_space_after_x'] = map_objectives_state.source_map_objectives_core_item_objective_to_string_state("copper", 5).get("to_string").contains(" x5") and not map_objectives_state.source_map_objectives_core_item_objective_to_string_state("copper", 5).get("to_string").contains("x 5")
	proof['core_item_objective_to_string_is_string'] = typeof(map_objectives_state.source_map_objectives_core_item_objective_to_string_state("copper", 5).get("to_string")) == TYPE_STRING
	proof['core_item_objective_to_string_idempotent'] = map_objectives_state.source_map_objectives_core_item_objective_to_string_state("copper", 5) == map_objectives_state.source_map_objectives_core_item_objective_to_string_state("copper", 5)
	proof['core_item_objective_to_string_returns_string'] = typeof(map_objectives_state.source_map_objectives_core_item_objective_to_string_state("silicon", 1).get("to_string")) == TYPE_STRING
	proof['core_item_objective_to_string_result_has_key'] = map_objectives_state.source_map_objectives_core_item_objective_to_string_state("copper", 5).has("to_string")
	proof['core_item_objective_to_string_result_size_one'] = map_objectives_state.source_map_objectives_core_item_objective_to_string_state("copper", 5).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08CoreItemObjectiveToStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
