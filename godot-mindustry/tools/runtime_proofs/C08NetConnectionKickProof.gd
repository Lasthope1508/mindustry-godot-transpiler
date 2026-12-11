extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- NetConnection.kick() (N2694): core/src/mindustry/net/NetConnection.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var r: Dictionary = state.source_net_connection_kick_state()
	proof["kick_reason_null"] = r.get("reason") == null
	proof["kick_type_kick"] = r.get("kick_type") == "kick"
	proof["kick_duration_30000"] = r.get("duration") == 30000
	proof["kick_three_keys"] = r.size() == 3
	var via: Dictionary = state.source_net_connection_kick_reason_state("kick")
	proof["kick_matches_reason_overload"] = via.get("reason") == r.get("reason") and via.get("kick_type") == r.get("kick_type") and via.get("duration") == r.get("duration")
	proof["kick_duration_positive"] = r.get("duration") > 0
	proof["kick_reason_is_nil"] = typeof(r.get("reason")) == TYPE_NIL
	proof["kick_type_is_string"] = typeof(r.get("kick_type")) == TYPE_STRING

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetConnectionKickProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
