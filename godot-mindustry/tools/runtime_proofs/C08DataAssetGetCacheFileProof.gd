extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- DataAsset.getCacheFile() (N2671):
	# core/src/mindustry/mod/data/DataAsset.java
	# Frame inputs are precomputed (see the register script).

	var cache: Dictionary = {"HASH1": "cache/HASH1", "HASH2": "cache/HASH2"}
	var override_result: Dictionary = state.source_data_asset_get_cache_file_state("override/file", "HASH1", cache)
	var hit: Dictionary = state.source_data_asset_get_cache_file_state(null, "HASH2", cache)
	var miss: Dictionary = state.source_data_asset_get_cache_file_state(null, "NOPE", cache)
	var null_hash: Dictionary = state.source_data_asset_get_cache_file_state(null, null, cache)
	var again: Dictionary = state.source_data_asset_get_cache_file_state(null, "HASH2", cache)
	var _interleaved: Dictionary = state.source_data_asset_is_cached_state(false, true, true)
	var third: Dictionary = state.source_data_asset_get_cache_file_state(null, "HASH2", cache)
	proof["override_wins_over_cache"] = override_result.get("cache_file") == "override/file"
	proof["cache_hit_by_hash"] = hit.get("cache_file") == "cache/HASH2"
	proof["cache_miss_returns_null"] = miss.has("cache_file") and miss.get("cache_file") == null
	proof["null_hash_returns_null"] = null_hash.has("cache_file") and null_hash.get("cache_file") == null
	proof["get_cache_file_one_key_envelope"] = hit.size() == 1 and hit.has("cache_file")
	proof["get_cache_file_deterministic"] = again == hit
	proof["get_cache_file_stateless_across_calls"] = third == hit
	proof["result_has_cache_file_key"] = hit.has("cache_file")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataAssetGetCacheFileProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
