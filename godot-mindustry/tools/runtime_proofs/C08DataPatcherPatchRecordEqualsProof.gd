extends Node

const state := preload("res://src/game/SourceDataPatcherState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var self_record: Dictionary = {"class_name_value": "PatchRecord", "target": "t1", "field": "f1", "value": 1}
	proof["patch_record_equals_identity_true"] = state.source_data_patcher_patch_record_equals_state(self_record, self_record).get("equals") == true
	proof["patch_record_equals_null_false"] = state.source_data_patcher_patch_record_equals_state(self_record, null).get("equals") == false
	proof["patch_record_equals_class_mismatch_false"] = state.source_data_patcher_patch_record_equals_state(self_record, {"class_name_value": "Other", "target": "t1", "field": "f1", "value": 1}).get("equals") == false
	var twin: Dictionary = {"class_name_value": "PatchRecord", "target": "t1", "field": "f1", "value": 99}
	proof["patch_record_equals_same_target_field_true"] = state.source_data_patcher_patch_record_equals_state(self_record, twin).get("equals") == true
	proof["patch_record_equals_value_ignored"] = state.source_data_patcher_patch_record_equals_state(self_record, twin).get("value_compared") == false
	var target_off: Dictionary = state.source_data_patcher_patch_record_equals_state(self_record, {"class_name_value": "PatchRecord", "target": "t2", "field": "f1", "value": 1})
	proof["patch_record_equals_target_mismatch_short_circuits"] = target_off.get("equals") == false and not target_off.get("guard_evaluated").has("field_equals")
	proof["patch_record_equals_field_mismatch_false"] = state.source_data_patcher_patch_record_equals_state(self_record, {"class_name_value": "PatchRecord", "target": "t1", "field": "f2", "value": 1}).get("equals") == false
	var null_target: Dictionary = {"class_name_value": "PatchRecord", "target": null, "field": "f1", "value": 1}
	proof["patch_record_equals_null_target_throws"] = state.source_data_patcher_patch_record_equals_state(null_target, twin).get("throws") == "NullPointerException"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataPatcherPatchRecordEqualsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
