extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0: Dictionary = state.source_data_asset_write_state({"token": "f"}, null, {}, true, [1, 2, 3], "a.ogg", null)
	proof["write_embeds_bytes"] = r0.get("cache_file") == {"token": "f"} and r0.get("exists_checked") == true
	proof["write_ops"] = r0.get("ops") == [["read_bytes", {"token": "f"}], ["write_int", 3], ["write", [1, 2, 3]]]
	var r1: Dictionary = state.source_data_asset_write_state(null, null, {}, true, [1], "a.ogg", null)
	proof["write_missing_logs_zero"] = r1.get("ops") == [["log_err", "Failed to embed asset in save: missing cache file: a.ogg"], ["write_int", 0]]
	proof["write_null_skips_exists"] = r1.get("cache_file") == null and r1.get("exists_checked") == false
	var r2: Dictionary = state.source_data_asset_write_state({"token": "f"}, null, {}, false, [1], "a.ogg", null)
	proof["write_not_exists_zero"] = r2.get("exists_checked") == true and r2.get("ops") == [["log_err", "Failed to embed asset in save: missing cache file: a.ogg"], ["write_int", 0]]
	var r3: Dictionary = state.source_data_asset_write_state({"token": "f"}, null, {}, true, [1], "a.ogg", {"error": "arc"})
	proof["write_caught_logs_zero"] = r3.get("ops") == [["read_bytes", {"token": "f"}], ["log_err", "Failed to write asset to save: a.ogg", {"error": "arc"}], ["write_int", 0]]
	var r4: Dictionary = state.source_data_asset_write_state(null, "abc", {"abc": {"token": "g"}}, true, [7], "a.ogg", null)
	proof["write_hash_lookup"] = r4.get("cache_file") == {"token": "g"} and r4.get("ops") == [["read_bytes", {"token": "g"}], ["write_int", 1], ["write", [7]]]
	proof["write_error_always_null"] = r0.get("error") == null and r1.get("error") == null and r3.get("error") == null
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataAssetWriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
