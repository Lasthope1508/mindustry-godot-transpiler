extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- DataAsset.isCached() (N2651):
	# mod/data/DataAsset.java:
	# public boolean isCached(){
	# return overrideCacheFile != null || (stringHash != null && Vars.assetCache.has(stringHash));

	var result: Dictionary = state.source_data_asset_is_cached_state(true, false, false)
	proof["is_cached_override"] = result.get("is_cached") == true
	proof["is_cached_hash_hit"] = state.source_data_asset_is_cached_state(false, true, true).get("is_cached") == true
	proof["is_cached_hash_miss"] = state.source_data_asset_is_cached_state(false, true, false).get("is_cached") == false
	proof["is_cached_no_hash"] = state.source_data_asset_is_cached_state(false, false, true).get("is_cached") == false
	proof["is_cached_one_key_envelope"] = result.size() == 1 and result.has("is_cached")
	proof["is_cached_result_is_bool"] = typeof(result.get("is_cached")) == TYPE_BOOL
	var again: Dictionary = state.source_data_asset_is_cached_state(true, false, false)
	proof["is_cached_deterministic"] = again == result
	var third: Dictionary = state.source_data_asset_is_cached_state(true, false, false)
	proof["is_cached_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataAssetIsCachedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
