extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.Config.isDefault() (N2617):
	# Administration.java:607-609:
	# public boolean isDefault(){
	# return Structs.eq(get(), defaultValue);
	# Frame (C8-26 SLOT-A7): VALUE-FRAME -- Structs.eq is a null-safe
	# equals; the frame supplies the current resolved value (get() applied
	# to the stored settings) and defaultValue. The frame only pins
	# scalar/String pairs of the same declared type -- GD == on Dictionaries
	# compares by value, and GD == across bool/int differs from Java
	# .equals, so those are out of frame.
	var equal: Dictionary = state.source_administration_config_is_default_state(6, 6)
	proof["is_default_true_when_equal"] = equal.get("is_default", false) == true
	var different: Dictionary = state.source_administration_config_is_default_state(7, 6)
	proof["is_default_false_when_different"] = different.get("is_default", true) == false
	var equal_str: Dictionary = state.source_administration_config_is_default_state("off", "off")
	proof["is_default_true_for_equal_strings"] = equal_str.get("is_default", false) == true
	proof["is_default_returns_one_key_envelope"] = equal.size() == 1 and equal.has("is_default")
	proof["is_default_result_has_is_default_key"] = equal.has("is_default")
	var again: Dictionary = state.source_administration_config_is_default_state(6, 6)
	proof["is_default_deterministic"] = again == equal
	var third: Dictionary = state.source_administration_config_is_default_state(6, 6)
	proof["is_default_stateless_across_calls"] = third == equal
	proof["is_default_output_is_bool"] = typeof(equal.get("is_default")) == TYPE_BOOL
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationConfigIsDefaultProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
