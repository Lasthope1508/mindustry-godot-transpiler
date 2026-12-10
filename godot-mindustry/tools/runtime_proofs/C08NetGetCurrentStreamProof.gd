extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Net.getCurrentStream() (N2684): core/src/mindustry/net/Net.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var result: Dictionary = state.source_net_get_current_stream_state("stream_a")
	proof["get_current_stream_returned"] = result.get("current_stream") == "stream_a"
	var null_result: Dictionary = state.source_net_get_current_stream_state(null)
	proof["get_current_stream_null"] = null_result.has("current_stream") and null_result.get("current_stream") == null
	var descriptor: Dictionary = {"id": "stream_dict"}
	proof["get_current_stream_dict_same"] = is_same(state.source_net_get_current_stream_state(descriptor).get("current_stream"), descriptor)
	proof["get_current_stream_string"] = state.source_net_get_current_stream_state("stream_b").get("current_stream") == "stream_b"
	proof["get_current_stream_false"] = state.source_net_get_current_stream_state(false).get("current_stream") == false
	proof["get_current_stream_zero"] = state.source_net_get_current_stream_state(0).get("current_stream") == 0
	proof["get_current_stream_empty_string"] = state.source_net_get_current_stream_state("").get("current_stream") == ""
	proof["get_current_stream_one_key_envelope"] = result.size() == 1 and result.has("current_stream")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetGetCurrentStreamProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
