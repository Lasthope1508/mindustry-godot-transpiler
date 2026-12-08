extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.validClientPlanConfig(Object) (N2622):
	# TypeIO.java:658-660:
	# static boolean validClientPlanConfig(Object o){
	# return o == null || o instanceof Number || o instanceof Boolean || o instanceof Content;
	# Frame: the GD function receives the values
	# the Java Reads stream would have produced,
	# already read -- there is no stream in GD.

	var result: Dictionary = state.source_type_io_valid_client_plan_config_state(true, false, false, false)
	proof["valid_null_is_true"] = result.get("valid") == true
	proof["valid_number_is_true"] = state.source_type_io_valid_client_plan_config_state(false, true, false, false).get("valid") == true
	proof["valid_boolean_is_true"] = state.source_type_io_valid_client_plan_config_state(false, false, true, false).get("valid") == true
	proof["valid_content_is_true"] = state.source_type_io_valid_client_plan_config_state(false, false, false, true).get("valid") == true
	proof["valid_none_is_false"] = state.source_type_io_valid_client_plan_config_state(false, false, false, false).get("valid") == false
	proof["valid_returns_one_key_envelope"] = result.size() == 1 and result.has("valid")
	proof["valid_result_has_valid_key"] = result.has("valid")
	var again: Dictionary = state.source_type_io_valid_client_plan_config_state(true, false, false, false)
	proof["valid_deterministic"] = again == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOValidClientPlanConfigProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
