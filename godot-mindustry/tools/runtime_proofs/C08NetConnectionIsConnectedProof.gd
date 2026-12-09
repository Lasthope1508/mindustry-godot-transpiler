extends Node

const net_state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- NetConnection.isConnected() (N2630):
# NetConnection.isConnected() (core/src/mindustry/net/NetConnection.java):
#     public boolean isConnected(){
#         return true;
# A trivial default of the abstract base class: a base connection is always connected.

	var result: Dictionary = net_state.source_net_connection_is_connected_state()
	proof["net_connection_is_connected_returns_true"] = result.get("is_connected") == true
	proof["net_connection_is_connected_result_is_bool"] = typeof(result.get("is_connected")) == TYPE_BOOL
	proof["net_connection_is_connected_is_bool_not_int"] = typeof(result.get("is_connected")) != TYPE_INT
	proof["net_connection_is_connected_returns_one_key_envelope"] = result.size() == 1 and result.has("is_connected")
	proof["net_connection_is_connected_result_has_key"] = result.has("is_connected")
	var again: Dictionary = net_state.source_net_connection_is_connected_state()
	proof["net_connection_is_connected_deterministic"] = again == result
	var third: Dictionary = net_state.source_net_connection_is_connected_state()
	proof["net_connection_is_connected_stateless_across_calls"] = third == result
	proof["net_connection_is_connected_not_null"] = result.get("is_connected") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetConnectionIsConnectedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
