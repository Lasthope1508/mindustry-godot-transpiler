extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_save12_read_data_patches_state(7, 1, [
		{"len": 2, "bytes": [104, 105]},
	], 1, [
		{"name": "img", "width": 4, "height": 5, "len": 2, "bytes": [1, 2]},
	])
	proof["patches_and_images_fire_load_order"] = r.get("assets") == ["hi", ["img", [1, 2]]] and r.get("count") == 2 and r.get("completed") == true and r.get("thrown") == false and r.get("ops") == [["read_int_version", 7], ["read_int_patch_amount", 1], ["read_int", 2], ["read_fully", [104, 105]], ["add_patch_asset", "hi"], ["read_int_image_amount", 1], ["read_utf", "img"], ["read_short", 4], ["read_short", 5], ["read_int", 2], ["read_fully", [1, 2]], ["add_image_asset", "img", [1, 2]], ["fire_data_patch_load", ["hi", ["img", [1, 2]]]], ["data_load", ["hi", ["img", [1, 2]]]]]
	var zero: Dictionary = state.source_save12_read_data_patches_state(-99, 0, [], 0, [])
	proof["version_ignored_and_zero_counts"] = zero.get("assets") == [] and zero.get("count") == 0 and zero.get("completed") == true and zero.get("ops") == [["read_int_version", -99], ["read_int_patch_amount", 0], ["read_int_image_amount", 0], ["fire_data_patch_load", []], ["data_load", []]]
	var neg_counts: Dictionary = state.source_save12_read_data_patches_state(1, -3, [], -1, [])
	proof["negative_counts_skip_loops"] = neg_counts.get("assets") == [] and neg_counts.get("completed") == true and neg_counts.get("thrown") == false and neg_counts.get("ops") == [["read_int_version", 1], ["read_int_patch_amount", -3], ["read_int_image_amount", -1], ["fire_data_patch_load", []], ["data_load", []]]
	var neg_patch: Dictionary = state.source_save12_read_data_patches_state(1, 2, [
		{"len": 1, "bytes": [97]},
		{"len": -3, "bytes": []},
	], 0, [])
	proof["negative_patch_len"] = neg_patch.get("assets") == ["a"] and neg_patch.get("count") == 1 and neg_patch.get("thrown") == true and neg_patch.get("completed") == false and neg_patch.get("error") == "NegativeArraySizeException: -3" and not str(neg_patch.get("ops")).contains("fire_data_patch_load")
	var short_image: Dictionary = state.source_save12_read_data_patches_state(1, 0, [], 1, [
		{"name": "x", "width": 1, "height": 1, "len": 4, "bytes": [9]},
	])
	proof["short_image_bytes_eof"] = short_image.get("assets") == [] and short_image.get("thrown") == true and short_image.get("completed") == false and short_image.get("error") == "EOFException" and short_image.get("ops")[-1] == ["read_fully", 4]
	var missing_image: Dictionary = state.source_save12_read_data_patches_state(1, 1, [
		{"len": 1, "bytes": [97]},
	], 1, [])
	proof["missing_image_entry_eof"] = missing_image.get("assets") == ["a"] and missing_image.get("thrown") == true and missing_image.get("completed") == false and missing_image.get("error") == "EOFException" and missing_image.get("ops")[-1] == ["read_int_image_amount", 1]
	var neg_image: Dictionary = state.source_save12_read_data_patches_state(1, 0, [], 1, [
		{"name": "x", "width": 1, "height": 2, "len": -1, "bytes": []},
	])
	proof["negative_image_len"] = neg_image.get("assets") == [] and neg_image.get("thrown") == true and neg_image.get("completed") == false and neg_image.get("error") == "NegativeArraySizeException: -1" and neg_image.get("ops")[-1] == ["read_int", -1]
	var utf: Dictionary = state.source_save12_read_data_patches_state(1, 1, [
		{"len": 2, "bytes": [195, 169]},
	], 1, [
		{"name": "w", "width": 40000, "height": -40000, "len": 0, "bytes": []},
	])
	proof["utf8_and_short_wrap"] = utf.get("assets") == ["é", ["w", []]] and utf.get("completed") == true and utf.get("ops").has(["read_short", -25536]) and utf.get("ops").has(["read_short", 25536])

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08Save12ReadDataPatchesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
