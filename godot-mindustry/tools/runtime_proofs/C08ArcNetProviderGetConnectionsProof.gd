extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ArcNetProvider.getConnections() (N2694): core/src/mindustry/net/ArcNetProvider.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var inner: Dictionary = {"id": 1}
	var conns: Array = [inner, "c2", "c3"]
	var r: Dictionary = state.source_arc_net_provider_get_connections_state(conns)
	proof["anp_connections_identity"] = is_same(r.get("connections"), conns)
	proof["anp_connections_contents"] = r.get("connections")[1] == "c2" and r.get("connections")[2] == "c3"
	var empty: Array = []
	proof["anp_connections_empty_identity"] = is_same(state.source_arc_net_provider_get_connections_state(empty).get("connections"), empty)
	proof["anp_connections_one_key"] = r.size() == 1
	proof["anp_connections_nested_identity"] = is_same(r.get("connections")[0], inner)
	proof["anp_connections_size"] = r.get("connections").size() == 3
	proof["anp_connections_order"] = r.get("connections") == conns
	proof["anp_connections_input_unchanged"] = conns.size() == 3

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ArcNetProviderGetConnectionsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
