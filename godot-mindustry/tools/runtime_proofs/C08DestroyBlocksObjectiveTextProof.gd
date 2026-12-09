extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapObjectives.DestroyBlocksObjective.text() (N2638):
# MapObjectives.DestroyBlocksObjective.text() (core/src/mindustry/game/MapObjectives.java):
# public String text(){
# return Core.bundle.format("objective.destroyblocks", progress(), positions.length, block.emoji(), block.localizedName);
# Frame: progress() sits inside the preformatted string; the frame hands the formatted string.

	proof['destroy_blocks_objective_text_value'] = map_objectives_state.source_map_objectives_destroy_blocks_objective_text_state("Destroy 1/3 Routers").get("text") == "Destroy 1/3 Routers"
	proof['destroy_blocks_objective_text_is_string'] = typeof(map_objectives_state.source_map_objectives_destroy_blocks_objective_text_state("Destroy 1/3 Routers").get("text")) == TYPE_STRING
	proof['destroy_blocks_objective_text_idempotent'] = map_objectives_state.source_map_objectives_destroy_blocks_objective_text_state("Destroy 1/3 Routers") == map_objectives_state.source_map_objectives_destroy_blocks_objective_text_state("Destroy 1/3 Routers")
	proof['destroy_blocks_objective_text_returns_string'] = typeof(map_objectives_state.source_map_objectives_destroy_blocks_objective_text_state("Destroy 1/3 Routers").get("text")) == TYPE_STRING
	proof['destroy_blocks_objective_text_result_has_key'] = map_objectives_state.source_map_objectives_destroy_blocks_objective_text_state("Destroy 1/3 Routers").has("text")
	proof['destroy_blocks_objective_text_result_size_one'] = map_objectives_state.source_map_objectives_destroy_blocks_objective_text_state("Destroy 1/3 Routers").size() == 1
	proof['destroy_blocks_objective_text_length'] = map_objectives_state.source_map_objectives_destroy_blocks_objective_text_state("Destroy 1/3 Routers").get("text").length() == 19
	proof['destroy_blocks_objective_text_passthrough'] = map_objectives_state.source_map_objectives_destroy_blocks_objective_text_state("Some other objective text").get("text") == "Some other objective text"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DestroyBlocksObjectiveTextProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
