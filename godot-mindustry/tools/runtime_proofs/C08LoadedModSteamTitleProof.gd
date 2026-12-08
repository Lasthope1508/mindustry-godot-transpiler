extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- LoadedMod.steamTitle() (N2620):
	# Mods.java:1370-1372:
	#     public String steamTitle(){
	#         return meta.name;
	# Frame (C8-26 SLOT-A10): see the register script DEFERRED for the full frame.
	var titled: Dictionary = state.source_loaded_mod_steam_title_state("My Mod")
	proof["steam_title_passthrough_name"] = titled.get("steam_title", "") == "My Mod"
	var spaced: Dictionary = state.source_loaded_mod_steam_title_state("A B C")
	proof["steam_title_preserves_spaces"] = spaced.get("steam_title", "") == "A B C"
	var empty: Dictionary = state.source_loaded_mod_steam_title_state("")
	proof["steam_title_passthrough_empty"] = empty.get("steam_title", "sentinel") == ""
	proof["steam_title_returns_one_key_envelope"] = titled.size() == 1 and titled.has("steam_title")
	proof["steam_title_result_has_key"] = titled.has("steam_title")
	var again: Dictionary = state.source_loaded_mod_steam_title_state("My Mod")
	proof["steam_title_deterministic"] = again == titled
	proof["steam_title_stateless_across_calls"] = state.source_loaded_mod_steam_title_state("") == empty
	proof["steam_title_distinct_inputs_distinct_outputs"] = titled.get("steam_title") != empty.get("steam_title")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LoadedModSteamTitleProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
