extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.isIPBanned(String) (N2616):
	# Administration.java:381-383:
	# public boolean isIPBanned(String ip){
	# return bannedIPs.contains(ip, false) || (findByIP(ip) != null && findByIP(ip).banned) || (steam && ip.startsWith("steam") && SteamAdmin.isBanned(ip));
	# Frame (C8-26 SLOT-A6): five bools precomputed -- bannedIPs.contains(ip, false), findByIP(ip) != null, findByIP(ip).banned, the steam branch guard (steam && ip.startsWith("steam")), and SteamAdmin.isBanned(ip). SteamAdmin is NOT modeled.
	var via_list: Dictionary = state.source_administration_is_ip_banned_state(true, false, false, false, false)
	proof["ip_banned_via_banned_ips"] = via_list.get("is_ip_banned", false) == true
	var via_found: Dictionary = state.source_administration_is_ip_banned_state(false, true, true, false, false)
	proof["ip_banned_via_found_banned"] = via_found.get("is_ip_banned", false) == true
	var via_steam: Dictionary = state.source_administration_is_ip_banned_state(false, false, false, true, true)
	proof["ip_banned_via_steam"] = via_steam.get("is_ip_banned", false) == true
	var none: Dictionary = state.source_administration_is_ip_banned_state(false, false, false, false, false)
	proof["ip_banned_false_when_none"] = none.get("is_ip_banned", true) == false
	proof["ip_banned_returns_one_key_envelope"] = via_list.size() == 1 and via_list.has("is_ip_banned")
	proof["ip_banned_result_has_is_ip_banned_key"] = via_list.has("is_ip_banned")
	var again: Dictionary = state.source_administration_is_ip_banned_state(true, false, false, false, false)
	proof["ip_banned_deterministic"] = again == via_list
	var third: Dictionary = state.source_administration_is_ip_banned_state(true, false, false, false, false)
	proof["ip_banned_stateless_across_calls"] = third == via_list
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationIsIPBannedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
