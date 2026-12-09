extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- LoadedMod.getSteamID() (N2620):
	# Mods.java:1355-1357:
	#     public String getSteamID(){
	#         return Core.settings.getString(name + "-steamid", null);
	# Frame (C8-26 SLOT-A10): see the register script DEFERRED for the full frame.
	var stored: Dictionary = state.source_loaded_mod_get_steam_id_state(true, "123456")
	proof["get_steam_id_uses_stored_when_present"] = stored.get("steam_id", "") == "123456"
	var absent: Dictionary = state.source_loaded_mod_get_steam_id_state(false, "123456")
	proof["get_steam_id_null_when_absent"] = absent.get("steam_id", "sentinel") == null
	var stored_null: Dictionary = state.source_loaded_mod_get_steam_id_state(true, null)
	proof["get_steam_id_null_stored_stays_null"] = stored_null.get("steam_id", "sentinel") == null
	proof["get_steam_id_returns_one_key_envelope"] = stored.size() == 1 and stored.has("steam_id")
	proof["get_steam_id_result_has_steam_id_key"] = stored.has("steam_id")
	var again: Dictionary = state.source_loaded_mod_get_steam_id_state(true, "123456")
	proof["get_steam_id_deterministic"] = again == stored
	proof["get_steam_id_stateless_across_calls"] = state.source_loaded_mod_get_steam_id_state(false, "123456") == absent
	proof["get_steam_id_distinct_inputs_distinct_outputs"] = stored.get("steam_id") != absent.get("steam_id")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LoadedModGetSteamIDProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
