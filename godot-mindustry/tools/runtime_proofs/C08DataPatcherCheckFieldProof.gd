extends Node

const state := preload("res://src/game/SourceDataPatcherState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- DataPatcher.checkField(Field) (N2651):
	# mod/DataPatcher.java:
	# boolean checkField(Field field){
	# if(field.isAnnotationPresent(NoPatch.class) || field.getDeclaringClass().isAnnotationPresent(NoPatch.class)){

	var result: Dictionary = state.source_data_patcher_check_field_state(true, false)
	proof["check_field_field_flag"] = result.get("cannot_edit") == true
	proof["check_field_class_flag"] = state.source_data_patcher_check_field_state(false, true).get("cannot_edit") == true
	proof["check_field_neither"] = state.source_data_patcher_check_field_state(false, false).get("cannot_edit") == false
	proof["check_field_both"] = state.source_data_patcher_check_field_state(true, true).get("cannot_edit") == true
	proof["check_field_one_key_envelope"] = result.size() == 1 and result.has("cannot_edit")
	proof["check_field_result_is_bool"] = typeof(result.get("cannot_edit")) == TYPE_BOOL
	var again: Dictionary = state.source_data_patcher_check_field_state(true, false)
	proof["check_field_deterministic"] = again == result
	var third: Dictionary = state.source_data_patcher_check_field_state(true, false)
	proof["check_field_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataPatcherCheckFieldProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
