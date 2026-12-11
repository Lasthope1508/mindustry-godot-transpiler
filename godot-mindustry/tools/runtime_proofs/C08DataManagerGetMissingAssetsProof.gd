extends Node

const state := preload("res://src/game/SourceDataManagerState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- DataManager.getMissingAssets() (N2684): core/src/mindustry/mod/DataManager.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var assets: Array = [
		{"name": "missing_a", "override_cache_file_present": false, "string_hash_present": false, "asset_cache_has_hash": false},
		{"name": "cached_override", "override_cache_file_present": true, "string_hash_present": false, "asset_cache_has_hash": false},
		{"name": "cached_hash", "override_cache_file_present": false, "string_hash_present": true, "asset_cache_has_hash": true},
		{"name": "missing_b", "override_cache_file_present": false, "string_hash_present": true, "asset_cache_has_hash": false},
	]
	var result: Dictionary = state.source_data_manager_get_missing_assets_state(assets)
	proof["get_missing_assets_selected"] = result.get("missing_assets", []) == ["missing_a", "missing_b"]
	proof["get_missing_assets_cached_excluded"] = not result.get("missing_assets", []).has("cached_hash")
	proof["get_missing_assets_override_counts_cached"] = not result.get("missing_assets", []).has("cached_override")
	proof["get_missing_assets_hash_in_cache_counts"] = state.source_data_manager_get_missing_assets_state([assets[2]]).get("missing_assets", []).is_empty()
	proof["get_missing_assets_hash_not_in_cache_missing"] = state.source_data_manager_get_missing_assets_state([assets[3]]).get("missing_assets", []) == ["missing_b"]
	proof["get_missing_assets_order_kept"] = result.get("missing_assets", [])[0] == "missing_a"
	proof["get_missing_assets_empty_input"] = state.source_data_manager_get_missing_assets_state([]).get("missing_assets", []).is_empty()
	proof["get_missing_assets_one_key_envelope"] = result.size() == 1 and result.has("missing_assets")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataManagerGetMissingAssetsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
