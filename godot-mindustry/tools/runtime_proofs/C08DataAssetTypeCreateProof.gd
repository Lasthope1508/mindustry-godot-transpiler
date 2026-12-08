extends Node

const asset_state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- DataAssetType.create() (N2631):
# DataAssetType.create() (core/src/mindustry/mod/data/DataAssetType.java):
#     public DataAsset create(){
#         return constructor.get();
# Factory through the supplier registered per enum constant (DataAssetType.java:8-13); the frame hands the kind name and GD returns the asset dict for that kind.

	proof["data_asset_type_create_content"] = asset_state.source_data_asset_type_create_state("content").get("asset") == {"type": "content"}
	proof["data_asset_type_create_patch"] = asset_state.source_data_asset_type_create_state("patch").get("asset") == {"type": "patch"}
	proof["data_asset_type_create_image"] = asset_state.source_data_asset_type_create_state("image").get("asset") == {"type": "image"}
	proof["data_asset_type_create_asset_is_dictionary"] = typeof(asset_state.source_data_asset_type_create_state("sound").get("asset")) == TYPE_DICTIONARY
	proof["data_asset_type_create_asset_has_type"] = asset_state.source_data_asset_type_create_state("music").get("asset").has("type")
	var result: Dictionary = asset_state.source_data_asset_type_create_state("content")
	proof["data_asset_type_create_returns_dictionary"] = typeof(result.get("asset")) == TYPE_DICTIONARY
	proof["data_asset_type_create_result_has_key"] = result.has("asset")
	proof["data_asset_type_create_result_size_one"] = result.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataAssetTypeCreateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
