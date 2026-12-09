extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.Config.string() (N2617):
	# Administration.java:598-600:
	# public String string(){
	# return Core.settings.getString(key, (String)defaultValue);
	# Frame (C8-26 SLOT-A7): SETTINGS-FRAME -- the frame supplies whether a
	# String is stored for key, the stored String, and defaultValue; GD only
	# applies the stored-or-default selection. The (String) cast on
	# defaultValue is assumed by the frame -- Java would ClassCastException
	# on a wrong-typed default; that is out of frame.
	var stored: Dictionary = state.source_administration_config_string_state(true, "custom", "off")
	proof["string_returns_stored"] = stored.get("string_value", "") == "custom"
	var absent: Dictionary = state.source_administration_config_string_state(false, "custom", "off")
	proof["string_returns_default_when_absent"] = absent.get("string_value", "") == "off"
	var stored_empty: Dictionary = state.source_administration_config_string_state(true, "", "off")
	proof["string_returns_empty_stored"] = stored_empty.get("string_value", "x") == ""
	proof["string_returns_one_key_envelope"] = stored.size() == 1 and stored.has("string_value")
	proof["string_result_has_string_value_key"] = stored.has("string_value")
	var again: Dictionary = state.source_administration_config_string_state(true, "custom", "off")
	proof["string_deterministic"] = again == stored
	var third: Dictionary = state.source_administration_config_string_state(true, "custom", "off")
	proof["string_stateless_across_calls"] = third == stored
	proof["string_output_is_string"] = typeof(stored.get("string_value")) == TYPE_STRING
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationConfigStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
