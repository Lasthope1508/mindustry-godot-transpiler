extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var hash_bytes: Array = []
	for i in 32:
		hash_bytes.append(i)
	var entries: Array = [
		{"type_id": 0, "path": "patches/a.json", "embedded": true, "asset": "asset_a"},
		{"type_id": 3, "path": "sprites/b.png", "embedded": false, "hash": hash_bytes, "is_cached": false, "asset": "asset_b"},
		{"type_id": 2, "path": "bundles/c.properties", "embedded": false, "hash": hash_bytes, "is_cached": true, "asset": "asset_c"},
	]
	var r: Dictionary = state.source_save_version_read_data_patches_state(2, 3, entries)
	var ops: Array = r.get("ops")
	proof["version_ignored_first"] = ops[0] == ["read_int", 2]
	proof["total_second"] = ops[1] == ["read_int", 3]
	proof["embedded_read"] = ops.has(["asset_read", "asset_a"]) and not ops.has(["read_fully", hash_bytes, "asset_a"])
	proof["hash_branch_warn"] = ops.has(["set_hash", "asset_b", hash_bytes]) and ops.has(["log_warn", "Asset @: cache file not found.", "sprites/b.png"])
	var warn_count: int = 0
	for op in ops:
		if op[0] == "log_warn":
			warn_count += 1
	proof["cached_no_warn"] = warn_count == 1
	var bad: Dictionary = state.source_save_version_read_data_patches_state(2, 2, [entries[0], {"type_id": 6, "path": "x", "embedded": true, "asset": "asset_x"}])
	proof["invalid_type_throws"] = bad.get("thrown") == true and bad.get("error") == "Invalid asset type ID: 6" and bad.get("assets") == ["asset_a"] and bad.get("completed") == false
	var neg: Dictionary = state.source_save_version_read_data_patches_state(2, -1, [])
	proof["negative_total_throws"] = neg.get("thrown") == true and neg.get("error") == "NegativeArraySizeException: -1" and neg.get("ops").size() == 2
	proof["fire_then_load"] = ops[ops.size() - 2][0] == "fire_data_patch_load" and ops[ops.size() - 1][0] == "data_load" and r.get("assets") == ["asset_a", "asset_b", "asset_c"] and r.get("completed") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveVersionReadDataPatchesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
