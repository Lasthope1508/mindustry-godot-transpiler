extends Node

const state := preload("res://src/game/SourceDataManagerState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- DataManager.hasAssetName(DataAssetType, String) (N2614):
	# DataManager.java:255-256:
	# public boolean hasAssetName(DataAssetType type, String name){
	# return getAssets(type).contains(a -> a.name.equals(name));
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.
	var names: Array = ["first", "second"]
	var result: Dictionary = state.source_data_manager_has_asset_name_state(names, "second")
	proof["has_asset_name_true_for_present_name"] = result.get("has") == true
	var missing: Dictionary = state.source_data_manager_has_asset_name_state(names, "third")
	proof["has_asset_name_false_for_missing_name"] = missing.get("has") == false
	var empty: Dictionary = state.source_data_manager_has_asset_name_state([], "first")
	proof["has_asset_name_false_for_empty_assets"] = empty.get("has") == false
	proof["has_asset_name_is_bool"] = typeof(result.get("has")) == TYPE_BOOL
	proof["has_asset_name_returns_one_key_envelope"] = result.size() == 1 and result.has("has")
	proof["has_asset_name_result_has_has_key"] = result.has("has")
	var again: Dictionary = state.source_data_manager_has_asset_name_state(names, "second")
	proof["has_asset_name_deterministic"] = again == result
	var third: Dictionary = state.source_data_manager_has_asset_name_state(names, "second")
	proof["has_asset_name_stateless_across_calls"] = third == result
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataManagerHasAssetNameProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
