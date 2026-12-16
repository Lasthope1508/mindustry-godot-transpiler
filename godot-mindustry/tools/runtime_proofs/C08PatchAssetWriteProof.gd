extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0: Dictionary = state.source_patch_asset_write_state("{\"x\":1}")
	proof["write_ops"] = r0.get("ops") == [["write_int", 7], ["write", [123, 34, 120, 34, 58, 49, 125]]]
	proof["write_byte_length"] = r0.get("byte_length") == 7
	var r1: Dictionary = state.source_patch_asset_write_state("")
	proof["write_empty"] = r1.get("ops") == [["write_int", 0], ["write", []]] and r1.get("byte_length") == 0
	var r2: Dictionary = state.source_patch_asset_write_state("\u00e9")
	proof["write_utf8_multibyte"] = r2.get("ops") == [["write_int", 2], ["write", [195, 169]]] and r2.get("byte_length") == 2
	var back: Dictionary = state.source_patch_asset_read_stream_state(r0.get("byte_length"), r0.get("ops")[1][1], "old")
	proof["write_roundtrip_len"] = back.get("patch") == "{\"x\":1}"
	var r3: Dictionary = state.source_patch_asset_write_state("ab")
	proof["write_ascii_bytes"] = r3.get("ops") == [["write_int", 2], ["write", [97, 98]]]
	var r4: Dictionary = state.source_patch_asset_write_state("a\nb")
	proof["write_newline"] = r4.get("ops") == [["write_int", 3], ["write", [97, 10, 98]]]
	var r5: Dictionary = state.source_patch_asset_write_state("0123456789")
	proof["write_long"] = r5.get("byte_length") == 10 and r5.get("ops")[0] == ["write_int", 10]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PatchAssetWriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
