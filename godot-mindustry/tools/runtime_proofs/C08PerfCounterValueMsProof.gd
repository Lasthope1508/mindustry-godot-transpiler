extends Node

const state := preload("res://src/game/SourcePerfCounterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r1: Dictionary = state.source_perf_counter_value_ms_state(1000, 1101, 9.0, 2500000.0)
	var r2: Dictionary = state.source_perf_counter_value_ms_state(1000, 1100, 9.0, 2500000.0)
	var r3: Dictionary = state.source_perf_counter_value_ms_state(1000, 1050, 9.0, 2500000.0)
	proof["refresh_after_100"] = r1.get("refreshed") == true
	proof["no_refresh_at_100"] = r2.get("refreshed") == false
	proof["no_refresh_before"] = r3.get("refreshed") == false
	proof["refresh_value_updated"] = r1.get("refresh_value") == 2.5 and r1.get("value_ms") == 2.5
	proof["refresh_time_updated"] = r1.get("value_refresh_time") == 1101 and r2.get("value_refresh_time") == 1000
	proof["stale_value_kept"] = r2.get("value_ms") == 9.0 and r3.get("value_ms") == 9.0
	proof["raw_delegate_value"] = state.source_perf_counter_value_ms_state(0, 1000, 0.0, 1000000.0).get("value_ms") == 1.0
	proof["float32_refresh"] = state.source_perf_counter_value_ms_state(0, 1000, 0.0, 123456789.0).get("value_ms") == 123.456787109375

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PerfCounterValueMsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
