extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.isWhitelistEnabled() (N2616):
	# Administration.java:355-357:
	# public boolean isWhitelistEnabled(){
	# return Config.whitelist.bool();
	# Frame (C8-26 SLOT-A6): Config.bool() is a settings read; the frame supplies the already-resolved bool directly -- this slice does NOT wait for the A7 Config port.
	var result: Dictionary = state.source_administration_is_whitelist_enabled_state(true)
	proof["whitelist_enabled_true_case"] = result.get("is_whitelist_enabled", false) == true
	var absent: Dictionary = state.source_administration_is_whitelist_enabled_state(false)
	proof["whitelist_enabled_false_case"] = absent.get("is_whitelist_enabled", true) == false
	proof["whitelist_enabled_returns_one_key_envelope"] = result.size() == 1 and result.has("is_whitelist_enabled")
	proof["whitelist_enabled_result_has_is_whitelist_enabled_key"] = result.has("is_whitelist_enabled")
	var again: Dictionary = state.source_administration_is_whitelist_enabled_state(true)
	proof["whitelist_enabled_deterministic"] = again == result
	var third: Dictionary = state.source_administration_is_whitelist_enabled_state(true)
	proof["whitelist_enabled_stateless_across_calls"] = third == result
	proof["whitelist_enabled_output_is_bool"] = typeof(result.get("is_whitelist_enabled")) == TYPE_BOOL
	proof["whitelist_enabled_envelope_keys_exact"] = result.keys() == ["is_whitelist_enabled"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationIsWhitelistEnabledProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
