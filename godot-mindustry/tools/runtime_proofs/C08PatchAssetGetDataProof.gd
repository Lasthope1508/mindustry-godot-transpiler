extends Node

const asset_state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- PatchAsset.getData() (N2631):
# PatchAsset.getData() (core/src/mindustry/mod/data/PatchAsset.java):
#     public byte[] getData(){
#         return patch.getBytes(Strings.utf8);
# Same shape as ContentAsset.getData, with the `patch` field.

	proof["patch_asset_get_data_hi_bytes"] = asset_state.source_patch_asset_get_data_state("hi").get("data_bytes") == PackedByteArray([104, 105])
	proof["patch_asset_get_data_empty_bytes"] = asset_state.source_patch_asset_get_data_state("").get("data_bytes") == PackedByteArray([])
	proof["patch_asset_get_data_ascii_a_bytes"] = asset_state.source_patch_asset_get_data_state("A").get("data_bytes") == PackedByteArray([65])
	proof["patch_asset_get_data_unicode_bytes"] = asset_state.source_patch_asset_get_data_state("é").get("data_bytes") == PackedByteArray([195, 169])
	proof["patch_asset_get_data_bytes_length"] = asset_state.source_patch_asset_get_data_state("hello").get("data_bytes").size() == 5
	var result: Dictionary = asset_state.source_patch_asset_get_data_state("hi")
	proof["patch_asset_get_data_returns_packed_byte_array"] = typeof(result.get("data_bytes")) == TYPE_PACKED_BYTE_ARRAY
	proof["patch_asset_get_data_result_has_key"] = result.has("data_bytes")
	proof["patch_asset_get_data_result_size_one"] = result.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PatchAssetGetDataProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
