extends Node

const state := preload("res://src/game/SourceUniverseState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	proof["positive_value"] = state.source_universe_update_net_seconds_state(3600).get("net_seconds") == 3600
	proof["zero_value"] = state.source_universe_update_net_seconds_state(0).get("net_seconds") == 0
	proof["negative_value"] = state.source_universe_update_net_seconds_state(-5).get("net_seconds") == -5
	proof["one_value"] = state.source_universe_update_net_seconds_state(1).get("net_seconds") == 1
	proof["large_value"] = state.source_universe_update_net_seconds_state(2147483647).get("net_seconds") == 2147483647
	proof["min_int_value"] = state.source_universe_update_net_seconds_state(-2147483648).get("net_seconds") == -2147483648
	proof["overwrite_semantics"] = state.source_universe_update_net_seconds_state(10).get("net_seconds") == 10 and state.source_universe_update_net_seconds_state(20).get("net_seconds") == 20
	proof["exact_int_return"] = typeof(state.source_universe_update_net_seconds_state(7).get("net_seconds")) == TYPE_INT
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UniverseUpdateNetSecondsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
