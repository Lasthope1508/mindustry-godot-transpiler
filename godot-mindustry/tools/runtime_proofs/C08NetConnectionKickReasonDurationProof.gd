extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- NetConnection.kick(KickReason, long) (N2694): core/src/mindustry/net/NetConnection.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var r: Dictionary = state.source_net_connection_kick_reason_duration_state("whitelist", 12345)
	proof["kick_rd_type_passthrough"] = r.get("kick_type") == "whitelist"
	proof["kick_rd_duration_passthrough"] = r.get("duration") == 12345
	proof["kick_rd_negative_duration"] = state.source_net_connection_kick_reason_duration_state("kick", -5).get("duration") == -5
	proof["kick_rd_zero_duration"] = state.source_net_connection_kick_reason_duration_state("kick", 0).get("duration") == 0
	proof["kick_rd_huge_duration"] = state.source_net_connection_kick_reason_duration_state("kick", 9223372036854775807).get("duration") == 9223372036854775807
	proof["kick_rd_reason_null"] = r.get("reason") == null
	proof["kick_rd_three_keys"] = r.size() == 3
	proof["kick_rd_duration_is_int"] = typeof(r.get("duration")) == TYPE_INT

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetConnectionKickReasonDurationProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
