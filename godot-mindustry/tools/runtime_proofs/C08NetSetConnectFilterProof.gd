extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Net.setConnectFilter(ServerConnectFilter) (N2684): core/src/mindustry/net/Net.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var result: Dictionary = state.source_net_set_connect_filter_state("filter_a")
	proof["set_connect_filter_returned"] = result.get("connect_filter") == "filter_a"
	var null_result: Dictionary = state.source_net_set_connect_filter_state(null)
	proof["set_connect_filter_null"] = null_result.has("connect_filter") and null_result.get("connect_filter") == null
	var descriptor: Dictionary = {"id": "filter_dict"}
	proof["set_connect_filter_dict_same"] = is_same(state.source_net_set_connect_filter_state(descriptor).get("connect_filter"), descriptor)
	proof["set_connect_filter_string"] = state.source_net_set_connect_filter_state("filter_b").get("connect_filter") == "filter_b"
	proof["set_connect_filter_false"] = state.source_net_set_connect_filter_state(false).get("connect_filter") == false
	proof["set_connect_filter_zero"] = state.source_net_set_connect_filter_state(0).get("connect_filter") == 0
	proof["set_connect_filter_empty_string"] = state.source_net_set_connect_filter_state("").get("connect_filter") == ""
	proof["set_connect_filter_one_key_envelope"] = result.size() == 1 and result.has("connect_filter")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetSetConnectFilterProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
