extends Node

const state := preload("res://src/game/SourceUniverseState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	proof["client_uses_net_seconds"] = state.source_universe_seconds_state(true, 111, 222).get("seconds") == 111
	proof["host_uses_seconds"] = state.source_universe_seconds_state(false, 111, 222).get("seconds") == 222
	proof["client_zero_net"] = state.source_universe_seconds_state(true, 0, 222).get("seconds") == 0
	proof["host_zero_seconds"] = state.source_universe_seconds_state(false, 111, 0).get("seconds") == 0
	proof["equal_values"] = state.source_universe_seconds_state(true, 50, 50).get("seconds") == 50 and state.source_universe_seconds_state(false, 50, 50).get("seconds") == 50
	proof["negative_net_seconds"] = state.source_universe_seconds_state(true, -3, 222).get("seconds") == -3
	proof["negative_seconds"] = state.source_universe_seconds_state(false, 111, -9).get("seconds") == -9
	proof["large_values"] = state.source_universe_seconds_state(true, 2147483647, 1).get("seconds") == 2147483647 and state.source_universe_seconds_state(false, 1, 2147483647).get("seconds") == 2147483647
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UniverseSecondsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
