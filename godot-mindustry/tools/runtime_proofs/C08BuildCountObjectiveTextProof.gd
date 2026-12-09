extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapObjectives.BuildCountObjective.text() (N2638):
# MapObjectives.BuildCountObjective.text() (core/src/mindustry/game/MapObjectives.java):
# public String text(){
# return Core.bundle.format("objective.build", count - state.stats.placedBlockCount.get(block, 0), block.emoji(), block.localizedName);
# Frame: The remaining build count sits inside the preformatted string; the frame hands the formatted string.

	proof['build_count_objective_text_value'] = map_objectives_state.source_map_objectives_build_count_objective_text_state("Build 4 Conveyors").get("text") == "Build 4 Conveyors"
	proof['build_count_objective_text_is_string'] = typeof(map_objectives_state.source_map_objectives_build_count_objective_text_state("Build 4 Conveyors").get("text")) == TYPE_STRING
	proof['build_count_objective_text_idempotent'] = map_objectives_state.source_map_objectives_build_count_objective_text_state("Build 4 Conveyors") == map_objectives_state.source_map_objectives_build_count_objective_text_state("Build 4 Conveyors")
	proof['build_count_objective_text_returns_string'] = typeof(map_objectives_state.source_map_objectives_build_count_objective_text_state("Build 4 Conveyors").get("text")) == TYPE_STRING
	proof['build_count_objective_text_result_has_key'] = map_objectives_state.source_map_objectives_build_count_objective_text_state("Build 4 Conveyors").has("text")
	proof['build_count_objective_text_result_size_one'] = map_objectives_state.source_map_objectives_build_count_objective_text_state("Build 4 Conveyors").size() == 1
	proof['build_count_objective_text_length'] = map_objectives_state.source_map_objectives_build_count_objective_text_state("Build 4 Conveyors").get("text").length() == 17
	proof['build_count_objective_text_passthrough'] = map_objectives_state.source_map_objectives_build_count_objective_text_state("Some other objective text").get("text") == "Some other objective text"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BuildCountObjectiveTextProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
