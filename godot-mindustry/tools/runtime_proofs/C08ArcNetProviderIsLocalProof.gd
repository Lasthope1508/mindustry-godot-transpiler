extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ArcNetProvider.isLocal(InetAddress) (N2698): core/src/mindustry/net/ArcNetProvider.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	proof["any_local_true"] = state.source_arc_net_provider_is_local_state(true, false, false, false).get("is_local") == true
	proof["loopback_true"] = state.source_arc_net_provider_is_local_state(false, true, false, false).get("is_local") == true
	proof["interface_true"] = state.source_arc_net_provider_is_local_state(false, false, true, false).get("is_local") == true
	proof["no_interface_false"] = state.source_arc_net_provider_is_local_state(false, false, false, false).get("is_local") == false
	proof["exception_false"] = state.source_arc_net_provider_is_local_state(false, false, true, true).get("is_local") == false
	proof["any_local_beats_exception"] = state.source_arc_net_provider_is_local_state(true, false, false, true).get("is_local") == true
	proof["loopback_beats_exception"] = state.source_arc_net_provider_is_local_state(false, true, false, true).get("is_local") == true
	proof["result_is_bool"] = typeof(state.source_arc_net_provider_is_local_state(false, false, false, false).get("is_local")) == TYPE_BOOL

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ArcNetProviderIsLocalProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
