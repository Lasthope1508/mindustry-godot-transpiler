extends Node

const asset_state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# ContentAsset.hashData() (N2645):
# ContentAsset.hashData() (ContentAsset.java:35-36):
#     public String hashData(){
#         return type.name() + "_" + DataAssetCache.encodeHash(Strings.sha256(data));
#     }
# Frame: GD ports both helpers for real -- SHA-256 via Godot HashingContext
# (same standard) and DataAssetCache.encodeHash (DataAssetCache.java:52+)
# verbatim: base32 without padding over the 32 digest bytes, 52 chars total.
# Vectors cross-checked against Python hashlib + base32 (2026-12-09).

	proof['hash_data_value'] = asset_state.source_content_asset_hash_data_state("content", "hello").get("hash") == "content_FTZE3OS7WCRQ4JXIHMVMLOPCTYNRMHS4D6TUEXTTAQZWFE4LTASA"
	proof['hash_data_is_string'] = typeof(asset_state.source_content_asset_hash_data_state("content", "hello").get("hash")) == TYPE_STRING
	proof['hash_data_idempotent'] = asset_state.source_content_asset_hash_data_state("content", "hello") == asset_state.source_content_asset_hash_data_state("content", "hello")
	proof['hash_data_returns_string'] = typeof(asset_state.source_content_asset_hash_data_state("content", "hello").get("hash")) == TYPE_STRING
	proof['hash_data_result_has_key'] = asset_state.source_content_asset_hash_data_state("content", "hello").has("hash")
	proof['hash_data_result_size_one'] = asset_state.source_content_asset_hash_data_state("content", "hello").size() == 1
	proof['hash_data_empty'] = asset_state.source_content_asset_hash_data_state("item", "").get("hash") == "item_4OYMIQUY7QOBJGX36TEJS35ZEQT24QPEMSNZGTFESWMRW6CSXBKQ"
	proof['hash_data_length'] = asset_state.source_content_asset_hash_data_state("content", "hello").get("hash").length() == 60

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentAssetHashDataProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
