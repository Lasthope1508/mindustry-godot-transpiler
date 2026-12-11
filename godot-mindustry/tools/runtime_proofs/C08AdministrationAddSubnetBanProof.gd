extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _state() -> Dictionary:
	return {"subnet_bans": [], "banned_names": [], "player_info": {}, "modified": false}


func _ready() -> void:
	var proof: Dictionary = {}

	# Administration.addSubnetBan(String) (N2695): Seq.add appends
	# unconditionally; save() sets modified.
	var s1 := _state()
	var r1: Dictionary = state.source_administration_add_subnet_ban_state("192.168.", s1)
	proof["add_appends"] = s1["subnet_bans"] == ["192.168."]
	state.source_administration_add_subnet_ban_state("192.168.", s1)
	proof["add_duplicate_allowed"] = s1["subnet_bans"] == ["192.168.", "192.168."]
	var s2 := _state()
	state.source_administration_add_subnet_ban_state(null, s2)
	proof["add_null_allowed"] = s2["subnet_bans"].size() == 1 and s2["subnet_bans"][0] == null
	proof["add_identity_state"] = is_same(r1.get("state"), s1)
	proof["add_saves_modified"] = r1.get("modified") == true and s1["modified"] == true
	var s3 := _state()
	s3["subnet_bans"] = ["10.0."]
	state.source_administration_add_subnet_ban_state("172.16.", s3)
	proof["add_preserves_existing"] = s3["subnet_bans"] == ["10.0.", "172.16."]
	var s4 := _state()
	state.source_administration_add_subnet_ban_state("", s4)
	proof["add_empty_string"] = s4["subnet_bans"] == [""]
	var s5 := _state()
	state.source_administration_add_subnet_ban_state("b", s5)
	state.source_administration_add_subnet_ban_state("a", s5)
	proof["add_order"] = s5["subnet_bans"] == ["b", "a"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationAddSubnetBanProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
