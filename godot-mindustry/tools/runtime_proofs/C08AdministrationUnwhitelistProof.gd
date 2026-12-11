extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _state() -> Dictionary:
	return {"subnet_bans": [], "banned_names": [], "player_info": {}, "whitelist": [], "kicked_ips": {}, "modified": false}


func _ready() -> void:
	var proof: Dictionary = {}

	# Administration.unwhitelist(String) (N2696): ordered
	# Seq.remove deletes only the first equals match; an absent
	# id is still created and saved by getCreateInfo yet the
	# call returns false.
	var s1 := _state()
	s1["player_info"]["uuid-1"] = {"id": "uuid-1", "admin": true, "admin_usid": "usid-1"}
	s1["whitelist"] = ["usid-1uuid-1", "other", "usid-1uuid-1"]
	var r1: Dictionary = state.source_administration_unwhitelist_state("uuid-1", s1)
	proof["unwhitelist_present_returns_true"] = r1.get("unwhitelisted") == true and r1.get("modified") == true
	proof["unwhitelist_only_first_match_removed"] = s1["whitelist"].size() == 2 and s1["whitelist"][0] == "other" and s1["whitelist"][1] == "usid-1uuid-1"
	proof["unwhitelist_uses_admin_usid"] = not s1["whitelist"].has("nulluuid-1")
	var s2 := _state()
	s2["player_info"]["uuid-2"] = {"id": "uuid-2", "admin": false, "admin_usid": "usid-2"}
	s2["whitelist"] = ["someone-else"]
	var r2: Dictionary = state.source_administration_unwhitelist_state("uuid-2", s2)
	proof["unwhitelist_absent_returns_false"] = r2.get("unwhitelisted") == false and s2["whitelist"].size() == 1
	proof["unwhitelist_absent_no_save"] = r2.get("modified") == false and s2["modified"] == false
	var s3 := _state()
	var r3: Dictionary = state.source_administration_unwhitelist_state("uuid-3", s3)
	proof["unwhitelist_new_id_creates_and_saves"] = r3.get("unwhitelisted") == false and s3["player_info"].has("uuid-3") and r3.get("modified") == true
	proof["unwhitelist_present_removes"] = s1["whitelist"].size() == 2
	proof["unwhitelist_identity_state"] = is_same(r1.get("state"), s1) and is_same(r3.get("state"), s3)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationUnwhitelistProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
