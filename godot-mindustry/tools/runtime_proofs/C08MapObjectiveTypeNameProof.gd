extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapObjectives.MapObjective.typeName() (N2636):
# MapObjectives.MapObjective.typeName() (core/src/mindustry/game/MapObjectives.java):
# public String typeName(){
# return Core.bundle == null ? className : Core.bundle.get("objective." + className.toLowerCase() + ".name", className);
# Frame: Core.bundle == null is the headless no-bundle branch; the frame hands localized-or-null.

	proof['map_objective_type_name_localized'] = map_objectives_state.source_map_objectives_map_objective_type_name_state("ResearchObjective", "Research").get("type_name") == "Research"
	proof['map_objective_type_name_fallback'] = map_objectives_state.source_map_objectives_map_objective_type_name_state("ResearchObjective", null).get("type_name") == "Research"
	proof['map_objective_type_name_no_suffix'] = map_objectives_state.source_map_objectives_map_objective_type_name_state("Timer", null).get("type_name") == "Timer"
	proof['map_objective_type_name_replace_all'] = map_objectives_state.source_map_objectives_map_objective_type_name_state("ObjectiveObjective", null).get("type_name") == ""
	proof['map_objective_type_name_is_string'] = typeof(map_objectives_state.source_map_objectives_map_objective_type_name_state("ResearchObjective", "Research").get("type_name")) == TYPE_STRING
	proof['map_objective_type_name_idempotent'] = map_objectives_state.source_map_objectives_map_objective_type_name_state("ResearchObjective", null) == map_objectives_state.source_map_objectives_map_objective_type_name_state("ResearchObjective", null)
	proof['map_objective_type_name_result_has_key'] = map_objectives_state.source_map_objectives_map_objective_type_name_state("ResearchObjective", null).has("type_name")
	proof['map_objective_type_name_result_size_one'] = map_objectives_state.source_map_objectives_map_objective_type_name_state("ResearchObjective", null).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectiveTypeNameProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
