extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.DestroyBlocksObjective.validate() (N2682):
	# core/src/mindustry/game/MapObjectives.java:658-660
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var result: Dictionary = state.source_map_objectives_destroy_blocks_objective_validate_state(null, "router")
	proof["destroy_blocks_objective_validate_null_block_defaults_to_router"] = result.get("block") == "router"
	proof["destroy_blocks_objective_validate_non_null_block_kept"] = state.source_map_objectives_destroy_blocks_objective_validate_state("conveyor", "router").get("block") == "conveyor"
	proof["destroy_blocks_objective_validate_empty_string_block_kept"] = state.source_map_objectives_destroy_blocks_objective_validate_state("", "router").get("block") == ""
	proof["destroy_blocks_objective_validate_zero_block_kept"] = state.source_map_objectives_destroy_blocks_objective_validate_state(0, "router").get("block") == 0
	proof["destroy_blocks_objective_validate_false_block_kept"] = state.source_map_objectives_destroy_blocks_objective_validate_state(false, "router").get("block") == false
	proof["destroy_blocks_objective_validate_router_value_from_frame"] = state.source_map_objectives_destroy_blocks_objective_validate_state(null, "frame_router").get("block") == "frame_router"
	proof["destroy_blocks_objective_validate_validate_idempotent"] = state.source_map_objectives_destroy_blocks_objective_validate_state(result.get("block"), "router").get("block") == "router"
	proof["destroy_blocks_objective_validate_single_key_envelope"] = result.size() == 1 and result.has("block")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DestroyBlocksObjectiveValidateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
