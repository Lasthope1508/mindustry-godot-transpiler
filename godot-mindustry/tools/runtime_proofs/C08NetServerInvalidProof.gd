extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- NetServer.invalid(float) (N2612):
	# NetServer.java:667-668:
	# private static boolean invalid(float f){
	# return Float.isInfinite(f) || Float.isNaN(f);
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.

	var result: Dictionary = state.source_net_server_invalid_state(INF)
	proof["invalid_true_when_positive_infinite"] = result.get("invalid") == true
	var nan_result: Dictionary = state.source_net_server_invalid_state(NAN)
	proof["invalid_true_when_nan"] = nan_result.get("invalid") == true
	var finite: Dictionary = state.source_net_server_invalid_state(1.5)
	proof["invalid_false_when_finite"] = finite.get("invalid") == false
	var zero: Dictionary = state.source_net_server_invalid_state(0.0)
	proof["invalid_false_when_zero"] = zero.get("invalid") == false
	proof["invalid_is_bool"] = typeof(result.get("invalid")) == TYPE_BOOL
	proof["invalid_returns_one_key_envelope"] = result.size() == 1 and result.has("invalid")
	proof["invalid_result_has_invalid_key"] = result.has("invalid")
	var again: Dictionary = state.source_net_server_invalid_state(1.5)
	proof["invalid_deterministic"] = again == finite

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerInvalidProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
