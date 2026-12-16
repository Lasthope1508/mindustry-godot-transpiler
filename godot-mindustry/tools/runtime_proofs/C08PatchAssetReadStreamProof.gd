extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0: Dictionary = state.source_patch_asset_read_stream_state(7, [123, 34, 120, 34, 58, 49, 125], "old")
	proof["stream_decodes_patch"] = r0.get("patch") == "{\"x\":1}"
	proof["stream_ops"] = r0.get("ops") == [["read_int"], ["read_fully", 7]] and r0.get("error") == null
	var r1: Dictionary = state.source_patch_asset_read_stream_state(0, [], "old")
	proof["stream_empty_patch"] = r1.get("patch") == "" and r1.get("error") == null
	var r2: Dictionary = state.source_patch_asset_read_stream_state(-2, [], "old")
	proof["stream_negative_throws"] = r2.get("error") == {"error": "NegativeArraySizeException", "length": -2} and r2.get("ops") == [["read_int"]]
	var r3: Dictionary = state.source_patch_asset_read_stream_state(5, [97, 98], "old")
	proof["stream_eof_throws"] = r3.get("error") == {"error": "EOFException"}
	var r4: Dictionary = state.source_patch_asset_read_stream_state(2, [97, 98, 99], "old")
	proof["stream_slices_extra"] = r4.get("patch") == "ab"
	var r5: Dictionary = state.source_patch_asset_read_stream_state(2, [195, 169], "old")
	proof["stream_utf8_multibyte"] = r5.get("patch") == "\u00e9"
	proof["stream_keeps_old_on_throw"] = r2.get("patch") == "old" and r3.get("patch") == "old"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PatchAssetReadStreamProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
