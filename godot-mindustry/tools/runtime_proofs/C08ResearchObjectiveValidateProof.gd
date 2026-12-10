extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.ResearchObjective.validate() (N2681):
	# core/src/mindustry/game/MapObjectives.java:317-319
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var result: Dictionary = state.source_map_objectives_research_objective_validate_state(null, "copper")
	proof["research_objective_validate_null_content_defaults_to_copper"] = result.get("content") == "copper"
	proof["research_objective_validate_non_null_content_kept"] = state.source_map_objectives_research_objective_validate_state("lead", "copper").get("content") == "lead"
	proof["research_objective_validate_empty_string_content_kept"] = state.source_map_objectives_research_objective_validate_state("", "copper").get("content") == ""
	proof["research_objective_validate_zero_content_kept"] = state.source_map_objectives_research_objective_validate_state(0, "copper").get("content") == 0
	proof["research_objective_validate_false_content_kept"] = state.source_map_objectives_research_objective_validate_state(false, "copper").get("content") == false
	proof["research_objective_validate_copper_value_from_frame"] = state.source_map_objectives_research_objective_validate_state(null, "frame_copper").get("content") == "frame_copper"
	proof["research_objective_validate_validate_idempotent"] = state.source_map_objectives_research_objective_validate_state(result.get("content"), "copper").get("content") == "copper"
	proof["research_objective_validate_single_key_envelope"] = result.size() == 1 and result.has("content")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ResearchObjectiveValidateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
