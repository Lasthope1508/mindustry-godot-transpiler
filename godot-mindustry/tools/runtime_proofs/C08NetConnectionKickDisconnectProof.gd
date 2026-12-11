extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- NetConnection.kickDisconnect() (N2698): core/src/mindustry/net/NetConnection.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var r: Dictionary = state.source_net_connection_kick_disconnect_state()
	proof["close_true"] = r.get("close") == true
	proof["single_key"] = r.size() == 1
	proof["close_is_bool"] = typeof(r.get("close")) == TYPE_BOOL
	proof["second_call_close"] = state.source_net_connection_kick_disconnect_state().get("close") == true
	proof["key_present"] = r.has("close")
	proof["not_false"] = r.get("close") != false
	var again: Dictionary = state.source_net_connection_kick_disconnect_state()
	proof["deterministic"] = again.get("close") == r.get("close") and again.size() == r.size()
	proof["matches_descriptor"] = r.get("close") == true and r.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetConnectionKickDisconnectProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
