extends Node

const state := preload("res://src/game/SourcePerfCounterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r0: Dictionary = state.source_perf_counter_end_state(false, 100, 500)
	var r1: Dictionary = state.source_perf_counter_end_state(true, 100, 500)
	proof["not_began_no_add"] = r0.get("mean_added") == false and r0.get("delta_nanos") == 0
	proof["not_began_ops_empty"] = r0.get("ops").is_empty() and r0.get("began") == false
	proof["delta_computed"] = r1.get("delta_nanos") == 400
	proof["mean_add_op"] = r1.get("ops").size() == 1 and r1.get("ops")[0][0] == "mean_add" and r1.get("ops")[0][1] == 400
	proof["began_cleared"] = r1.get("began") == false and r1.get("mean_added") == true
	proof["zero_delta"] = state.source_perf_counter_end_state(true, 500, 500).get("delta_nanos") == 0
	proof["negative_delta"] = state.source_perf_counter_end_state(true, 500, 100).get("delta_nanos") == -400
	proof["result_keys"] = r1.keys().size() == 4

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PerfCounterEndProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
