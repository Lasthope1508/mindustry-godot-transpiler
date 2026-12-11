extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _state() -> Dictionary:
	return {"subnet_bans": [], "banned_names": [], "player_info": {}, "whitelist": [], "kicked_ips": {}, "modified": false}


func _ready() -> void:
	var proof: Dictionary = {}

	# Administration.whitelist(String) (N2696): the key is
	# adminUsid + id; a fresh info has a null adminUsid, so Java
	# string concat makes the key "null" + id.
	var s1 := _state()
	var r1: Dictionary = state.source_administration_whitelist_state("uuid-1", s1)
	proof["whitelist_new_adds_null_usid_key"] = s1["whitelist"].size() == 1 and s1["whitelist"][0] == "nulluuid-1"
	proof["whitelist_new_returns_true"] = r1.get("whitelisted") == true
	proof["whitelist_creates_info"] = s1["player_info"].has("uuid-1")
	proof["whitelist_saves_modified"] = r1.get("modified") == true and s1["modified"] == true
	s1["modified"] = false
	var r2: Dictionary = state.source_administration_whitelist_state("uuid-1", s1)
	proof["whitelist_duplicate_returns_false"] = r2.get("whitelisted") == false and r2.get("modified") == false
	proof["whitelist_duplicate_no_second_entry"] = s1["whitelist"].size() == 1
	var s2 := _state()
	s2["player_info"]["uuid-2"] = {"id": "uuid-2", "admin": true, "admin_usid": "usid-2"}
	state.source_administration_whitelist_state("uuid-2", s2)
	proof["whitelist_uses_admin_usid"] = s2["whitelist"].size() == 1 and s2["whitelist"][0] == "usid-2uuid-2"
	proof["whitelist_identity_state"] = is_same(r1.get("state"), s1) and is_same(r2.get("state"), s1)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationWhitelistProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
