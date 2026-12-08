extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- LoadedMod.createSteamFolder(String) (N2620):
	# Mods.java:1385-1387:
	#     public Fi createSteamFolder(String id){
	#         return file;
	# Frame (C8-26 SLOT-A10): see the register script DEFERRED for the full frame.
	var folder: Dictionary = state.source_loaded_mod_create_steam_folder_state("mods/example.zip")
	proof["create_steam_folder_passthrough_path"] = folder.get("steam_folder", "") == "mods/example.zip"
	var plain: Dictionary = state.source_loaded_mod_create_steam_folder_state("mods/example")
	proof["create_steam_folder_folder_path"] = plain.get("steam_folder", "") == "mods/example"
	proof["create_steam_folder_returns_one_key_envelope"] = folder.size() == 1 and folder.has("steam_folder")
	proof["create_steam_folder_result_has_key"] = folder.has("steam_folder")
	var again: Dictionary = state.source_loaded_mod_create_steam_folder_state("mods/example.zip")
	proof["create_steam_folder_deterministic"] = again == folder
	proof["create_steam_folder_stateless_across_calls"] = state.source_loaded_mod_create_steam_folder_state("mods/example") == plain
	proof["create_steam_folder_distinct_inputs_distinct_outputs"] = folder.get("steam_folder") != plain.get("steam_folder")
	proof["create_steam_folder_empty_path"] = state.source_loaded_mod_create_steam_folder_state("").get("steam_folder", "sentinel") == ""
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LoadedModCreateSteamFolderProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
