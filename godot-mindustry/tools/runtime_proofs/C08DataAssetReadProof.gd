extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0: Dictionary = state.source_data_asset_read_state(3, [1, 2, 3], "a.ogg", {}, "cache", 0)
	proof["read_hashes_bytes"] = r0.get("byte_hash") != null and r0.get("byte_hash").size() == 32 and r0.get("string_hash").length() == 52
	proof["read_ops"] = r0.get("ops") == [["read_int"], ["read_fully", 3]] and r0.get("error") == null
	var r1: Dictionary = state.source_data_asset_read_state(0, [], "a.ogg", {}, "cache", 0)
	proof["read_empty_logs_and_returns"] = r1.get("ops") == [["read_int"], ["log_err", "Empty asset in save: @", "a.ogg"]] and r1.get("error") == null
	proof["read_empty_no_hash"] = r1.get("byte_hash") == null and r1.get("string_hash") == null and r1.get("wrote") == false and r1.get("hash_to_file") == {}
	var r2: Dictionary = state.source_data_asset_read_state(-1, [], "a.ogg", {}, "cache", 0)
	proof["read_negative_throws"] = r2.get("error") == {"error": "NegativeArraySizeException", "length": -1} and r2.get("ops") == [["read_int"]]
	var r3: Dictionary = state.source_data_asset_read_state(5, [1, 2], "a.ogg", {}, "cache", 0)
	proof["read_eof_throws"] = r3.get("error") == {"error": "EOFException"} and r3.get("byte_hash") == null
	var r4: Dictionary = state.source_data_asset_read_state(3, [1, 2, 3, 9, 9], "a.ogg", {}, "cache", 0)
	proof["read_slices_extra"] = r4.get("string_hash") == r0.get("string_hash")
	var r5: Dictionary = state.source_data_asset_read_state(3, [1, 2, 3], "a.ogg", {}, "cache", 3)
	proof["read_wrote_flag"] = r0.get("wrote") == true and r5.get("wrote") == false
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataAssetReadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
