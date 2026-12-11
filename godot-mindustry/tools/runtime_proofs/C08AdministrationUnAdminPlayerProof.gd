extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _state() -> Dictionary:
	return {"subnet_bans": [], "banned_names": [], "player_info": {}, "modified": false}


func _ready() -> void:
	var proof: Dictionary = {}

	# Administration.unAdminPlayer(String) (N2695): getCreateInfo runs
	# before the admin check; admin_usid is never cleared.
	var s1 := _state()
	var info1 := {"id": "uuid-1", "admin": true, "admin_usid": "usid-1"}
	s1["player_info"]["uuid-1"] = info1
	var r1: Dictionary = state.source_administration_un_admin_player_state("uuid-1", s1)
	proof["unadmin_admin_returns_true"] = r1.get("was_admin") == true and r1.get("modified") == true
	proof["unadmin_clears_admin"] = info1.get("admin") == false
	proof["unadmin_keeps_usid"] = info1.get("admin_usid") == "usid-1"
	var s2 := _state()
	var info2 := {"id": "uuid-2", "admin": false, "admin_usid": null}
	s2["player_info"]["uuid-2"] = info2
	var r2: Dictionary = state.source_administration_un_admin_player_state("uuid-2", s2)
	proof["unadmin_nonadmin_returns_false"] = r2.get("was_admin") == false
	proof["unadmin_nonadmin_no_save"] = s2["modified"] == false and r2.get("modified") == false
	var s3 := _state()
	var r3: Dictionary = state.source_administration_un_admin_player_state("uuid-3", s3)
	var info3: Dictionary = s3["player_info"].get("uuid-3", {})
	proof["unadmin_absent_creates_info"] = info3.get("id") == "uuid-3" and info3.get("admin") == false and r3.get("was_admin") == false
	proof["unadmin_absent_saves"] = s3["modified"] == true and r3.get("modified") == true
	proof["unadmin_identity_info"] = is_same(s1["player_info"].get("uuid-1"), info1) and is_same(r1.get("state"), s1)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationUnAdminPlayerProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
