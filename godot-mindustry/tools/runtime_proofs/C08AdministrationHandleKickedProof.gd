extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _state() -> Dictionary:
	return {"subnet_bans": [], "banned_names": [], "player_info": {}, "whitelist": [], "kicked_ips": {}, "modified": false}


func _ready() -> void:
	var proof: Dictionary = {}

	# Administration.handleKicked(String, String, long) (N2696):
	# kickedIPs and lastKicked both take max(until, stored); the
	# absent info is created and saved by getInfo/getCreateInfo.
	var s1 := _state()
	var r1: Dictionary = state.source_administration_handle_kicked_state("uuid-1", "1.2.3.4", 60000, 1000000, s1)
	proof["kick_new_ip_until"] = s1["kicked_ips"].get("1.2.3.4") == 1060000
	proof["kick_creates_info_saves"] = s1["player_info"].has("uuid-1") and r1.get("modified") == true
	proof["kick_times_increment"] = r1.get("times_kicked") == 1
	var r2: Dictionary = state.source_administration_handle_kicked_state("uuid-1", "1.2.3.4", 1000, 1005000, s1)
	proof["kick_existing_ip_keeps_max"] = s1["kicked_ips"].get("1.2.3.4") == 1060000
	proof["kick_last_kicked_max"] = r2.get("last_kicked") == 1060000 and r2.get("times_kicked") == 2
	var s2 := _state()
	s2["player_info"]["uuid-2"] = {"id": "uuid-2", "admin": false, "admin_usid": null, "times_kicked": 5, "last_kicked": 2000000}
	s2["kicked_ips"]["9.9.9.9"] = 3000000
	var r3: Dictionary = state.source_administration_handle_kicked_state("uuid-2", "5.6.7.8", 1000, 1000000, s2)
	proof["kick_existing_info_no_save"] = r3.get("modified") == false and s2["modified"] == false
	proof["kick_preserves_other_ip"] = s2["kicked_ips"].get("9.9.9.9") == 3000000 and s2["kicked_ips"].get("5.6.7.8") == 1001000
	proof["kick_identity_state"] = is_same(r1.get("state"), s1) and is_same(r3.get("state"), s2)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationHandleKickedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
