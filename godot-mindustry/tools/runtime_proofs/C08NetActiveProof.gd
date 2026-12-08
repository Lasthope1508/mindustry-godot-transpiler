extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Net.active() (N2614):
	# Net.java:390-391:
	# public boolean active(){
	# return active;
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.
	var result: Dictionary = state.source_net_active_state(true)
	proof["active_true_when_flag_set"] = result.get("active") == true
	var inactive: Dictionary = state.source_net_active_state(false)
	proof["active_false_when_flag_clear"] = inactive.get("active") == false
	proof["active_is_bool"] = typeof(result.get("active")) == TYPE_BOOL
	proof["active_returns_one_key_envelope"] = result.size() == 1 and result.has("active")
	proof["active_result_has_active_key"] = result.has("active")
	proof["active_true_result_is_exact_envelope"] = result == {"active": true}
	var again: Dictionary = state.source_net_active_state(true)
	proof["active_deterministic"] = again == result
	var third: Dictionary = state.source_net_active_state(true)
	proof["active_stateless_across_calls"] = third == result
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetActiveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
