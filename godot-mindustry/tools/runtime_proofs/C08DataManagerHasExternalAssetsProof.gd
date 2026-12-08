extends Node

const state := preload("res://src/game/SourceDataManagerState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- DataManager.hasExternalAssets() (N2619):
	# DataManager.java:264-266:
	# public boolean hasExternalAssets(){
	# return orderedExternalAssets.size > 0;
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.
	var result: Dictionary = state.source_data_manager_has_external_assets_state(3)
	proof["has_external_assets_true_for_positive_size"] = result.get("has_external_assets") == true
	var zero: Dictionary = state.source_data_manager_has_external_assets_state(0)
	proof["has_external_assets_false_for_zero_size"] = zero.get("has_external_assets") == false
	var one: Dictionary = state.source_data_manager_has_external_assets_state(1)
	proof["has_external_assets_true_for_size_one"] = one.get("has_external_assets") == true
	proof["has_external_assets_is_bool"] = typeof(result.get("has_external_assets")) == TYPE_BOOL
	proof["has_external_assets_returns_one_key_envelope"] = result.size() == 1 and result.has("has_external_assets")
	proof["has_external_assets_result_has_has_external_assets_key"] = result.has("has_external_assets")
	var again: Dictionary = state.source_data_manager_has_external_assets_state(3)
	proof["has_external_assets_deterministic"] = again == result
	var third: Dictionary = state.source_data_manager_has_external_assets_state(3)
	proof["has_external_assets_stateless_across_calls"] = third == result
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataManagerHasExternalAssetsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
