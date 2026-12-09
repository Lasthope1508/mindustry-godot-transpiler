extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.isDosBlacklisted(String) (N2616):
	# Administration.java:103-105:
	# public synchronized boolean isDosBlacklisted(String address){
	# return dosBlacklist.contains(address);
	# Frame (C8-26 SLOT-A6): the ObjectSet contains check is precomputed by the frame as dos_blacklisted; the GD function only wraps it in the result envelope.
	var result: Dictionary = state.source_administration_is_dos_blacklisted_state(true)
	proof["dos_blacklisted_true_when_contained"] = result.get("is_dos_blacklisted", false) == true
	var absent: Dictionary = state.source_administration_is_dos_blacklisted_state(false)
	proof["dos_blacklisted_false_when_absent"] = absent.get("is_dos_blacklisted", true) == false
	proof["dos_blacklisted_returns_one_key_envelope"] = result.size() == 1 and result.has("is_dos_blacklisted")
	proof["dos_blacklisted_result_has_is_dos_blacklisted_key"] = result.has("is_dos_blacklisted")
	var again: Dictionary = state.source_administration_is_dos_blacklisted_state(true)
	proof["dos_blacklisted_deterministic"] = again == result
	var third: Dictionary = state.source_administration_is_dos_blacklisted_state(true)
	proof["dos_blacklisted_stateless_across_calls"] = third == result
	proof["dos_blacklisted_output_is_bool"] = typeof(result.get("is_dos_blacklisted")) == TYPE_BOOL
	proof["dos_blacklisted_envelope_keys_exact"] = result.keys() == ["is_dos_blacklisted"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationIsDosBlacklistedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
