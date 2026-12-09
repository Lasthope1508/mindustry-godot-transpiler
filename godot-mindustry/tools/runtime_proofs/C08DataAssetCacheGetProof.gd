extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- DataAssetCache.get(String) (N2651):
	# mod/DataAssetCache.java:
	# public synchronized @Nullable Fi get(String shaHash){
	# return hashToFile.get(shaHash);

	var by_hash: Dictionary = {"abc": "cache/abc"}
	var result: Dictionary = state.source_data_asset_cache_get_state("abc", by_hash)
	proof["asset_cache_get_found"] = result.get("file") == "cache/abc"
	proof["asset_cache_get_missing_is_null"] = state.source_data_asset_cache_get_state("zzz", by_hash).get("file") == null
	proof["asset_cache_get_null_hash_is_null"] = state.source_data_asset_cache_get_state(null, by_hash).get("file") == null
	proof["asset_cache_get_empty_map_is_null"] = state.source_data_asset_cache_get_state("abc", {}).get("file") == null
	proof["asset_cache_get_one_key_envelope"] = result.size() == 1 and result.has("file")
	proof["asset_cache_get_result_is_string"] = typeof(result.get("file")) == TYPE_STRING
	var again: Dictionary = state.source_data_asset_cache_get_state("abc", by_hash)
	proof["asset_cache_get_deterministic"] = again == result
	var third: Dictionary = state.source_data_asset_cache_get_state("abc", by_hash)
	proof["asset_cache_get_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataAssetCacheGetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
