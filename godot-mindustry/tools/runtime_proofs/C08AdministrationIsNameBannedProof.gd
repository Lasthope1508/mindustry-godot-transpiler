extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.isNameBanned(String) (N2616):
	# Administration.java:389-391:
	# public boolean isNameBanned(String name){
	# return bannedNames.size > 0 && bannedNames.contains(p -> p.matcher(name).find());
	# Frame (C8-26 SLOT-A6): the regex match is NOT modeled -- the frame supplies only the bannedNames size and whether any pattern matches the name.
	var matched: Dictionary = state.source_administration_is_name_banned_state(2, true)
	proof["name_banned_when_pattern_matches"] = matched.get("is_name_banned", false) == true
	var empty: Dictionary = state.source_administration_is_name_banned_state(0, false)
	proof["name_banned_false_when_empty"] = empty.get("is_name_banned", true) == false
	var nomatch: Dictionary = state.source_administration_is_name_banned_state(3, false)
	proof["name_banned_false_when_no_match"] = nomatch.get("is_name_banned", true) == false
	proof["name_banned_returns_one_key_envelope"] = matched.size() == 1 and matched.has("is_name_banned")
	proof["name_banned_result_has_is_name_banned_key"] = matched.has("is_name_banned")
	var again: Dictionary = state.source_administration_is_name_banned_state(2, true)
	proof["name_banned_deterministic"] = again == matched
	var third: Dictionary = state.source_administration_is_name_banned_state(2, true)
	proof["name_banned_stateless_across_calls"] = third == matched
	proof["name_banned_output_is_bool"] = typeof(matched.get("is_name_banned")) == TYPE_BOOL
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationIsNameBannedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
