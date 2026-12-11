extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _state() -> Dictionary:
	return {"subnet_bans": [], "banned_names": [], "player_info": {}, "whitelist": [], "kicked_ips": {}, "modified": false}


func _ready() -> void:
	var proof: Dictionary = {}

	# Administration.getInfo(String) (N2696): plain delegation
	# to getCreateInfo -- an absent id is created, put and
	# saved; an existing id returns the same info untouched.
	var s1 := _state()
	var r1: Dictionary = state.source_administration_get_info_state("uuid-1", s1)
	var info1: Dictionary = r1.get("info", {})
	proof["get_info_new_creates"] = info1.get("id") == "uuid-1" and s1["player_info"].has("uuid-1")
	proof["get_info_new_saves"] = r1.get("modified") == true and s1["modified"] == true
	proof["get_info_defaults_admin_false"] = info1.get("admin") == false
	proof["get_info_defaults_usid_null"] = info1.has("admin_usid") and info1.get("admin_usid") == null
	s1["modified"] = false
	info1["times_kicked"] = 7
	var r2: Dictionary = state.source_administration_get_info_state("uuid-1", s1)
	proof["get_info_existing_same_object"] = is_same(r2.get("info"), info1)
	proof["get_info_existing_no_save"] = r2.get("modified") == false and s1["modified"] == false
	proof["get_info_preserves_fields"] = r2.get("info", {}).get("times_kicked") == 7
	proof["get_info_identity_state"] = is_same(r1.get("state"), s1) and is_same(s1["player_info"].get("uuid-1"), info1)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationGetInfoProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
