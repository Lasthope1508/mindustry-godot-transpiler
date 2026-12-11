extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.UnitCountObjective.validate() (N2682):
	# core/src/mindustry/game/MapObjectives.java:480-482
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var result: Dictionary = state.source_map_objectives_unit_count_objective_validate_state(null, "dagger")
	proof["unit_count_objective_validate_null_unit_defaults_to_dagger"] = result.get("unit") == "dagger"
	proof["unit_count_objective_validate_non_null_unit_kept"] = state.source_map_objectives_unit_count_objective_validate_state("flare", "dagger").get("unit") == "flare"
	proof["unit_count_objective_validate_empty_string_unit_kept"] = state.source_map_objectives_unit_count_objective_validate_state("", "dagger").get("unit") == ""
	proof["unit_count_objective_validate_zero_unit_kept"] = state.source_map_objectives_unit_count_objective_validate_state(0, "dagger").get("unit") == 0
	proof["unit_count_objective_validate_false_unit_kept"] = state.source_map_objectives_unit_count_objective_validate_state(false, "dagger").get("unit") == false
	proof["unit_count_objective_validate_dagger_value_from_frame"] = state.source_map_objectives_unit_count_objective_validate_state(null, "frame_dagger").get("unit") == "frame_dagger"
	proof["unit_count_objective_validate_validate_idempotent"] = state.source_map_objectives_unit_count_objective_validate_state(result.get("unit"), "dagger").get("unit") == "dagger"
	proof["unit_count_objective_validate_single_key_envelope"] = result.size() == 1 and result.has("unit")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnitCountObjectiveValidateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
