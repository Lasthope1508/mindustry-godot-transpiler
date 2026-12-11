extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _state() -> Dictionary:
	return {"subnet_bans": [], "banned_names": [], "player_info": {}, "modified": false}


func _ready() -> void:
	var proof: Dictionary = {}

	# Administration.adminPlayer(String, String) (N2695): getCreateInfo
	# creates+saves an absent id; wasAdmin read before overwrite.
	var s1 := _state()
	var r1: Dictionary = state.source_administration_admin_player_state("uuid-1", "usid-1", s1)
	var info1: Dictionary = s1["player_info"].get("uuid-1", {})
	proof["admin_new_creates_info"] = info1.get("id") == "uuid-1" and info1.get("admin") == true
	proof["admin_new_was_false"] = r1.get("was_admin") == false
	proof["admin_sets_usid"] = info1.get("admin_usid") == "usid-1"
	var r2: Dictionary = state.source_administration_admin_player_state("uuid-1", "usid-2", s1)
	proof["admin_existing_was_true"] = r2.get("was_admin") == true
	proof["admin_existing_updates_usid"] = info1.get("admin_usid") == "usid-2" and info1.get("admin") == true
	proof["admin_saves_modified"] = r1.get("modified") == true and s1["modified"] == true
	proof["admin_identity_info"] = is_same(s1["player_info"].get("uuid-1"), info1) and is_same(r1.get("state"), s1)
	var s2 := _state()
	var kept := {"id": "uuid-9", "admin": false, "admin_usid": null, "times_kicked": 3}
	s2["player_info"]["uuid-9"] = kept
	state.source_administration_admin_player_state("uuid-9", "usid-9", s2)
	proof["admin_preserves_other_fields"] = kept.get("times_kicked") == 3 and kept.get("admin") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationAdminPlayerProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
