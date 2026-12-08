extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Net.server() (N2614):
	# Net.java:397-398:
	# public boolean server(){
	# return server && active;
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.
	var result: Dictionary = state.source_net_server_state(true, true)
	proof["server_true_when_server_and_active"] = result.get("server") == true
	var idle: Dictionary = state.source_net_server_state(true, false)
	proof["server_false_when_not_active"] = idle.get("server") == false
	var client: Dictionary = state.source_net_server_state(false, true)
	proof["server_false_when_not_server"] = client.get("server") == false
	proof["server_is_bool"] = typeof(result.get("server")) == TYPE_BOOL
	proof["server_returns_one_key_envelope"] = result.size() == 1 and result.has("server")
	proof["server_result_has_server_key"] = result.has("server")
	var again: Dictionary = state.source_net_server_state(true, true)
	proof["server_deterministic"] = again == result
	var third: Dictionary = state.source_net_server_state(true, true)
	proof["server_stateless_across_calls"] = third == result
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetIsServerProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
