extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- NetConnection.kick(KickReason) (N2694): core/src/mindustry/net/NetConnection.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	proof["kick_reason_duration_kick"] = state.source_net_connection_kick_reason_state("kick").get("duration") == 30000
	proof["kick_reason_duration_banned"] = state.source_net_connection_kick_reason_state("banned").get("duration") == 30000
	proof["kick_reason_duration_vote"] = state.source_net_connection_kick_reason_state("vote").get("duration") == 30000
	proof["kick_reason_duration_gameover_zero"] = state.source_net_connection_kick_reason_state("gameover").get("duration") == 0
	proof["kick_reason_duration_recent_kick_zero"] = state.source_net_connection_kick_reason_state("recentKick").get("duration") == 0
	var r: Dictionary = state.source_net_connection_kick_reason_state("banned")
	proof["kick_reason_reason_null"] = r.get("reason") == null
	proof["kick_reason_type_passthrough"] = r.get("kick_type") == "banned"
	proof["kick_reason_three_keys"] = r.size() == 3

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetConnectionKickReasonProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
