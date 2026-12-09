extends Node

const state := preload("res://src/game/SourceDataManagerState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- DataManager.hasAssetPath(DataAssetType, String) (N2614):
	# DataManager.java:251-252:
	# public boolean hasAssetPath(DataAssetType type, String path){
	# return getAssets(type).contains(a -> a.path.equals(path));
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.
	var paths: Array = ["a/b.png", "c/d.png"]
	var result: Dictionary = state.source_data_manager_has_asset_path_state(paths, "c/d.png")
	proof["has_asset_path_true_for_present_path"] = result.get("has") == true
	var missing: Dictionary = state.source_data_manager_has_asset_path_state(paths, "x/y.png")
	proof["has_asset_path_false_for_missing_path"] = missing.get("has") == false
	var empty: Dictionary = state.source_data_manager_has_asset_path_state([], "a/b.png")
	proof["has_asset_path_false_for_empty_assets"] = empty.get("has") == false
	proof["has_asset_path_is_bool"] = typeof(result.get("has")) == TYPE_BOOL
	proof["has_asset_path_returns_one_key_envelope"] = result.size() == 1 and result.has("has")
	proof["has_asset_path_result_has_has_key"] = result.has("has")
	var again: Dictionary = state.source_data_manager_has_asset_path_state(paths, "c/d.png")
	proof["has_asset_path_deterministic"] = again == result
	var third: Dictionary = state.source_data_manager_has_asset_path_state(paths, "c/d.png")
	proof["has_asset_path_stateless_across_calls"] = third == result
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataManagerHasAssetPathProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
