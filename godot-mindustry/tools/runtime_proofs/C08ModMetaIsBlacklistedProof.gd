extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ModMeta.isBlacklisted() (N2620):
	# Mods.java:1446-1448:
	#     public boolean isBlacklisted(){
	#         return blacklistedMods.contains(name) || blacklistedMods.contains(name + ":" + version);
	# Frame (C8-26 SLOT-A10): see the register script DEFERRED for the full frame.
	var via_name: Dictionary = state.source_mod_meta_is_blacklisted_state(true, false)
	proof["is_blacklisted_true_via_name"] = via_name.get("is_blacklisted", false) == true
	var via_both: Dictionary = state.source_mod_meta_is_blacklisted_state(false, true)
	proof["is_blacklisted_true_via_name_version"] = via_both.get("is_blacklisted", false) == true
	var clean: Dictionary = state.source_mod_meta_is_blacklisted_state(false, false)
	proof["is_blacklisted_false_when_neither"] = clean.get("is_blacklisted", true) == false
	proof["is_blacklisted_returns_one_key_envelope"] = via_name.size() == 1 and via_name.has("is_blacklisted")
	proof["is_blacklisted_result_has_key"] = via_name.has("is_blacklisted")
	var again: Dictionary = state.source_mod_meta_is_blacklisted_state(true, false)
	proof["is_blacklisted_deterministic"] = again == via_name
	proof["is_blacklisted_stateless_across_calls"] = state.source_mod_meta_is_blacklisted_state(false, false) == clean
	proof["is_blacklisted_distinct_inputs_distinct_outputs"] = clean.get("is_blacklisted") != via_name.get("is_blacklisted")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModMetaIsBlacklistedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
