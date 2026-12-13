extends Node

const state := preload("res://src/game/SourcePerfCounterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r1: Dictionary = state.source_perf_counter_begin_state(123456789)
	proof["began_true"] = r1.get("began") == true
	proof["begin_time_passthrough"] = r1.get("begin_time") == 123456789
	proof["zero_time"] = state.source_perf_counter_begin_state(0).get("begin_time") == 0
	proof["negative_time"] = state.source_perf_counter_begin_state(-5).get("begin_time") == -5
	proof["large_time"] = state.source_perf_counter_begin_state(9007199254740991).get("begin_time") == 9007199254740991
	proof["result_keys"] = r1.keys().size() == 2 and r1.has("began") and r1.has("begin_time")
	proof["distinct_results"] = state.source_perf_counter_begin_state(1).get("begin_time") != state.source_perf_counter_begin_state(2).get("begin_time")
	proof["dictionary_result"] = typeof(r1) == TYPE_DICTIONARY

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PerfCounterBeginProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
