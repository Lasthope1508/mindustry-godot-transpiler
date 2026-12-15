extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var hash_bytes: Array = []
	for i in 32:
		hash_bytes.append(255 - i)
	var assets: Array = [
		{"type_ordinal": 0, "path": "patches/a.json", "always_embedded": true, "byte_hash": hash_bytes, "asset": "asset_a"},
		{"type_ordinal": 3, "path": "sprites/b.png", "always_embedded": false, "byte_hash": null, "asset": "asset_b"},
		{"type_ordinal": 4, "path": "sounds/c.mp3", "always_embedded": false, "byte_hash": hash_bytes, "asset": "asset_c"},
	]
	var r: Dictionary = state.source_save_version_write_data_patches_state(false, assets)
	var ops: Array = r.get("ops")
	proof["format_version_first"] = ops[0] == ["write_int", 2]
	proof["size_second"] = ops[1] == ["write_int", 3]
	var forced: Dictionary = state.source_save_version_write_data_patches_state(true, assets)
	proof["force_embed_all"] = forced.get("embed_flags") == [true, true, true] and forced.get("ops").has(["asset_write", "asset_c"])
	proof["always_embedded"] = r.get("embed_flags")[0] == true and ops.has(["asset_write", "asset_a"])
	proof["null_hash_embeds"] = r.get("embed_flags")[1] == true and ops.has(["asset_write", "asset_b"])
	proof["cached_hash_written"] = r.get("embed_flags")[2] == false and ops.has(["write", hash_bytes]) and ops.has(["write_boolean", false])
	var wrapped: Dictionary = state.source_save_version_write_data_patches_state(false, [{"type_ordinal": 200, "path": "x", "always_embedded": true, "byte_hash": hash_bytes, "asset": "asset_x"}])
	proof["byte_ordinal_wrap"] = wrapped.get("ops").has(["write_byte", -56])
	var empty: Dictionary = state.source_save_version_write_data_patches_state(false, [])
	proof["empty_assets"] = empty.get("ops") == [["write_int", 2], ["write_int", 0]] and empty.get("count") == 0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveVersionWriteDataPatchesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
