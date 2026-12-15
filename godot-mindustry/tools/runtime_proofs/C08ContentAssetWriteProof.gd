extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0: Dictionary = state.source_content_asset_write_state(6, "abc")
	proof["write_short_first"] = r0.get("ops")[0] == ["write_short", 6]
	proof["write_int_length"] = r0.get("ops")[1] == ["write_int", 3]
	proof["write_bytes_last"] = r0.get("ops")[2] == ["write", [97, 98, 99]]
	proof["write_ops_order"] = r0.get("ops") == [["write_short", 6], ["write_int", 3], ["write", [97, 98, 99]]]
	var r1: Dictionary = state.source_content_asset_write_state(0, "é")
	proof["write_utf8_multibyte"] = r1.get("ops")[2] == ["write", [195, 169]]
	var r2: Dictionary = state.source_content_asset_write_state(13, "")
	proof["write_empty_data"] = r2.get("ops") == [["write_short", 13], ["write_int", 0], ["write", []]]
	proof["write_byte_length"] = r1.get("byte_length") == 2 and r0.get("byte_length") == 3
	proof["write_three_ops"] = r0.get("ops").size() == 3
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentAssetWriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
