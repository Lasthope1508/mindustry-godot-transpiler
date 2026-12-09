extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- DataAsset.getFullPath() (N2621):
	# DataAsset.getFullPath() (DataAsset.java:44-46):
	#     public String getFullPath(){
	#         return getType().folder + "/" + path;
	#     }
	# The frame supplies the type folder and
	# the path already read; GD only joins
	# them with "/". ContentAsset overrides
	# getFullPath (ContentAsset.java:46-48, adds
	# type.folderName) -- that override is a
	# separate method and is NOT in this slice.
	var joined_result: Dictionary = state.source_data_asset_get_full_path_state("sprites", "hero.png")
	proof["data_asset_full_path_joins_folder_and_path"] = joined_result.get("full_path") == "sprites/hero.png"
	var empty_path_result: Dictionary = state.source_data_asset_get_full_path_state("music", "")
	proof["data_asset_full_path_empty_path"] = empty_path_result.get("full_path") == "music/"
	var empty_folder_result: Dictionary = state.source_data_asset_get_full_path_state("", "a.json")
	proof["data_asset_full_path_empty_folder"] = empty_folder_result.get("full_path") == "/a.json"
	var nested_result: Dictionary = state.source_data_asset_get_full_path_state("patches", "dir/file.json")
	proof["data_asset_full_path_nested_path"] = nested_result.get("full_path") == "patches/dir/file.json"
	proof["data_asset_full_path_is_string"] = typeof(joined_result.get("full_path")) == TYPE_STRING
	proof["data_asset_full_path_envelope_single_key"] = joined_result.size() == 1 and joined_result.has("full_path")
	proof["data_asset_full_path_uses_slash_separator"] = String(joined_result.get("full_path")).contains("/")
	proof["data_asset_full_path_deterministic"] = state.source_data_asset_get_full_path_state("sprites", "hero.png").get("full_path") == joined_result.get("full_path")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataAssetGetFullPathProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
