extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ImageAsset.getType() (N2621):
	# ImageAsset.getType() (ImageAsset.java:17-19):
	#     @Override
	#     public DataAssetType getType(){
	#         return DataAssetType.image;
	#     }
	# Zero-param constant: the asset type as
	# the enum name String (the N2493
	# ContentType precedent). The base
	# DataAsset.getType() is abstract
	# (DataAsset.java:42), so there are
	# exactly six overrides; this is one.
	var image_asset_result: Dictionary = state.source_image_asset_get_type_state()
	proof["image_asset_type_is_image"] = image_asset_result.get("type") == "DataAssetType.image"
	proof["image_asset_type_is_not_bundle"] = image_asset_result.get("type") != "DataAssetType.bundle"
	proof["image_asset_type_has_enum_prefix"] = String(image_asset_result.get("type")).begins_with("DataAssetType.")
	proof["image_asset_type_suffix_is_image"] = String(image_asset_result.get("type")).ends_with("image")
	proof["image_asset_type_is_string"] = typeof(image_asset_result.get("type")) == TYPE_STRING
	proof["image_asset_type_envelope_single_key"] = image_asset_result.size() == 1 and image_asset_result.has("type")
	proof["image_asset_type_deterministic"] = state.source_image_asset_get_type_state().get("type") == image_asset_result.get("type")
	proof["image_asset_type_is_not_empty"] = image_asset_result.get("type") != ""
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ImageAssetGetTypeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
