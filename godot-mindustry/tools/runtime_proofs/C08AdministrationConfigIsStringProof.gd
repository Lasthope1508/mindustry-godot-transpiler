extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.Config.isString() (N2617):
	# Administration.java:582-584:
	# public boolean isString(){
	# return defaultValue instanceof String;
	# Frame (C8-26 SLOT-A7): VALUE-FRAME -- the frame supplies defaultValue;
	# GD applies the instanceof check (`is String`).
	var from_string: Dictionary = state.source_administration_config_is_string_state("off")
	proof["is_string_true_for_string_default"] = from_string.get("is_string", false) == true
	var from_int: Dictionary = state.source_administration_config_is_string_state(6)
	proof["is_string_false_for_int_default"] = from_int.get("is_string", true) == false
	var from_bool: Dictionary = state.source_administration_config_is_string_state(true)
	proof["is_string_false_for_bool_default"] = from_bool.get("is_string", true) == false
	proof["is_string_returns_one_key_envelope"] = from_string.size() == 1 and from_string.has("is_string")
	proof["is_string_result_has_is_string_key"] = from_string.has("is_string")
	var again: Dictionary = state.source_administration_config_is_string_state("off")
	proof["is_string_deterministic"] = again == from_string
	var third: Dictionary = state.source_administration_config_is_string_state("off")
	proof["is_string_stateless_across_calls"] = third == from_string
	proof["is_string_output_is_bool"] = typeof(from_string.get("is_string")) == TYPE_BOOL
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationConfigIsStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
