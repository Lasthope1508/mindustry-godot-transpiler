extends Node

const net_state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- ArcNetProvider.ArcConnection.isConnected() (N2630):
# ArcNetProvider.ArcConnection.isConnected() (core/src/mindustry/net/ArcNetProvider.java):
#     public boolean isConnected(){
#         return connection.isConnected();
# An override of the NetConnection base method: the frame supplies the arc connection's already-read connected flag.

	var result: Dictionary = net_state.source_arc_connection_is_connected_state(true)
	proof["arc_connection_is_connected_true"] = result.get("is_connected") == true
	proof["arc_connection_is_connected_false"] = net_state.source_arc_connection_is_connected_state(false).get("is_connected") == false
	proof["arc_connection_is_connected_returns_bool"] = typeof(result.get("is_connected")) == TYPE_BOOL
	proof["arc_connection_is_connected_is_bool_not_int"] = typeof(result.get("is_connected")) != TYPE_INT
	proof["arc_connection_is_connected_result_has_key"] = result.has("is_connected")
	proof["arc_connection_is_connected_result_size_one"] = result.size() == 1
	var again: Dictionary = net_state.source_arc_connection_is_connected_state(true)
	proof["arc_connection_is_connected_deterministic"] = again == result
	proof["arc_connection_is_connected_not_null"] = result.get("is_connected") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ArcConnectionIsConnectedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
