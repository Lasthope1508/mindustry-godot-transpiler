extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.Config.bool() (N2617):
	# Administration.java:590-592:
	# public boolean bool(){
	# return Core.settings.getBool(key, (Boolean)defaultValue);
	# Frame (C8-26 SLOT-A7): SETTINGS-FRAME -- the frame supplies whether a
	# bool is stored for key, the stored bool, and defaultValue; GD only
	# applies the stored-or-default selection. The (Boolean) cast on
	# defaultValue is assumed by the frame -- Java would ClassCastException
	# on a wrong-typed default; that is out of frame.
	var stored_true: Dictionary = state.source_administration_config_bool_state(true, true, false)
	proof["bool_returns_stored_true"] = stored_true.get("bool_value", false) == true
	var absent: Dictionary = state.source_administration_config_bool_state(false, true, false)
	proof["bool_returns_default_when_absent"] = absent.get("bool_value", true) == false
	var stored_false: Dictionary = state.source_administration_config_bool_state(true, false, true)
	proof["bool_returns_stored_false"] = stored_false.get("bool_value", true) == false
	proof["bool_returns_one_key_envelope"] = stored_true.size() == 1 and stored_true.has("bool_value")
	proof["bool_result_has_bool_value_key"] = stored_true.has("bool_value")
	var again: Dictionary = state.source_administration_config_bool_state(true, true, false)
	proof["bool_deterministic"] = again == stored_true
	var third: Dictionary = state.source_administration_config_bool_state(true, true, false)
	proof["bool_stateless_across_calls"] = third == stored_true
	proof["bool_output_is_bool"] = typeof(stored_true.get("bool_value")) == TYPE_BOOL
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationConfigBoolProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
