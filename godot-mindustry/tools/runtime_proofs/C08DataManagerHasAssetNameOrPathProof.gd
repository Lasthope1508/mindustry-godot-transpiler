extends Node

const state := preload("res://src/game/SourceDataManagerState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- DataManager.hasAssetNameOrPath(DataAssetType, String, String) (N2614):
	# DataManager.java:259-260:
	# public boolean hasAssetNameOrPath(DataAssetType type, String name, String path){
	# return getAssets(type).contains(a -> a.name.equals(name) || a.path.equals(path));
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.
	var names: Array = ["first", "second"]
	var paths: Array = ["one/path", "two/path"]
	var result: Dictionary = state.source_data_manager_has_asset_name_or_path_state(names, paths, "second", "no/path")
	proof["has_asset_name_or_path_true_on_name_match"] = result.get("has") == true
	var by_path: Dictionary = state.source_data_manager_has_asset_name_or_path_state(names, paths, "no-name", "one/path")
	proof["has_asset_name_or_path_true_on_path_match"] = by_path.get("has") == true
	var neither: Dictionary = state.source_data_manager_has_asset_name_or_path_state(names, paths, "no-name", "no/path")
	proof["has_asset_name_or_path_false_when_neither_matches"] = neither.get("has") == false
	proof["has_asset_name_or_path_is_bool"] = typeof(result.get("has")) == TYPE_BOOL
	proof["has_asset_name_or_path_returns_one_key_envelope"] = result.size() == 1 and result.has("has")
	proof["has_asset_name_or_path_result_has_has_key"] = result.has("has")
	var again: Dictionary = state.source_data_manager_has_asset_name_or_path_state(names, paths, "second", "no/path")
	proof["has_asset_name_or_path_deterministic"] = again == result
	var third: Dictionary = state.source_data_manager_has_asset_name_or_path_state(names, paths, "second", "no/path")
	proof["has_asset_name_or_path_stateless_across_calls"] = third == result
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataManagerHasAssetNameOrPathProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
