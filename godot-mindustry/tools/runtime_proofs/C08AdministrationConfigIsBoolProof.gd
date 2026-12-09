extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.Config.isBool() (N2617):
	# Administration.java:578-580:
	# public boolean isBool(){
	# return defaultValue instanceof Boolean;
	# Frame (C8-26 SLOT-A7): VALUE-FRAME -- the frame supplies defaultValue;
	# GD applies the instanceof check (`is bool`).
	var from_bool: Dictionary = state.source_administration_config_is_bool_state(true)
	proof["is_bool_true_for_bool_default"] = from_bool.get("is_bool", false) == true
	var from_int: Dictionary = state.source_administration_config_is_bool_state(6)
	proof["is_bool_false_for_int_default"] = from_int.get("is_bool", true) == false
	var from_string: Dictionary = state.source_administration_config_is_bool_state("off")
	proof["is_bool_false_for_string_default"] = from_string.get("is_bool", true) == false
	proof["is_bool_returns_one_key_envelope"] = from_bool.size() == 1 and from_bool.has("is_bool")
	proof["is_bool_result_has_is_bool_key"] = from_bool.has("is_bool")
	var again: Dictionary = state.source_administration_config_is_bool_state(true)
	proof["is_bool_deterministic"] = again == from_bool
	var third: Dictionary = state.source_administration_config_is_bool_state(true)
	proof["is_bool_stateless_across_calls"] = third == from_bool
	proof["is_bool_output_is_bool"] = typeof(from_bool.get("is_bool")) == TYPE_BOOL
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationConfigIsBoolProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
