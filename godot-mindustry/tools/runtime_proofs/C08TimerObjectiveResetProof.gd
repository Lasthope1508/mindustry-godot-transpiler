extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.TimerObjective.reset() (N2682):
	# core/src/mindustry/game/MapObjectives.java:536-538
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var result: Dictionary = state.source_map_objectives_timer_objective_reset_state(12.5)
	proof["timer_objective_reset_positive_countup_zeroed"] = result.get("countup") == 0.0
	proof["timer_objective_reset_negative_countup_zeroed"] = state.source_map_objectives_timer_objective_reset_state(-3.25).get("countup") == 0.0
	proof["timer_objective_reset_zero_countup_stays_zero"] = state.source_map_objectives_timer_objective_reset_state(0.5 - 0.5).get("countup") == 0.0
	proof["timer_objective_reset_large_countup_zeroed"] = state.source_map_objectives_timer_objective_reset_state(1800.0).get("countup") == 0.0
	proof["timer_objective_reset_result_is_positive_zero"] = 1.0 / result.get("countup") > 0.0
	var negative_zero: float = -(0.5 - 0.5)
	proof["timer_objective_reset_negative_zero_input_positive_zero"] = 1.0 / state.source_map_objectives_timer_objective_reset_state(negative_zero).get("countup") > 0.0
	proof["timer_objective_reset_idempotent"] = state.source_map_objectives_timer_objective_reset_state(result.get("countup")).get("countup") == 0.0
	proof["timer_objective_reset_single_key_envelope"] = result.size() == 1 and result.has("countup")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TimerObjectiveResetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
