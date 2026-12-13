extends Node

const state := preload("res://src/game/SourceMapState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Map.createSteamFolder(String) (N2757, core/src/mindustry/maps/Map.java)
	var file: Dictionary = {"path": "m.msav"}
	var result: Dictionary = state.source_map_create_steam_folder_state("/tmp", "42", file)
	proof["map_create_steam_folder_parent"] = result.get("parent") == "/tmp/map_42"
	proof["map_create_steam_folder_map_file"] = result.get("map_file") == "/tmp/map_42/map.msav"
	proof["map_create_steam_folder_parent_not_file"] = result.get("parent") != result.get("map_file")
	proof["map_create_steam_folder_op_name"] = result.get("ops")[0].get("op") == "copy_to"
	proof["map_create_steam_folder_destination"] = result.get("ops")[0].get("destination") == result.get("map_file")
	proof["map_create_steam_folder_source_identity"] = is_same(result.get("ops")[0].get("source"), file)
	proof["map_create_steam_folder_empty_id"] = state.source_map_create_steam_folder_state("/tmp", "", file).get("parent") == "/tmp/map_"
	proof["map_create_steam_folder_result_keys"] = result.keys() == ["parent", "map_file", "ops"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapCreateSteamFolderProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
