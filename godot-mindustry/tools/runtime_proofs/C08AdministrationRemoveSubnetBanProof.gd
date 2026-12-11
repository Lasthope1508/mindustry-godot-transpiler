extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _state() -> Dictionary:
	return {"subnet_bans": [], "banned_names": [], "player_info": {}, "modified": false}


func _ready() -> void:
	var proof: Dictionary = {}

	# Administration.removeSubnetBan(String) (N2695): ordered Seq.remove
	# deletes the first equals match and shifts; save() always runs.
	var s1 := _state()
	s1["subnet_bans"] = ["10.0.", "192.168.", "172.16."]
	var r1: Dictionary = state.source_administration_remove_subnet_ban_state("192.168.", s1)
	proof["remove_first_match_shifts"] = s1["subnet_bans"] == ["10.0.", "172.16."]
	var s2 := _state()
	s2["subnet_bans"] = ["10.0."]
	state.source_administration_remove_subnet_ban_state("9.9.", s2)
	proof["remove_absent_still_saves"] = s2["subnet_bans"] == ["10.0."] and s2["modified"] == true
	var s3 := _state()
	s3["subnet_bans"] = ["10.0.", "10.0.", "172.16."]
	state.source_administration_remove_subnet_ban_state("10.0.", s3)
	proof["remove_duplicate_one_left"] = s3["subnet_bans"] == ["10.0.", "172.16."]
	var s4 := _state()
	s4["subnet_bans"] = ["10.0.", null, "172.16."]
	state.source_administration_remove_subnet_ban_state(null, s4)
	proof["remove_null_entry"] = s4["subnet_bans"] == ["10.0.", "172.16."]
	proof["remove_identity_state"] = is_same(r1.get("state"), s1)
	var s5 := _state()
	state.source_administration_remove_subnet_ban_state("10.0.", s5)
	proof["remove_empty_saves"] = s5["subnet_bans"].is_empty() and s5["modified"] == true
	var s6 := _state()
	s6["subnet_bans"] = ["a", "b", "c", "d"]
	state.source_administration_remove_subnet_ban_state("b", s6)
	proof["remove_order_preserved"] = s6["subnet_bans"] == ["a", "c", "d"]
	proof["remove_modified_flag"] = r1.get("modified") == true and s1["modified"] == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationRemoveSubnetBanProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
