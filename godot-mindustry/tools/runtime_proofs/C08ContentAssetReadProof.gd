extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var types: Array = ["item", "block", "mech_UNUSED", "bullet", "liquid"]
	var r0: Dictionary = state.source_content_asset_read_state(types, 4, 3, [97, 98, 99])
	proof["read_resolves_type"] = r0.get("type") == "liquid"
	var r1: Dictionary = state.source_content_asset_read_state(types, 0, 2, [195, 169])
	proof["read_decodes_utf8"] = r1.get("data") == "é"
	proof["read_ops_order"] = r0.get("ops") == [["read_short"], ["read_int"], ["read_fully", 3]]
	proof["read_ops_lengths"] = r0.get("ops").size() == 3 and r0.get("error") == null
	var r2: Dictionary = state.source_content_asset_read_state(types, 5, 0, [])
	proof["read_oob_ordinal_errors"] = r2.get("type") == null and r2.get("error") == {"error": "ArrayIndexOutOfBoundsException", "index": 5}
	var r3: Dictionary = state.source_content_asset_read_state(types, -1, 0, [])
	proof["read_negative_ordinal_errors"] = r3.get("error") == {"error": "ArrayIndexOutOfBoundsException", "index": -1}
	var r4: Dictionary = state.source_content_asset_read_state(types, 1, -2, [])
	proof["read_negative_length_errors"] = r4.get("type") == "block" and r4.get("error") == {"error": "NegativeArraySizeException", "length": -2}
	var r5: Dictionary = state.source_content_asset_read_state(types, 1, 0, [])
	proof["read_empty_data"] = r5.get("data") == "" and r5.get("error") == null
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentAssetReadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
