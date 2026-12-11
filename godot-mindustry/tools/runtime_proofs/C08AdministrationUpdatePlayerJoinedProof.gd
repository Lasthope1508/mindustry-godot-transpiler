extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _state() -> Dictionary:
	return {"subnet_bans": [], "banned_names": [], "player_info": {}, "whitelist": [], "kicked_ips": {}, "modified": false}


func _ready() -> void:
	var proof: Dictionary = {}

	# Administration.updatePlayerJoined(String, String, String)
	# (N2696): lastName/lastIP overwritten, timesJoined counts
	# every call, names/ips append only when absent (case
	# sensitive contains(name, false)).
	var s1 := _state()
	var r1: Dictionary = state.source_administration_update_player_joined_state("uuid-1", "1.2.3.4", "Alice", s1)
	var info1: Dictionary = s1["player_info"].get("uuid-1", {})
	proof["join_new_creates_info"] = info1.get("id") == "uuid-1" and r1.get("modified") == true
	proof["join_sets_last_name_ip"] = info1.get("last_name") == "Alice" and info1.get("last_ip") == "1.2.3.4"
	proof["join_times_increment"] = r1.get("times_joined") == 1
	s1["modified"] = false
	var r2: Dictionary = state.source_administration_update_player_joined_state("uuid-1", "1.2.3.4", "Alice", s1)
	proof["join_names_dedupe"] = info1.get("names", []).size() == 1 and r2.get("times_joined") == 2
	proof["join_ips_dedupe"] = info1.get("ips", []).size() == 1
	proof["join_saves_on_create_only"] = r2.get("modified") == false and s1["modified"] == false
	state.source_administration_update_player_joined_state("uuid-1", "5.6.7.8", "alice", s1)
	proof["join_names_case_sensitive"] = info1.get("names", []).size() == 2 and info1.get("ips", []).size() == 2 and info1.get("last_name") == "alice"
	proof["join_identity_info"] = is_same(s1["player_info"].get("uuid-1"), info1) and is_same(r1.get("state"), s1)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationUpdatePlayerJoinedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
