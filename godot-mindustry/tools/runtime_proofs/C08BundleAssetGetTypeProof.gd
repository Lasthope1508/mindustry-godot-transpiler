extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- BundleAsset.getType() (N2621):
	# BundleAsset.getType() (BundleAsset.java:31-33):
	#     @Override
	#     public DataAssetType getType(){
	#         return DataAssetType.bundle;
	#     }
	# Zero-param constant: the asset type as
	# the enum name String (the N2493
	# ContentType precedent). The base
	# DataAsset.getType() is abstract
	# (DataAsset.java:42), so there are
	# exactly six overrides; this is one.
	var bundle_asset_result: Dictionary = state.source_bundle_asset_get_type_state()
	proof["bundle_asset_type_is_bundle"] = bundle_asset_result.get("type") == "DataAssetType.bundle"
	proof["bundle_asset_type_is_not_content"] = bundle_asset_result.get("type") != "DataAssetType.content"
	proof["bundle_asset_type_has_enum_prefix"] = String(bundle_asset_result.get("type")).begins_with("DataAssetType.")
	proof["bundle_asset_type_suffix_is_bundle"] = String(bundle_asset_result.get("type")).ends_with("bundle")
	proof["bundle_asset_type_is_string"] = typeof(bundle_asset_result.get("type")) == TYPE_STRING
	proof["bundle_asset_type_envelope_single_key"] = bundle_asset_result.size() == 1 and bundle_asset_result.has("type")
	proof["bundle_asset_type_deterministic"] = state.source_bundle_asset_get_type_state().get("type") == bundle_asset_result.get("type")
	proof["bundle_asset_type_is_not_empty"] = bundle_asset_result.get("type") != ""
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BundleAssetGetTypeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
