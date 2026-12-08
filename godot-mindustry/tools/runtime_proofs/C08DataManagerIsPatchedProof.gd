extends Node

const state := preload("res://src/game/SourceDataManagerState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- DataManager.isPatched(Object) (N2619):
	# DataManager.java:273-275:
	# public boolean isPatched(Object content){
	# return patcher.isPatched(content);
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.
	var result: Dictionary = state.source_data_manager_is_patched_state(true)
	proof["is_patched_true_for_patched"] = result.get("is_patched") == true
	var unpatched: Dictionary = state.source_data_manager_is_patched_state(false)
	proof["is_patched_false_for_unpatched"] = unpatched.get("is_patched") == false
	proof["is_patched_is_bool"] = typeof(result.get("is_patched")) == TYPE_BOOL
	proof["is_patched_returns_one_key_envelope"] = result.size() == 1 and result.has("is_patched")
	proof["is_patched_result_has_is_patched_key"] = result.has("is_patched")
	var again: Dictionary = state.source_data_manager_is_patched_state(true)
	proof["is_patched_deterministic"] = again == result
	var third: Dictionary = state.source_data_manager_is_patched_state(true)
	proof["is_patched_stateless_across_calls"] = third == result
	proof["is_patched_distinguishes_values"] = result.get("is_patched") != unpatched.get("is_patched")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataManagerIsPatchedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
