extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ArcNetProvider.setConnectFilter(ServerConnectFilter) (N2694): core/src/mindustry/net/ArcNetProvider.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var filter: Dictionary = {"id": 11}
	var r: Dictionary = state.source_arc_net_provider_set_connect_filter_state(filter)
	proof["anp_set_filter_identity"] = is_same(r.get("connect_filter"), filter)
	proof["anp_set_filter_null"] = state.source_arc_net_provider_set_connect_filter_state(null).get("connect_filter") == null
	proof["anp_set_filter_dispatch"] = r.get("dispatch") == "server_set_connect_filter"
	proof["anp_set_filter_two_keys"] = r.size() == 2
	proof["anp_set_filter_string_token"] = state.source_arc_net_provider_set_connect_filter_state("f").get("connect_filter") == "f"
	proof["anp_set_filter_unmutated"] = filter.size() == 1 and filter.get("id") == 11
	proof["anp_set_filter_bool_token"] = state.source_arc_net_provider_set_connect_filter_state(false).get("connect_filter") == false
	proof["anp_set_filter_int_token"] = state.source_arc_net_provider_set_connect_filter_state(42).get("connect_filter") == 42

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ArcNetProviderSetConnectFilterProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
