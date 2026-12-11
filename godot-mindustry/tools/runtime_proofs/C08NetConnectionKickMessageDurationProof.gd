extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- NetConnection.kick(String, long) (N2694): core/src/mindustry/net/NetConnection.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var r: Dictionary = state.source_net_connection_kick_message_duration_state("bye", 777)
	proof["kick_md_reason_passthrough"] = r.get("reason") == "bye"
	proof["kick_md_duration_passthrough"] = r.get("duration") == 777
	proof["kick_md_negative_duration"] = state.source_net_connection_kick_message_duration_state("bye", -1).get("duration") == -1
	proof["kick_md_zero_duration"] = state.source_net_connection_kick_message_duration_state("bye", 0).get("duration") == 0
	proof["kick_md_huge_duration"] = state.source_net_connection_kick_message_duration_state("bye", 9223372036854775807).get("duration") == 9223372036854775807
	proof["kick_md_type_null"] = r.get("kick_type") == null
	proof["kick_md_null_reason"] = state.source_net_connection_kick_message_duration_state(null, 5).get("reason") == null
	proof["kick_md_three_keys"] = r.size() == 3

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetConnectionKickMessageDurationProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
