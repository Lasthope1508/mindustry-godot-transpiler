extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- DataAsset.getCacheFileNoNull() (N2671):
	# core/src/mindustry/mod/data/DataAsset.java
	# Frame inputs are precomputed (see the register script).

	var cache: Dictionary = {"HASH1": "cache/HASH1"}
	var override_result: Dictionary = state.source_data_asset_get_cache_file_no_null_state("override/file", "HASH1", cache, "sprites/a.png")
	var hit: Dictionary = state.source_data_asset_get_cache_file_no_null_state(null, "HASH1", cache, "sprites/a.png")
	var miss: Dictionary = state.source_data_asset_get_cache_file_no_null_state(null, "NOPE", cache, "sprites/a.png")
	var null_hash: Dictionary = state.source_data_asset_get_cache_file_no_null_state(null, null, cache, "sounds/b.ogg")
	var again: Dictionary = state.source_data_asset_get_cache_file_no_null_state(null, "HASH1", cache, "sprites/a.png")
	var _interleaved: Dictionary = state.source_data_asset_get_cache_file_state(null, "HASH1", cache)
	var third: Dictionary = state.source_data_asset_get_cache_file_no_null_state(null, "HASH1", cache, "sprites/a.png")
	proof["override_returned"] = override_result.get("cache_file") == "override/file"
	proof["cache_hit_returned"] = hit.get("cache_file") == "cache/HASH1"
	proof["miss_throws_message"] = miss.get("cache_file") == null and miss.get("error") == "Cache file for asset sprites/a.png not found!"
	proof["null_hash_throws"] = null_hash.get("error") == "Cache file for asset sounds/b.ogg not found!"
	proof["error_mentions_path"] = str(miss.get("error", "")).contains("sprites/a.png")
	proof["success_has_no_error"] = not hit.has("error") and hit.size() == 1
	proof["no_null_deterministic"] = again == hit
	proof["no_null_stateless_across_calls"] = third == hit

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataAssetGetCacheFileNoNullProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
