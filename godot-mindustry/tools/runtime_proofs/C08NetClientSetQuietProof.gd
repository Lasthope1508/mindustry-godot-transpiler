extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- NetClient.setQuiet() (N2700): core/src/mindustry/core/NetClient.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var st: Dictionary = {"quiet": false, "connecting": true, "quiet_reset": false}
	var r: Dictionary = state.source_net_client_set_quiet_state(st)
	proof["quiet_set"] = r.get("quiet") == true and st.get("quiet") == true
	proof["state_identity"] = is_same(r.get("state"), st)
	proof["connecting_kept"] = st.get("connecting") == true
	proof["idempotent"] = state.source_net_client_set_quiet_state(st).get("quiet") == true
	proof["quiet_reset_untouched"] = st.get("quiet_reset") == false
	proof["two_keys"] = r.size() == 2
	proof["quiet_is_bool"] = typeof(r.get("quiet")) == TYPE_BOOL
	proof["state_size_kept"] = st.size() == 3

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientSetQuietProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
