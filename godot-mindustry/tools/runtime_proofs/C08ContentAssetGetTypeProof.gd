extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentAsset.getType() (N2621):
	# ContentAsset.getType() (ContentAsset.java:56-58):
	#     @Override
	#     public DataAssetType getType(){
	#         return DataAssetType.content;
	#     }
	# Zero-param constant: the asset type as
	# the enum name String (the N2493
	# ContentType precedent). The base
	# DataAsset.getType() is abstract
	# (DataAsset.java:42), so there are
	# exactly six overrides; this is one.
	var content_asset_result: Dictionary = state.source_content_asset_get_type_state()
	proof["content_asset_type_is_content"] = content_asset_result.get("type") == "DataAssetType.content"
	proof["content_asset_type_is_not_bundle"] = content_asset_result.get("type") != "DataAssetType.bundle"
	proof["content_asset_type_has_enum_prefix"] = String(content_asset_result.get("type")).begins_with("DataAssetType.")
	proof["content_asset_type_suffix_is_content"] = String(content_asset_result.get("type")).ends_with("content")
	proof["content_asset_type_is_string"] = typeof(content_asset_result.get("type")) == TYPE_STRING
	proof["content_asset_type_envelope_single_key"] = content_asset_result.size() == 1 and content_asset_result.has("type")
	proof["content_asset_type_deterministic"] = state.source_content_asset_get_type_state().get("type") == content_asset_result.get("type")
	proof["content_asset_type_is_not_empty"] = content_asset_result.get("type") != ""
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentAssetGetTypeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
