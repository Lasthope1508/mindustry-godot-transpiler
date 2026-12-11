extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Net.handleServer(Class, Cons2) (N2694): core/src/mindustry/net/Net.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var reg: Dictionary = {"alpha": "l1"}
	var listener: Dictionary = {"id": 5}
	var added: Dictionary = state.source_net_handle_server_state(reg, "beta", listener).get("server_listeners")
	proof["handle_server_new_type"] = is_same(added.get("beta"), listener) and added.get("alpha") == "l1"
	var over: Dictionary = state.source_net_handle_server_state(reg, "alpha", "l2").get("server_listeners")
	proof["handle_server_overwrite"] = over.get("alpha") == "l2" and over.size() == 1
	proof["handle_server_input_unmutated"] = reg.size() == 1 and reg.get("alpha") == "l1"
	proof["handle_server_keeps_others"] = added.size() == 2
	proof["handle_server_null_listener"] = state.source_net_handle_server_state(reg, "gamma", null).get("server_listeners").get("gamma") == null
	proof["handle_server_result_is_new"] = not is_same(added, reg)
	proof["handle_server_one_key"] = state.source_net_handle_server_state(reg, "beta", "l2").size() == 1
	proof["handle_server_listener_identity"] = is_same(added.get("beta"), listener)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetHandleServerProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
