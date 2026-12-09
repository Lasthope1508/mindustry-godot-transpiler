extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SteamAdmin.isBanned(String) (N2651):
	# net/SteamAdmin.java:
	# public static boolean isBanned(String id){
	# return data.bans.contains(id.substring("steam:".length()));

	var result: Dictionary = state.source_steam_admin_is_banned_state("steam:123", true, ["123"])
	proof["is_banned_member"] = result.get("is_banned") == true
	proof["is_banned_nonmember"] = state.source_steam_admin_is_banned_state("steam:999", true, ["123"]).get("is_banned") == false
	proof["is_banned_non_steam"] = state.source_steam_admin_is_banned_state("discord:123", true, ["123"]).get("is_banned") == false
	proof["is_banned_private_lobby"] = state.source_steam_admin_is_banned_state("steam:123", false, ["123"]).get("is_banned") == false
	proof["is_banned_one_key_envelope"] = result.size() == 1 and result.has("is_banned")
	proof["is_banned_result_is_bool"] = typeof(result.get("is_banned")) == TYPE_BOOL
	var again: Dictionary = state.source_steam_admin_is_banned_state("steam:123", true, ["123"])
	proof["is_banned_deterministic"] = again == result
	var third: Dictionary = state.source_steam_admin_is_banned_state("steam:123", true, ["123"])
	proof["is_banned_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SteamAdminIsBannedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
