extends Node

const state := preload("res://src/game/SourceScriptsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Scripts.getError(Throwable, boolean) (N2651):
	# mod/Scripts.java:
	# private String getError(Throwable t, boolean log){
	# return t.getClass().getSimpleName() + (t.getMessage() == null ? "" : ": " + t.getMessage());

	var result: Dictionary = state.source_scripts_get_error_state("RuntimeException", "boom", false)
	proof["get_error_with_message"] = result.get("error") == "RuntimeException: boom"
	proof["get_error_null_message"] = state.source_scripts_get_error_state("NullPointerException", null, false).get("error") == "NullPointerException"
	proof["get_error_empty_message"] = state.source_scripts_get_error_state("Error", "", true).get("error") == "Error: "
	proof["get_error_log_ignored"] = state.source_scripts_get_error_state("X", "m", true) == state.source_scripts_get_error_state("X", "m", false)
	proof["get_error_one_key_envelope"] = result.size() == 1 and result.has("error")
	proof["get_error_result_is_string"] = typeof(result.get("error")) == TYPE_STRING
	var again: Dictionary = state.source_scripts_get_error_state("RuntimeException", "boom", false)
	proof["get_error_deterministic"] = again == result
	var third: Dictionary = state.source_scripts_get_error_state("RuntimeException", "boom", false)
	proof["get_error_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ScriptsGetErrorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
