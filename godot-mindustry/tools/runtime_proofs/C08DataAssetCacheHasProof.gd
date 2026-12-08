extends Node

const patcher_state := preload("res://src/game/SourceDataPatcherState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- DataAssetCache.has(String) (N2631):
# DataAssetCache.has(String) (core/src/mindustry/mod/DataAssetCache.java):
#     public boolean has(String hash){
#         return get(hash) != null;
# get(String) is a map lookup (hashToFile.get, DataAssetCache.java:42-44); the frame hands the null-ness precomputed as `present`.

	proof["data_asset_cache_has_present_true"] = patcher_state.source_data_asset_cache_has_state(true).get("has") == true
	proof["data_asset_cache_has_absent_false"] = patcher_state.source_data_asset_cache_has_state(false).get("has") == false
	proof["data_asset_cache_has_true_is_bool"] = typeof(patcher_state.source_data_asset_cache_has_state(true).get("has")) == TYPE_BOOL
	proof["data_asset_cache_has_false_is_bool"] = typeof(patcher_state.source_data_asset_cache_has_state(false).get("has")) == TYPE_BOOL
	proof["data_asset_cache_has_idempotent"] = patcher_state.source_data_asset_cache_has_state(true) == patcher_state.source_data_asset_cache_has_state(true)
	var result: Dictionary = patcher_state.source_data_asset_cache_has_state(true)
	proof["data_asset_cache_has_returns_bool"] = typeof(result.get("has")) == TYPE_BOOL
	proof["data_asset_cache_has_result_has_key"] = result.has("has")
	proof["data_asset_cache_has_result_size_one"] = result.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataAssetCacheHasProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
