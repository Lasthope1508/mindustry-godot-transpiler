extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_save11_read_data_patches_state(2, [
		{"len": 2, "bytes": [104, 105]},
		{"len": 1, "bytes": [120]},
	])
	proof["two_patches_fire_load_order"] = r.get("assets") == ["hi", "x"] and r.get("count") == 2 and r.get("completed") == true and r.get("thrown") == false and r.get("ops") == [["read_unsigned_byte", 2], ["read_int", 2], ["read_fully", [104, 105]], ["add_patch_asset", "hi"], ["read_int", 1], ["read_fully", [120]], ["add_patch_asset", "x"], ["fire_data_patch_load", ["hi", "x"]], ["data_load", ["hi", "x"]]]
	var zero: Dictionary = state.source_save11_read_data_patches_state(0, [])
	proof["zero_amount_fires_empty"] = zero.get("assets") == [] and zero.get("count") == 0 and zero.get("completed") == true and zero.get("ops") == [["read_unsigned_byte", 0], ["fire_data_patch_load", []], ["data_load", []]]
	var wrap: Dictionary = state.source_save11_read_data_patches_state(258, [
		{"len": 1, "bytes": [97]},
		{"len": 1, "bytes": [98]},
		{"len": 1, "bytes": [99]},
	])
	proof["amount_unsigned_byte_wrap"] = wrap.get("assets") == ["a", "b"] and wrap.get("ops")[0] == ["read_unsigned_byte", 2] and wrap.get("completed") == true
	var neg: Dictionary = state.source_save11_read_data_patches_state(2, [
		{"len": 1, "bytes": [97]},
		{"len": -3, "bytes": []},
	])
	proof["negative_len_negative_array_size"] = neg.get("assets") == ["a"] and neg.get("count") == 1 and neg.get("thrown") == true and neg.get("completed") == false and neg.get("error") == "NegativeArraySizeException: -3" and not str(neg.get("ops")).contains("fire_data_patch_load")
	var short_bytes: Dictionary = state.source_save11_read_data_patches_state(1, [
		{"len": 4, "bytes": [97, 98]},
	])
	proof["short_bytes_eof"] = short_bytes.get("assets") == [] and short_bytes.get("thrown") == true and short_bytes.get("completed") == false and short_bytes.get("error") == "EOFException" and short_bytes.get("ops") == [["read_unsigned_byte", 1], ["read_int", 4], ["read_fully", 4]]
	var missing: Dictionary = state.source_save11_read_data_patches_state(2, [
		{"len": 1, "bytes": [97]},
	])
	proof["missing_entry_eof"] = missing.get("assets") == ["a"] and missing.get("thrown") == true and missing.get("completed") == false and missing.get("error") == "EOFException" and missing.get("ops")[-1] == ["add_patch_asset", "a"]
	var utf: Dictionary = state.source_save11_read_data_patches_state(2, [
		{"len": 2, "bytes": [195, 169]},
		{"len": 1, "bytes": [255]},
	])
	proof["utf8_decode_and_replacement"] = utf.get("assets") == ["é", "�"] and utf.get("completed") == true
	var extra: Dictionary = state.source_save11_read_data_patches_state(2, [
		{"len": 2, "bytes": [97, 98, 99, 100]},
		{"len": 0, "bytes": [120]},
	])
	proof["extra_bytes_ignored_and_len_zero"] = extra.get("assets") == ["ab", ""] and extra.get("count") == 2 and extra.get("completed") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08Save11ReadDataPatchesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
