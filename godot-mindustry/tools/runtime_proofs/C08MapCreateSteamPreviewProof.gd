extends Node

const state := preload("res://src/game/SourceMapState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Map.createSteamPreview(String) (N2757, core/src/mindustry/maps/Map.java)
	var parent_leg: Dictionary = state.source_map_create_steam_preview_state("/prev", true, true, true, "folder", "mapname")
	proof["map_create_steam_preview_parent_leg"] = parent_leg.get("preview") == "/prev/folder_v2.png"
	proof["map_create_steam_preview_missing_parent_leg"] = state.source_map_create_steam_preview_state("/prev", true, false, true, "folder", "mapname").get("preview") == "/prev/mapname_v2.png"
	proof["map_create_steam_preview_non_png_leg"] = state.source_map_create_steam_preview_state("/prev", true, true, false, "folder", "mapname").get("preview") == "/prev/mapname_v2.png"
	proof["map_create_steam_preview_non_workshop_leg"] = state.source_map_create_steam_preview_state("/prev", false, true, true, "folder", "mapname").get("preview") == "/prev/mapname_v2.png"
	proof["map_create_steam_preview_parent_flag"] = parent_leg.get("parent_name_used") == true
	proof["map_create_steam_preview_fallback_flag"] = state.source_map_create_steam_preview_state("/prev", true, false, false, "folder", "mapname").get("parent_name_used") == false
	proof["map_create_steam_preview_suffix"] = parent_leg.get("preview").ends_with("_v2.png")
	proof["map_create_steam_preview_sibling_delegate"] = parent_leg.get("preview") == state.source_map_preview_file_state("/prev", true, "folder", "mapname").get("preview_file")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapCreateSteamPreviewProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
