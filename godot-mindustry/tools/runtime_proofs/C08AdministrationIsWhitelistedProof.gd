extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.isWhitelisted(String, String) (N2616):
	# Administration.java:359-361:
	# public boolean isWhitelisted(String id, String usid){
	# return !isWhitelistEnabled() || whitelist.contains(usid + id);
	# Frame (C8-26 SLOT-A6): the whitelist.contains key is usid + id (usid FIRST) and its result is precomputed as whitelist_contains; isWhitelistEnabled() is precomputed as whitelist_enabled.
	var disabled: Dictionary = state.source_administration_is_whitelisted_state(false, false)
	proof["whitelisted_when_disabled"] = disabled.get("is_whitelisted", false) == true
	var contained: Dictionary = state.source_administration_is_whitelisted_state(true, true)
	proof["whitelisted_when_contains"] = contained.get("is_whitelisted", false) == true
	var absent: Dictionary = state.source_administration_is_whitelisted_state(true, false)
	proof["whitelisted_false_when_enabled_and_absent"] = absent.get("is_whitelisted", true) == false
	proof["whitelisted_returns_one_key_envelope"] = contained.size() == 1 and contained.has("is_whitelisted")
	proof["whitelisted_result_has_is_whitelisted_key"] = contained.has("is_whitelisted")
	var again: Dictionary = state.source_administration_is_whitelisted_state(true, true)
	proof["whitelisted_deterministic"] = again == contained
	var third: Dictionary = state.source_administration_is_whitelisted_state(true, true)
	proof["whitelisted_stateless_across_calls"] = third == contained
	proof["whitelisted_output_is_bool"] = typeof(contained.get("is_whitelisted")) == TYPE_BOOL
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationIsWhitelistedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
