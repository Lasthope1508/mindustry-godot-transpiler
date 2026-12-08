extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- LoadedMod.steamDescription() (N2620):
	# Mods.java:1375-1377:
	#     public String steamDescription(){
	#         return meta.description;
	# Frame (C8-26 SLOT-A10): see the register script DEFERRED for the full frame.
	var described: Dictionary = state.source_loaded_mod_steam_description_state("A test mod.")
	proof["steam_description_passthrough_text"] = described.get("steam_description", "") == "A test mod."
	var missing: Dictionary = state.source_loaded_mod_steam_description_state(null)
	proof["steam_description_null_stays_null"] = missing.get("steam_description", "sentinel") == null
	var empty: Dictionary = state.source_loaded_mod_steam_description_state("")
	proof["steam_description_passthrough_empty"] = empty.get("steam_description", "sentinel") == ""
	proof["steam_description_returns_one_key_envelope"] = described.size() == 1 and described.has("steam_description")
	proof["steam_description_result_has_key"] = described.has("steam_description")
	var again: Dictionary = state.source_loaded_mod_steam_description_state("A test mod.")
	proof["steam_description_deterministic"] = again == described
	proof["steam_description_stateless_across_calls"] = state.source_loaded_mod_steam_description_state(null) == missing
	proof["steam_description_distinct_inputs_distinct_outputs"] = described.get("steam_description") != missing.get("steam_description")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LoadedModSteamDescriptionProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
