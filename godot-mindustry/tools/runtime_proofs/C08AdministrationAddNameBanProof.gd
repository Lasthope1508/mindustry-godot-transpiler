extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _state() -> Dictionary:
	return {"subnet_bans": [], "banned_names": [], "player_info": {}, "modified": false}


func _ready() -> void:
	var proof: Dictionary = {}

	# Administration.addNameBan(String) (N2695): Pattern.compile with
	# CASE_INSENSITIVE (flag 2); compile failure throws before add/save.
	var s1 := _state()
	var r1: Dictionary = state.source_administration_add_name_ban_state("griefer.*", "", s1)
	proof["add_pattern_flags"] = s1["banned_names"].size() == 1 and s1["banned_names"][0].get("pattern") == "griefer.*" and s1["banned_names"][0].get("flags") == 2 and r1.get("error") == ""
	state.source_administration_add_name_ban_state("spam+", "", s1)
	proof["add_appends_order"] = s1["banned_names"].size() == 2 and s1["banned_names"][1].get("pattern") == "spam+"
	var s2 := _state()
	var r2: Dictionary = state.source_administration_add_name_ban_state("[unclosed", "Unclosed character class", s2)
	proof["add_error_no_append"] = s2["banned_names"].is_empty() and r2.get("error") == "Unclosed character class"
	proof["add_error_no_save"] = s2["modified"] == false and r2.get("modified") == false
	proof["add_saves_modified"] = r1.get("modified") == true and s1["modified"] == true
	proof["add_identity_state"] = is_same(r1.get("state"), s1) and is_same(r2.get("state"), s2)
	state.source_administration_add_name_ban_state("griefer.*", "", s1)
	proof["add_duplicate_allowed"] = s1["banned_names"].size() == 3
	var s3 := _state()
	state.source_administration_add_name_ban_state("", "", s3)
	proof["add_empty_regex"] = s3["banned_names"].size() == 1 and s3["banned_names"][0].get("pattern") == ""

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationAddNameBanProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
