extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Net.setClientConnected() (N2684): core/src/mindustry/net/Net.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var result: Dictionary = state.source_net_set_client_connected_state()
	proof["set_client_connected_active"] = result.get("active") == true
	proof["set_client_connected_server"] = result.get("server") == false
	proof["set_client_connected_two_keys"] = result.size() == 2 and result.has("active") and result.has("server")
	var again: Dictionary = state.source_net_set_client_connected_state()
	proof["set_client_connected_idempotent"] = again.get("active") == true and again.get("server") == false
	proof["set_client_connected_active_is_bool"] = typeof(result.get("active")) == TYPE_BOOL
	proof["set_client_connected_server_is_bool"] = typeof(result.get("server")) == TYPE_BOOL
	proof["set_client_connected_no_extra_keys"] = not result.has("connected")
	proof["set_client_connected_repeat_same_result"] = again.size() == result.size()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetSetClientConnectedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
