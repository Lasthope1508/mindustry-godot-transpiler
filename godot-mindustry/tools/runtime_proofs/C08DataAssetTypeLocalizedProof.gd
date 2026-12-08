extends Node

const asset_state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- DataAssetType.localized() (N2631):
# DataAssetType.localized() (core/src/mindustry/mod/data/DataAssetType.java):
#     public String localized(){
#         return Core.bundle.get("asset." + name());
# Core.bundle lookup arrives precomputed as `localized`; GD only echoes it (the KickReason.toString precedent, N2630).

	proof["data_asset_type_localized_content"] = asset_state.source_data_asset_type_localized_state("content", "Content").get("localized") == "Content"
	proof["data_asset_type_localized_patch"] = asset_state.source_data_asset_type_localized_state("patch", "Patch").get("localized") == "Patch"
	proof["data_asset_type_localized_empty"] = asset_state.source_data_asset_type_localized_state("bundle", "").get("localized") == ""
	proof["data_asset_type_localized_bundle"] = asset_state.source_data_asset_type_localized_state("bundle", "Bundles").get("localized") == "Bundles"
	proof["data_asset_type_localized_ignores_type_name"] = asset_state.source_data_asset_type_localized_state("content", "X") == asset_state.source_data_asset_type_localized_state("patch", "X")
	var result: Dictionary = asset_state.source_data_asset_type_localized_state("content", "Content")
	proof["data_asset_type_localized_returns_string"] = typeof(result.get("localized")) == TYPE_STRING
	proof["data_asset_type_localized_result_has_key"] = result.has("localized")
	proof["data_asset_type_localized_result_size_one"] = result.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataAssetTypeLocalizedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
