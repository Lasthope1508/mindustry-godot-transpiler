extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Net.getConnections() (N2671):
	# core/src/mindustry/net/Net.java
	# Frame inputs are precomputed (see the register script).

	var result: Dictionary = state.source_net_get_connections_state([3, 1, 7])
	var again: Dictionary = state.source_net_get_connections_state([3, 1, 7])
	var _interleaved: Dictionary = state.source_net_active_state(true)
	var third: Dictionary = state.source_net_get_connections_state([3, 1, 7])
	var empty: Dictionary = state.source_net_get_connections_state([])
	var got: Array = result.get("connections", [])
	proof["connections_returns_all"] = got.size() == 3
	proof["connections_preserves_order"] = got[0] == 3 and got[1] == 1 and got[2] == 7
	proof["connections_empty_stays_empty"] = empty.get("connections", [1]).is_empty()
	proof["connections_returns_array"] = typeof(result.get("connections")) == TYPE_ARRAY
	proof["connections_one_key_envelope"] = result.size() == 1 and result.has("connections")
	proof["connections_deterministic"] = again == result
	proof["connections_stateless_across_calls"] = third == result
	proof["result_has_connections_key"] = result.has("connections")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetGetConnectionsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
