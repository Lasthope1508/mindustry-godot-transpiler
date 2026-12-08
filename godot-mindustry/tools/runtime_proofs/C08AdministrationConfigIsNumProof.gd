extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.Config.isNum() (N2617):
	# Administration.java:574-576:
	# public boolean isNum(){
	# return defaultValue instanceof Integer;
	# Frame (C8-26 SLOT-A7): VALUE-FRAME -- the frame supplies defaultValue;
	# GD applies the instanceof check. GD `is int` does NOT match a bool
	# (typeof separates the two), so Boolean defaults are correctly not
	# numbers.
	var from_int: Dictionary = state.source_administration_config_is_num_state(6)
	proof["is_num_true_for_int_default"] = from_int.get("is_num", false) == true
	var from_bool: Dictionary = state.source_administration_config_is_num_state(true)
	proof["is_num_false_for_bool_default"] = from_bool.get("is_num", true) == false
	var from_string: Dictionary = state.source_administration_config_is_num_state("off")
	proof["is_num_false_for_string_default"] = from_string.get("is_num", true) == false
	proof["is_num_returns_one_key_envelope"] = from_int.size() == 1 and from_int.has("is_num")
	proof["is_num_result_has_is_num_key"] = from_int.has("is_num")
	var again: Dictionary = state.source_administration_config_is_num_state(6)
	proof["is_num_deterministic"] = again == from_int
	var third: Dictionary = state.source_administration_config_is_num_state(6)
	proof["is_num_stateless_across_calls"] = third == from_int
	proof["is_num_output_is_bool"] = typeof(from_int.get("is_num")) == TYPE_BOOL
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationConfigIsNumProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
