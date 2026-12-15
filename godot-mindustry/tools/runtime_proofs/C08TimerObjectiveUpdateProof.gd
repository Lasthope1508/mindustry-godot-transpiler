extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_timer_objective_update_state(10.0, 5.0, 60.0, 1.0)
	proof["accumulates_delta"] = r.get("countup") == 15.0
	proof["threshold_product"] = r.get("threshold") == 60.0
	proof["inclusive_boundary_done"] = state.source_timer_objective_update_state(55.0, 5.0, 60.0, 1.0).get("done") == true
	proof["below_threshold_not_done"] = r.get("done") == false
	var scaled: Dictionary = state.source_timer_objective_update_state(0.0, 30.0, 60.0, 0.5)
	proof["multiplier_scales_threshold"] = scaled.get("threshold") == 30.0 and scaled.get("done") == true
	proof["zero_delta_unchanged"] = state.source_timer_objective_update_state(7.5, 0.0, 60.0, 1.0).get("countup") == 7.5
	var big: Dictionary = state.source_timer_objective_update_state(16777216.0, 1.0, 60.0, 1.0)
	proof["float32_countup"] = big.get("countup") == 16777216.0
	proof["done_bool_type"] = typeof(r.get("done")) == TYPE_BOOL

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TimerObjectiveUpdateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
