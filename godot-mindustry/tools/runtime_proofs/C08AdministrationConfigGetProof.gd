extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.Config.get() (N2617):
	# Administration.java:586-588:
	# public Object get(){
	# return Core.settings.get(key, defaultValue);
	# Frame (C8-26 SLOT-A7): SETTINGS-FRAME -- the frame supplies whether a
	# value is stored for key, the stored value, and defaultValue; GD only
	# applies the stored-or-default selection. The key itself never crosses
	# the frame.
	var stored: Dictionary = state.source_administration_config_get_state(true, 42, 7)
	proof["get_returns_stored_when_present"] = stored.get("value", 0) == 42
	var absent: Dictionary = state.source_administration_config_get_state(false, 42, 7)
	proof["get_returns_default_when_absent"] = absent.get("value", 0) == 7
	var absent_str: Dictionary = state.source_administration_config_get_state(false, "x", "off")
	proof["get_returns_string_default_when_absent"] = absent_str.get("value", "") == "off"
	proof["get_returns_one_key_envelope"] = stored.size() == 1 and stored.has("value")
	proof["get_result_has_value_key"] = stored.has("value")
	var again: Dictionary = state.source_administration_config_get_state(true, 42, 7)
	proof["get_deterministic"] = again == stored
	var third: Dictionary = state.source_administration_config_get_state(true, 42, 7)
	proof["get_stateless_across_calls"] = third == stored
	proof["get_output_is_int"] = typeof(stored.get("value")) == TYPE_INT
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationConfigGetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
