extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.Config.num() (N2617):
	# Administration.java:594-596:
	# public int num(){
	# return Core.settings.getInt(key, (Integer)defaultValue);
	# Frame (C8-26 SLOT-A7): SETTINGS-FRAME -- the frame supplies whether an
	# int is stored for key, the stored int, and defaultValue; GD only
	# applies the stored-or-default selection. The (Integer) cast on
	# defaultValue is assumed by the frame -- Java would ClassCastException
	# on a wrong-typed default; that is out of frame.
	var stored: Dictionary = state.source_administration_config_num_state(true, 42, 7)
	proof["num_returns_stored"] = stored.get("num_value", 0) == 42
	var absent: Dictionary = state.source_administration_config_num_state(false, 42, 7)
	proof["num_returns_default_when_absent"] = absent.get("num_value", 0) == 7
	var stored_zero: Dictionary = state.source_administration_config_num_state(true, 0, 7)
	proof["num_returns_stored_zero"] = stored_zero.get("num_value", 0) == 0
	proof["num_returns_one_key_envelope"] = stored.size() == 1 and stored.has("num_value")
	proof["num_result_has_num_value_key"] = stored.has("num_value")
	var again: Dictionary = state.source_administration_config_num_state(true, 42, 7)
	proof["num_deterministic"] = again == stored
	var third: Dictionary = state.source_administration_config_num_state(true, 42, 7)
	proof["num_stateless_across_calls"] = third == stored
	proof["num_output_is_int"] = typeof(stored.get("num_value")) == TYPE_INT
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationConfigNumProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
