extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.BuildCountObjective.validate() (N2682):
	# core/src/mindustry/game/MapObjectives.java:447-449
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var result: Dictionary = state.source_map_objectives_build_count_objective_validate_state(null, "conveyor")
	proof["build_count_objective_validate_null_block_defaults_to_conveyor"] = result.get("block") == "conveyor"
	proof["build_count_objective_validate_non_null_block_kept"] = state.source_map_objectives_build_count_objective_validate_state("router", "conveyor").get("block") == "router"
	proof["build_count_objective_validate_empty_string_block_kept"] = state.source_map_objectives_build_count_objective_validate_state("", "conveyor").get("block") == ""
	proof["build_count_objective_validate_zero_block_kept"] = state.source_map_objectives_build_count_objective_validate_state(0, "conveyor").get("block") == 0
	proof["build_count_objective_validate_false_block_kept"] = state.source_map_objectives_build_count_objective_validate_state(false, "conveyor").get("block") == false
	proof["build_count_objective_validate_conveyor_value_from_frame"] = state.source_map_objectives_build_count_objective_validate_state(null, "frame_conveyor").get("block") == "frame_conveyor"
	proof["build_count_objective_validate_validate_idempotent"] = state.source_map_objectives_build_count_objective_validate_state(result.get("block"), "conveyor").get("block") == "conveyor"
	proof["build_count_objective_validate_single_key_envelope"] = result.size() == 1 and result.has("block")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BuildCountObjectiveValidateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
