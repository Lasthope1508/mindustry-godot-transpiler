extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SteamAdmin.isAdmin(String) (N2651):
	# net/SteamAdmin.java:
	# public static boolean isAdmin(String id){
	# return data.admins.contains(id.substring("steam:".length()));

	var result: Dictionary = state.source_steam_admin_is_admin_state("steam:123", ["123"])
	proof["is_admin_member"] = result.get("is_admin") == true
	proof["is_admin_nonmember"] = state.source_steam_admin_is_admin_state("steam:999", ["123"]).get("is_admin") == false
	proof["is_admin_non_steam"] = state.source_steam_admin_is_admin_state("discord:123", ["123"]).get("is_admin") == false
	proof["is_admin_prefix_only"] = state.source_steam_admin_is_admin_state("steam:", [""]).get("is_admin") == true
	proof["is_admin_one_key_envelope"] = result.size() == 1 and result.has("is_admin")
	proof["is_admin_result_is_bool"] = typeof(result.get("is_admin")) == TYPE_BOOL
	var again: Dictionary = state.source_steam_admin_is_admin_state("steam:123", ["123"])
	proof["is_admin_deterministic"] = again == result
	var third: Dictionary = state.source_steam_admin_is_admin_state("steam:123", ["123"])
	proof["is_admin_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SteamAdminIsAdminProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
