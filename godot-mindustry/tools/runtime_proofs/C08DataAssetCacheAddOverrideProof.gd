extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- DataAssetCache.addOverride(String, Fi) (N2684): core/src/mindustry/mod/DataAssetCache.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var base: Dictionary = {"hash_a": "cache/a"}
	var result: Dictionary = state.source_data_asset_cache_add_override_state(base, "hash_b", "override/b")
	proof["add_override_added"] = result.get("hash_to_file", {}).get("hash_b") == "override/b"
	var overwritten: Dictionary = state.source_data_asset_cache_add_override_state(base, "hash_a", "override/a")
	proof["add_override_overwrite"] = overwritten.get("hash_to_file", {}).get("hash_a") == "override/a"
	proof["add_override_size_kept_on_overwrite"] = overwritten.get("hash_to_file", {}).size() == 1
	proof["add_override_input_unmutated"] = base.size() == 1 and base.get("hash_a") == "cache/a"
	var null_source: Dictionary = state.source_data_asset_cache_add_override_state(base, "hash_null", null)
	proof["add_override_null_source_stored"] = null_source.get("hash_to_file", {}).has("hash_null") and null_source.get("hash_to_file", {}).get("hash_null") == null
	proof["add_override_other_entries_kept"] = result.get("hash_to_file", {}).get("hash_a") == "cache/a"
	proof["add_override_empty_map"] = state.source_data_asset_cache_add_override_state({}, "only", "override/only").get("hash_to_file", {}).size() == 1
	proof["add_override_one_key_envelope"] = result.size() == 1 and result.has("hash_to_file")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataAssetCacheAddOverrideProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
