extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapObjectives.DestroyBlocksObjective.toString() (N2636):
# MapObjectives.DestroyBlocksObjective.toString() (core/src/mindustry/game/MapObjectives.java):
# public String toString(){
# return "destroyBlocks: " + block + ":" + team + " " + Arrays.toString(positions);
# Frame: Java Arrays.toString(positions) is "[(x1, y1), (x2, y2)]"; the frame hands the precomputed string.

	proof['destroy_blocks_objective_to_string_two'] = map_objectives_state.source_map_objectives_destroy_blocks_objective_to_string_state("router", "crux", "[(1, 2), (3, 4)]").get("to_string") == "destroyBlocks: router:crux [(1, 2), (3, 4)]"
	proof['destroy_blocks_objective_to_string_empty'] = map_objectives_state.source_map_objectives_destroy_blocks_objective_to_string_state("router", "crux", "[]").get("to_string") == "destroyBlocks: router:crux []"
	proof['destroy_blocks_objective_to_string_bracket_format'] = map_objectives_state.source_map_objectives_destroy_blocks_objective_to_string_state("router", "crux", "[(1, 2), (3, 4)]").get("to_string").begins_with("destroyBlocks: router:crux [")
	proof['destroy_blocks_objective_to_string_is_string'] = typeof(map_objectives_state.source_map_objectives_destroy_blocks_objective_to_string_state("router", "crux", "[(1, 2), (3, 4)]").get("to_string")) == TYPE_STRING
	proof['destroy_blocks_objective_to_string_idempotent'] = map_objectives_state.source_map_objectives_destroy_blocks_objective_to_string_state("router", "crux", "[(1, 2), (3, 4)]") == map_objectives_state.source_map_objectives_destroy_blocks_objective_to_string_state("router", "crux", "[(1, 2), (3, 4)]")
	proof['destroy_blocks_objective_to_string_returns_string'] = typeof(map_objectives_state.source_map_objectives_destroy_blocks_objective_to_string_state("router", "crux", "[]").get("to_string")) == TYPE_STRING
	proof['destroy_blocks_objective_to_string_result_has_key'] = map_objectives_state.source_map_objectives_destroy_blocks_objective_to_string_state("router", "crux", "[(1, 2), (3, 4)]").has("to_string")
	proof['destroy_blocks_objective_to_string_result_size_one'] = map_objectives_state.source_map_objectives_destroy_blocks_objective_to_string_state("router", "crux", "[(1, 2), (3, 4)]").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DestroyBlocksObjectiveToStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
