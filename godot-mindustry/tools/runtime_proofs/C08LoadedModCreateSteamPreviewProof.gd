extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- LoadedMod.createSteamPreview(String) (N2620):
	# Mods.java:1390-1392:
	#     public Fi createSteamPreview(String id){
	#         return file.child("preview.png");
	# Frame (C8-26 SLOT-A10): see the register script DEFERRED for the full frame.
	var preview: Dictionary = state.source_loaded_mod_create_steam_preview_state("mods/example")
	proof["create_steam_preview_appends_preview_png"] = preview.get("steam_preview", "") == "mods/example/preview.png"
	var dotted: Dictionary = state.source_loaded_mod_create_steam_preview_state("mods/my-mod.v2")
	proof["create_steam_preview_dotted_path"] = dotted.get("steam_preview", "") == "mods/my-mod.v2/preview.png"
	var zipped: Dictionary = state.source_loaded_mod_create_steam_preview_state("mods/example.zip")
	proof["create_steam_preview_zip_path"] = zipped.get("steam_preview", "") == "mods/example.zip/preview.png"
	proof["create_steam_preview_returns_one_key_envelope"] = preview.size() == 1 and preview.has("steam_preview")
	proof["create_steam_preview_result_has_key"] = preview.has("steam_preview")
	var again: Dictionary = state.source_loaded_mod_create_steam_preview_state("mods/example")
	proof["create_steam_preview_deterministic"] = again == preview
	proof["create_steam_preview_stateless_across_calls"] = state.source_loaded_mod_create_steam_preview_state("mods/my-mod.v2") == dotted
	proof["create_steam_preview_distinct_inputs_distinct_outputs"] = preview.get("steam_preview") != dotted.get("steam_preview")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LoadedModCreateSteamPreviewProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
