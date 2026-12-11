extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _state() -> Dictionary:
	return {"subnet_bans": [], "banned_names": [], "player_info": {}, "modified": false}


func _ready() -> void:
	var proof: Dictionary = {}

	# Administration.save() (N2695): only modified = true, no settings
	# write (that is forceSave, Windows line).
	var s1 := _state()
	var r1: Dictionary = state.source_administration_save_state(s1)
	proof["save_sets_modified"] = s1["modified"] == true
	state.source_administration_save_state(s1)
	proof["save_idempotent"] = s1["modified"] == true
	proof["save_identity_state"] = is_same(r1.get("state"), s1)
	var s2 := _state()
	s2["subnet_bans"] = ["10.0."]
	s2["player_info"]["uuid-1"] = {"id": "uuid-1", "admin": true, "admin_usid": "u"}
	state.source_administration_save_state(s2)
	proof["save_preserves_state"] = s2["subnet_bans"] == ["10.0."] and s2["player_info"].size() == 1
	var s3 := _state()
	proof["save_from_false"] = s3["modified"] == false and state.source_administration_save_state(s3).get("modified") == true
	var s4 := _state()
	s4["modified"] = true
	proof["save_from_true"] = state.source_administration_save_state(s4).get("modified") == true and s4["modified"] == true
	proof["save_returns_modified"] = r1.get("modified") == true
	proof["save_no_other_change"] = s1["subnet_bans"].is_empty() and s1["banned_names"].is_empty() and s1["player_info"].is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationSaveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
