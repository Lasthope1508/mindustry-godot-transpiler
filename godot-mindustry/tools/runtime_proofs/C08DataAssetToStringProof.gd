extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- DataAsset.toString() (N2621):
	# DataAsset.toString() (DataAsset.java:118-120):
	#     @Override
	#     public String toString(){
	#         return getClass().getSimpleName() + "{" + path + "}";
	#     }
	# The frame supplies the effective class
	# simple name and the path already read;
	# GD only formats them. PatchAsset
	# overrides toString (PatchAsset.java:71-74,
	# returns the patch JSON) -- that override
	# is a separate method and is NOT in this
	# slice. class_name is a GDScript keyword,
	# so the input is class_name_value (the
	# N2613 precedent).
	var bundle_string_result: Dictionary = state.source_data_asset_to_string_state("BundleAsset", "en.properties")
	proof["data_asset_to_string_formats_class_and_path"] = bundle_string_result.get("to_string") == "BundleAsset{en.properties}"
	var empty_string_result: Dictionary = state.source_data_asset_to_string_state("ImageAsset", "")
	proof["data_asset_to_string_empty_path"] = empty_string_result.get("to_string") == "ImageAsset{}"
	proof["data_asset_to_string_uses_braces"] = String(bundle_string_result.get("to_string")).contains("{") and String(bundle_string_result.get("to_string")).contains("}")
	proof["data_asset_to_string_class_first"] = String(bundle_string_result.get("to_string")).begins_with("BundleAsset")
	proof["data_asset_to_string_is_string"] = typeof(bundle_string_result.get("to_string")) == TYPE_STRING
	proof["data_asset_to_string_envelope_single_key"] = bundle_string_result.size() == 1 and bundle_string_result.has("to_string")
	proof["data_asset_to_string_path_inside_braces"] = String(bundle_string_result.get("to_string")).ends_with("}") and String(bundle_string_result.get("to_string")).contains("en.properties")
	proof["data_asset_to_string_deterministic"] = state.source_data_asset_to_string_state("BundleAsset", "en.properties").get("to_string") == bundle_string_result.get("to_string")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataAssetToStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
