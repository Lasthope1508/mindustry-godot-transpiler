extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- LoadedMod.steamTag() (N2620):
	# Mods.java:1380-1382:
	#     public String steamTag(){
	#         return "mod";
	# Frame (C8-26 SLOT-A10): see the register script DEFERRED for the full frame.
	var tag: Dictionary = state.source_loaded_mod_steam_tag_state()
	proof["steam_tag_is_mod"] = tag.get("steam_tag", "") == "mod"
	proof["steam_tag_not_map"] = tag.get("steam_tag", "map") != "map"
	proof["steam_tag_returns_one_key_envelope"] = tag.size() == 1 and tag.has("steam_tag")
	proof["steam_tag_result_has_key"] = tag.has("steam_tag")
	var again: Dictionary = state.source_loaded_mod_steam_tag_state()
	proof["steam_tag_deterministic"] = again == tag
	proof["steam_tag_stateless_across_calls"] = state.source_loaded_mod_steam_tag_state() == tag
	proof["steam_tag_same_on_repeat"] = state.source_loaded_mod_steam_tag_state().get("steam_tag") == "mod"
	proof["steam_tag_distinct_from_other_tag"] = tag.get("steam_tag") != "map"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LoadedModSteamTagProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
