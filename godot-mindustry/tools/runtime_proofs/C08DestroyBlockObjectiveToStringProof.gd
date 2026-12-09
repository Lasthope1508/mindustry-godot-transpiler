extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapObjectives.DestroyBlockObjective.toString() (N2636):
# MapObjectives.DestroyBlockObjective.toString() (core/src/mindustry/game/MapObjectives.java):
# public String toString(){
# return "destroyBlock: " + block  + ":" + team + " " + pos;
# Frame: Java Point2.toString is "(x, y)"; the frame hands the precomputed tile coordinates.

	proof['destroy_block_objective_to_string_router'] = map_objectives_state.source_map_objectives_destroy_block_objective_to_string_state("router", "crux", 3, 4).get("to_string") == "destroyBlock: router:crux (3, 4)"
	proof['destroy_block_objective_to_string_conveyor'] = map_objectives_state.source_map_objectives_destroy_block_objective_to_string_state("conveyor", "sharded", 0, 0).get("to_string") == "destroyBlock: conveyor:sharded (0, 0)"
	proof['destroy_block_objective_to_string_point_format'] = map_objectives_state.source_map_objectives_destroy_block_objective_to_string_state("router", "crux", 3, 4).get("to_string").contains("(3, 4)")
	proof['destroy_block_objective_to_string_is_string'] = typeof(map_objectives_state.source_map_objectives_destroy_block_objective_to_string_state("router", "crux", 3, 4).get("to_string")) == TYPE_STRING
	proof['destroy_block_objective_to_string_idempotent'] = map_objectives_state.source_map_objectives_destroy_block_objective_to_string_state("router", "crux", 3, 4) == map_objectives_state.source_map_objectives_destroy_block_objective_to_string_state("router", "crux", 3, 4)
	proof['destroy_block_objective_to_string_returns_string'] = typeof(map_objectives_state.source_map_objectives_destroy_block_objective_to_string_state("conveyor", "sharded", 0, 0).get("to_string")) == TYPE_STRING
	proof['destroy_block_objective_to_string_result_has_key'] = map_objectives_state.source_map_objectives_destroy_block_objective_to_string_state("router", "crux", 3, 4).has("to_string")
	proof['destroy_block_objective_to_string_result_size_one'] = map_objectives_state.source_map_objectives_destroy_block_objective_to_string_state("router", "crux", 3, 4).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DestroyBlockObjectiveToStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
