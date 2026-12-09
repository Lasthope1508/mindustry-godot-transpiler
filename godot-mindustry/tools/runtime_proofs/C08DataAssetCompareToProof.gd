extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- DataAsset.compareTo(DataAsset) (N2621):
	# DataAsset.compareTo(DataAsset) (DataAsset.java:123-127):
	#     @Override
	#     public int compareTo(DataAsset asset){
	#         int cmp = getType().compareTo(asset.getType());
	#         if(cmp != 0) return cmp;
	#         return path.compareTo(asset.path);
	#     }
	# Ordinal sign first (enum compareTo is
	# the ordinal difference sign, the N2603
	# Content.compareTo pattern), then the
	# path String.compareTo sign composed
	# from < and > -- int/String compare,
	# never a float helper. ContentAsset
	# overrides compareTo (ContentAsset.java:78-85,
	# compares ContentType first) -- that
	# override is a separate method and is
	# NOT in this slice.
	var lower_result: Dictionary = state.source_data_asset_compare_to_state(0, 1, "z.png", "a.png")
	proof["data_asset_compare_to_lower_ordinal_negative"] = lower_result.get("compare_to") == -1
	var higher_result: Dictionary = state.source_data_asset_compare_to_state(2, 1, "a.png", "z.png")
	proof["data_asset_compare_to_higher_ordinal_positive"] = higher_result.get("compare_to") == 1
	var path_less_result: Dictionary = state.source_data_asset_compare_to_state(1, 1, "a.png", "b.png")
	proof["data_asset_compare_to_same_type_path_less"] = path_less_result.get("compare_to") == -1
	var path_greater_result: Dictionary = state.source_data_asset_compare_to_state(1, 1, "b.png", "a.png")
	proof["data_asset_compare_to_same_type_path_greater"] = path_greater_result.get("compare_to") == 1
	var equal_result: Dictionary = state.source_data_asset_compare_to_state(1, 1, "a.png", "a.png")
	proof["data_asset_compare_to_equal_is_zero"] = equal_result.get("compare_to") == 0
	proof["data_asset_compare_to_ordinal_beats_path"] = lower_result.get("compare_to") == -1
	proof["data_asset_compare_to_result_is_int"] = typeof(equal_result.get("compare_to")) == TYPE_INT
	proof["data_asset_compare_to_envelope_single_key"] = equal_result.size() == 1 and equal_result.has("compare_to")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataAssetCompareToProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
