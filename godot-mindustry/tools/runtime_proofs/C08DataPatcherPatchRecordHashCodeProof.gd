extends Node

const state := preload("res://src/game/SourceDataPatcherState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	proof["patch_record_hash_code_basic"] = state.source_data_patcher_patch_record_hash_code_state(2, 3).get("hash_code") == 65
	proof["patch_record_hash_code_zero"] = state.source_data_patcher_patch_record_hash_code_state(0, 0).get("hash_code") == 0
	proof["patch_record_hash_code_negative"] = state.source_data_patcher_patch_record_hash_code_state(-1, -1).get("hash_code") == -32
	proof["patch_record_hash_code_wrap_positive"] = state.source_data_patcher_patch_record_hash_code_state(2147483647, 0).get("hash_code") == 2147483617
	proof["patch_record_hash_code_wrap_negative"] = state.source_data_patcher_patch_record_hash_code_state(-2147483648, 0).get("hash_code") == -2147483648
	proof["patch_record_hash_code_field_only"] = state.source_data_patcher_patch_record_hash_code_state(0, 7).get("hash_code") == 7
	proof["patch_record_hash_code_target_only"] = state.source_data_patcher_patch_record_hash_code_state(1, 0).get("hash_code") == 31
	proof["patch_record_hash_code_repeat_same"] = state.source_data_patcher_patch_record_hash_code_state(5, 6) == state.source_data_patcher_patch_record_hash_code_state(5, 6)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataPatcherPatchRecordHashCodeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
