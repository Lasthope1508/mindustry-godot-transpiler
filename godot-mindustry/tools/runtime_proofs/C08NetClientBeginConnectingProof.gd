extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- NetClient.beginConnecting() (N2700): core/src/mindustry/core/NetClient.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var st: Dictionary = {"connecting": false, "quiet": true, "timeout_time": 4.0}
	var r: Dictionary = state.source_net_client_begin_connecting_state(st)
	proof["connecting_set"] = r.get("connecting") == true and st.get("connecting") == true
	proof["state_identity"] = is_same(r.get("state"), st)
	proof["other_field_kept"] = st.get("timeout_time") == 4.0
	proof["idempotent"] = state.source_net_client_begin_connecting_state(st).get("connecting") == true
	proof["quiet_untouched"] = st.get("quiet") == true
	proof["two_keys"] = r.size() == 2
	proof["connecting_is_bool"] = typeof(r.get("connecting")) == TYPE_BOOL
	proof["state_size_kept"] = st.size() == 3

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientBeginConnectingProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
