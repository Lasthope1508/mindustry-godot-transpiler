extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Net.getConnectFilter() (N2671):
	# core/src/mindustry/net/Net.java
	# Frame inputs are precomputed (see the register script).

	var result: Dictionary = state.source_net_get_connect_filter_state("allow-all")
	var again: Dictionary = state.source_net_get_connect_filter_state("allow-all")
	var _interleaved: Dictionary = state.source_net_get_connections_state([1])
	var third: Dictionary = state.source_net_get_connect_filter_state("allow-all")
	var null_result: Dictionary = state.source_net_get_connect_filter_state(null)
	proof["filter_returned"] = result.get("connect_filter") == "allow-all"
	proof["null_filter_returned"] = null_result.has("connect_filter") and null_result.get("connect_filter") == null
	proof["connect_filter_one_key_envelope"] = result.size() == 1 and result.has("connect_filter")
	proof["connect_filter_deterministic"] = again == result
	proof["connect_filter_stateless_across_calls"] = third == result
	proof["result_has_connect_filter_key"] = result.has("connect_filter")
	proof["filter_value_preserved"] = typeof(result.get("connect_filter")) == TYPE_STRING
	proof["null_envelope_still_one_key"] = null_result.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetGetConnectFilterProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
