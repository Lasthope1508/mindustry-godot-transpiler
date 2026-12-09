extends Node

const data_asset_state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- ContentAsset.getFullPath() (N2640):
# ContentAsset.getFullPath() (ContentAsset.java:46-48):
#     public String getFullPath(){
#         return getType().folder + "/" + type.folderName + "/" + path;
# Frame: getType() was ported in N2621 (A6); the frame hands the type folder,
# the type folder name and the path already read; GD only joins them with "/".
# This is the ContentAsset override -- DataAsset.getFullPath() (N2621) has no
# folderName segment and its own GD function.

	proof['get_full_path_value'] = data_asset_state.source_content_asset_get_full_path_state("content", "maps", "serpulo.msav").get("full_path") == "content/maps/serpulo.msav"
	proof['get_full_path_is_string'] = typeof(data_asset_state.source_content_asset_get_full_path_state("content", "maps", "serpulo.msav").get("full_path")) == TYPE_STRING
	proof['get_full_path_idempotent'] = data_asset_state.source_content_asset_get_full_path_state("content", "maps", "serpulo.msav") == data_asset_state.source_content_asset_get_full_path_state("content", "maps", "serpulo.msav")
	proof['get_full_path_returns_string'] = typeof(data_asset_state.source_content_asset_get_full_path_state("content", "maps", "serpulo.msav").get("full_path")) == TYPE_STRING
	proof['get_full_path_result_has_key'] = data_asset_state.source_content_asset_get_full_path_state("content", "maps", "serpulo.msav").has("full_path")
	proof['get_full_path_result_size_one'] = data_asset_state.source_content_asset_get_full_path_state("content", "maps", "serpulo.msav").size() == 1
	proof['get_full_path_length'] = data_asset_state.source_content_asset_get_full_path_state("content", "maps", "serpulo.msav").get("full_path").length() == 25
	proof['get_full_path_slashes'] = data_asset_state.source_content_asset_get_full_path_state("content", "maps", "serpulo.msav").get("full_path").count("/") == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentAssetGetFullPathProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
