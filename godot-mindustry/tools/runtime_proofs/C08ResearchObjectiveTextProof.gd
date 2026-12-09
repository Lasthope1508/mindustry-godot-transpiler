extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapObjectives.ResearchObjective.text() (N2638):
# MapObjectives.ResearchObjective.text() (core/src/mindustry/game/MapObjectives.java):
# public String text(){
# return Core.bundle.format("objective.research", content.emoji(), content.localizedName);
# Frame: Core.bundle.format is live bundle formatting; the frame hands the preformatted string.

	proof['research_objective_text_value'] = map_objectives_state.source_map_objectives_research_objective_text_state("Research Copper").get("text") == "Research Copper"
	proof['research_objective_text_is_string'] = typeof(map_objectives_state.source_map_objectives_research_objective_text_state("Research Copper").get("text")) == TYPE_STRING
	proof['research_objective_text_idempotent'] = map_objectives_state.source_map_objectives_research_objective_text_state("Research Copper") == map_objectives_state.source_map_objectives_research_objective_text_state("Research Copper")
	proof['research_objective_text_returns_string'] = typeof(map_objectives_state.source_map_objectives_research_objective_text_state("Research Copper").get("text")) == TYPE_STRING
	proof['research_objective_text_result_has_key'] = map_objectives_state.source_map_objectives_research_objective_text_state("Research Copper").has("text")
	proof['research_objective_text_result_size_one'] = map_objectives_state.source_map_objectives_research_objective_text_state("Research Copper").size() == 1
	proof['research_objective_text_length'] = map_objectives_state.source_map_objectives_research_objective_text_state("Research Copper").get("text").length() == 15
	proof['research_objective_text_passthrough'] = map_objectives_state.source_map_objectives_research_objective_text_state("Some other objective text").get("text") == "Some other objective text"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ResearchObjectiveTextProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
