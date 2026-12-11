extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.MapObjective.details(String) (N2680):
	# core/src/mindustry/game/MapObjectives.java:251-254
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var result: Dictionary = state.source_map_objectives_map_objective_details_builder_state("click for details", "self_objective")
	proof["details_builder_assigns_details"] = result.get("details") == "click for details"
	proof["details_builder_returns_self_descriptor"] = result.get("objective") == "self_objective"
	var null_result: Dictionary = state.source_map_objectives_map_objective_details_builder_state(null, "self_objective")
	proof["details_builder_null_details_assignable"] = null_result.get("details") == null
	var first: Dictionary = state.source_map_objectives_map_objective_details_builder_state("first", "self_objective")
	var second: Dictionary = state.source_map_objectives_map_objective_details_builder_state("second", first.get("objective"))
	proof["details_builder_overwrites_previous"] = second.get("details") == "second" and second.get("objective") == "self_objective"
	proof["details_builder_empty_string_details"] = state.source_map_objectives_map_objective_details_builder_state("", "self_objective").get("details") == ""
	proof["details_builder_multiline_details"] = state.source_map_objectives_map_objective_details_builder_state("line one\nline two", "self_objective").get("details") == "line one\nline two"
	proof["details_builder_details_key_present_when_null"] = null_result.has("details") and null_result.has("objective")
	proof["details_builder_two_key_envelope"] = result.size() == 2 and result.has("details") and result.has("objective")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectiveDetailsBuilderProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
