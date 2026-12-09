extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapObjectives.ResearchObjective.toString() (N2636):
# MapObjectives.ResearchObjective.toString() (core/src/mindustry/game/MapObjectives.java):
# public String toString(){
# return "research: " + content;
# Frame: content is the researched content; the frame hands its precomputed name.

	proof['research_objective_to_string_copper'] = map_objectives_state.source_map_objectives_research_objective_to_string_state("copper").get("to_string") == "research: copper"
	proof['research_objective_to_string_silicon'] = map_objectives_state.source_map_objectives_research_objective_to_string_state("silicon").get("to_string") == "research: silicon"
	proof['research_objective_to_string_prefix'] = map_objectives_state.source_map_objectives_research_objective_to_string_state("copper").get("to_string").begins_with("research: ")
	proof['research_objective_to_string_is_string'] = typeof(map_objectives_state.source_map_objectives_research_objective_to_string_state("copper").get("to_string")) == TYPE_STRING
	proof['research_objective_to_string_idempotent'] = map_objectives_state.source_map_objectives_research_objective_to_string_state("copper") == map_objectives_state.source_map_objectives_research_objective_to_string_state("copper")
	proof['research_objective_to_string_returns_string'] = typeof(map_objectives_state.source_map_objectives_research_objective_to_string_state("silicon").get("to_string")) == TYPE_STRING
	proof['research_objective_to_string_result_has_key'] = map_objectives_state.source_map_objectives_research_objective_to_string_state("copper").has("to_string")
	proof['research_objective_to_string_result_size_one'] = map_objectives_state.source_map_objectives_research_objective_to_string_state("copper").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ResearchObjectiveToStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
