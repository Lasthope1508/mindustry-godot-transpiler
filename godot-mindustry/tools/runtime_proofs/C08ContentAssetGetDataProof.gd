extends Node

const asset_state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- ContentAsset.getData() (N2631):
# ContentAsset.getData() (core/src/mindustry/mod/data/ContentAsset.java):
#     public byte[] getData(){
#         return data.getBytes(Strings.utf8);
# Pure String-to-bytes transform: Strings.utf8 is the UTF-8 charset; GD `to_utf8_buffer()` is the same encoding.

	proof["content_asset_get_data_hi_bytes"] = asset_state.source_content_asset_get_data_state("hi").get("data_bytes") == PackedByteArray([104, 105])
	proof["content_asset_get_data_empty_bytes"] = asset_state.source_content_asset_get_data_state("").get("data_bytes") == PackedByteArray([])
	proof["content_asset_get_data_ascii_a_bytes"] = asset_state.source_content_asset_get_data_state("A").get("data_bytes") == PackedByteArray([65])
	proof["content_asset_get_data_unicode_bytes"] = asset_state.source_content_asset_get_data_state("é").get("data_bytes") == PackedByteArray([195, 169])
	proof["content_asset_get_data_bytes_length"] = asset_state.source_content_asset_get_data_state("hello").get("data_bytes").size() == 5
	var result: Dictionary = asset_state.source_content_asset_get_data_state("hi")
	proof["content_asset_get_data_returns_packed_byte_array"] = typeof(result.get("data_bytes")) == TYPE_PACKED_BYTE_ARRAY
	proof["content_asset_get_data_result_has_key"] = result.has("data_bytes")
	proof["content_asset_get_data_result_size_one"] = result.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentAssetGetDataProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
