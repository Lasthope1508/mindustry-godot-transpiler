extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.ObjectiveMarker.typeName() (N2658):
	# MapObjectives.java:773-776:
	# public String typeName(){
	# String className = getClass().getSimpleName().replace("Marker", "");
	# return Core.bundle == null ? className : Core.bundle.get("marker." + className.toLowerCase() + ".name", className);
	# }
	# Frame: the frame hands the class simple name
	# plus the localized-or-null bundle value.

	var result: Dictionary = state.source_map_objectives_objective_marker_type_name_state("ResearchMarker", "Research name")
	proof["type_name_localized"] = result.get("type_name") == "Research name"
	proof["type_name_fallback"] = state.source_map_objectives_objective_marker_type_name_state("ResearchMarker", null).get("type_name") == "Research"
	proof["type_name_all_occurrences"] = state.source_map_objectives_objective_marker_type_name_state("MarkerMarker", null).get("type_name") == ""
	proof["type_name_empty_localized"] = state.source_map_objectives_objective_marker_type_name_state("ResearchMarker", "").get("type_name") == ""
	proof["type_name_case_preserved"] = state.source_map_objectives_objective_marker_type_name_state("RESEARCHMarker", null).get("type_name") == "RESEARCH"
	proof["type_name_returns_one_key_envelope"] = result.size() == 1 and result.has("type_name")
	var again: Dictionary = state.source_map_objectives_objective_marker_type_name_state("ResearchMarker", "Research name")
	proof["type_name_deterministic"] = again == result
	var third: Dictionary = state.source_map_objectives_objective_marker_type_name_state("ResearchMarker", "Research name")
	proof["type_name_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ObjectiveMarkerTypeNameProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
