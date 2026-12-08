extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- NetClient.getPing() (N2612):
	# NetClient.java:679-680:
	# public int getPing(){
	# return (int)ping;
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.

	var result: Dictionary = state.source_net_client_get_ping_state(123.9)
	proof["ping_truncates_fraction"] = result.get("ping") == 123
	proof["ping_is_int"] = typeof(result.get("ping")) == TYPE_INT
	var zero: Dictionary = state.source_net_client_get_ping_state(0.4)
	proof["ping_zero_from_fraction"] = zero.get("ping") == 0
	var negative: Dictionary = state.source_net_client_get_ping_state(-45.9)
	proof["ping_negative_truncates_toward_zero"] = negative.get("ping") == -45
	proof["ping_returns_one_key_envelope"] = result.size() == 1 and result.has("ping")
	proof["ping_result_has_ping_key"] = result.has("ping")
	var again: Dictionary = state.source_net_client_get_ping_state(123.9)
	proof["ping_deterministic"] = again == result
	var third: Dictionary = state.source_net_client_get_ping_state(123.9)
	proof["ping_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientGetPingProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
