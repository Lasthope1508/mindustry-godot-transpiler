extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- NetClient.resetTimeout() (N2700): core/src/mindustry/core/NetClient.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var st: Dictionary = {"timeout_time": 12.5, "connecting": true}
	var r: Dictionary = state.source_net_client_reset_timeout_state(st)
	proof["timeout_zeroed"] = r.get("timeout_time") == 0.0 and st.get("timeout_time") == 0.0
	proof["state_identity"] = is_same(r.get("state"), st)
	proof["other_field_kept"] = st.get("connecting") == true
	proof["already_zero_kept"] = state.source_net_client_reset_timeout_state(st).get("timeout_time") == 0.0
	st["timeout_time"] = -3.25
	proof["negative_zeroed"] = state.source_net_client_reset_timeout_state(st).get("timeout_time") == 0.0
	proof["two_keys"] = r.size() == 2
	proof["timeout_is_float"] = typeof(r.get("timeout_time")) == TYPE_FLOAT
	proof["state_size_kept"] = st.size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientResetTimeoutProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
