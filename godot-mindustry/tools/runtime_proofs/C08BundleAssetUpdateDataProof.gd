extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_bundle_asset_update_data_state([97, 98, 99], {}, "cache", -1, {"hello": "world"})
	proof["super_byte_hash"] = r.get("byte_hash") == [186, 120, 22, 191, 143, 1, 207, 234, 65, 65, 64, 222, 93, 174, 34, 35, 176, 3, 97, 163, 150, 23, 122, 156, 180, 16, 255, 97, 242, 0, 21, 173]
	proof["super_string_hash"] = r.get("string_hash") == "XJ4BNP4PAHH6UQKBIDPF3LRCEOYAGYNDSYLXVHFUCD7WD4QACWWQ"
	proof["cached_cleared"] = r.get("cached_bundle") == null
	var rn: Dictionary = state.source_bundle_asset_update_data_state([97, 98, 99], {}, "cache", -1, null)
	proof["cached_already_null"] = rn.get("cached_bundle") == null and rn.get("string_hash") == "XJ4BNP4PAHH6UQKBIDPF3LRCEOYAGYNDSYLXVHFUCD7WD4QACWWQ"
	var e: Dictionary = state.source_bundle_asset_update_data_state([], {}, "cache", 2, {"a": "b"})
	proof["empty_data"] = e.get("string_hash") == "4OYMIQUY7QOBJGX36TEJS35ZEQT24QPEMSNZGTFESWMRW6CSXBKQ" and e.get("cached_bundle") == null
	proof["wrote_flag"] = r.get("wrote") == true and state.source_bundle_asset_update_data_state([97, 98, 99], {}, "cache", 3, null).get("wrote") == false
	proof["map_updated"] = r.get("hash_to_file").get("XJ4BNP4PAHH6UQKBIDPF3LRCEOYAGYNDSYLXVHFUCD7WD4QACWWQ") == "cache/XJ4BNP4PAHH6UQKBIDPF3LRCEOYAGYNDSYLXVHFUCD7WD4QACWWQ"
	var sup: Dictionary = state.source_data_asset_update_data_state([97, 98, 99], {}, "cache", -1)
	proof["matches_super_result"] = r.get("byte_hash") == sup.get("byte_hash") and r.get("string_hash") == sup.get("string_hash") and r.get("wrote") == sup.get("wrote")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BundleAssetUpdateDataProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
