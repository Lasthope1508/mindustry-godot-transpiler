extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- NetClient.isConnecting() (N2612):
	# NetClient.java:675-676:
	# public boolean isConnecting(){
	# return connecting;
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.

	var result: Dictionary = state.source_net_client_is_connecting_state(true)
	proof["is_connecting_true"] = result.get("is_connecting") == true
	var off: Dictionary = state.source_net_client_is_connecting_state(false)
	proof["is_connecting_false"] = off.get("is_connecting") == false
	proof["is_connecting_is_bool"] = typeof(result.get("is_connecting")) == TYPE_BOOL
	proof["is_connecting_not_null"] = result.get("is_connecting") != null
	proof["is_connecting_returns_one_key_envelope"] = result.size() == 1 and result.has("is_connecting")
	proof["is_connecting_result_has_is_connecting_key"] = result.has("is_connecting")
	var again: Dictionary = state.source_net_client_is_connecting_state(true)
	proof["is_connecting_deterministic"] = again == result
	var third: Dictionary = state.source_net_client_is_connecting_state(true)
	proof["is_connecting_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientIsConnectingProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
