extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- NetConnection.kick(String) (N2694): core/src/mindustry/net/NetConnection.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var r: Dictionary = state.source_net_connection_kick_message_state("go away")
	proof["kick_msg_reason_passthrough"] = r.get("reason") == "go away"
	proof["kick_msg_duration_30000"] = r.get("duration") == 30000
	proof["kick_msg_type_null"] = r.get("kick_type") == null
	proof["kick_msg_empty_reason"] = state.source_net_connection_kick_message_state("").get("reason") == ""
	proof["kick_msg_newline_kept"] = state.source_net_connection_kick_message_state("a\nb").get("reason") == "a\nb"
	proof["kick_msg_three_keys"] = r.size() == 3
	proof["kick_msg_reason_is_string"] = typeof(r.get("reason")) == TYPE_STRING
	proof["kick_msg_duration_positive"] = r.get("duration") > 0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetConnectionKickMessageProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
