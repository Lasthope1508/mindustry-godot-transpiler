extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_content_remove_content_state()
	var r2: Dictionary = state.source_content_remove_content_state()
	proof["crc_ops_empty"] = r.get("ops") == []
	proof["crc_ops_is_array"] = r.get("ops") is Array
	proof["crc_result_single_key"] = r.size() == 1 and r.has("ops")
	proof["crc_repeat_empty"] = r2.get("ops") == []
	proof["crc_ops_not_shared"] = not is_same(r.get("ops"), r2.get("ops"))
	proof["crc_no_error_key"] = not r.has("error")
	proof["crc_result_is_dictionary"] = r is Dictionary
	proof["crc_ops_size_zero"] = r.get("ops").size() == 0
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentRemoveContentProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
