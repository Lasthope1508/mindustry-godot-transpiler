extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_data_asset_update_data_state([97, 98, 99], {}, "cache", -1)
	proof["abc_byte_hash"] = r.get("byte_hash") == [186, 120, 22, 191, 143, 1, 207, 234, 65, 65, 64, 222, 93, 174, 34, 35, 176, 3, 97, 163, 150, 23, 122, 156, 180, 16, 255, 97, 242, 0, 21, 173]
	proof["abc_string_hash"] = r.get("string_hash") == "XJ4BNP4PAHH6UQKBIDPF3LRCEOYAGYNDSYLXVHFUCD7WD4QACWWQ"
	var e: Dictionary = state.source_data_asset_update_data_state([], {}, "cache", 5)
	proof["empty_data_hash"] = e.get("byte_hash") == [227, 176, 196, 66, 152, 252, 28, 20, 154, 251, 244, 200, 153, 111, 185, 36, 39, 174, 65, 228, 100, 155, 147, 76, 164, 149, 153, 27, 120, 82, 184, 85] and e.get("string_hash") == "4OYMIQUY7QOBJGX36TEJS35ZEQT24QPEMSNZGTFESWMRW6CSXBKQ"
	proof["wrote_when_length_differs"] = r.get("wrote") == true and e.get("wrote") == true
	var same: Dictionary = state.source_data_asset_update_data_state([97, 98, 99], {}, "cache", 3)
	proof["no_write_when_same_length"] = same.get("wrote") == false
	proof["map_updated"] = r.get("hash_to_file").get("XJ4BNP4PAHH6UQKBIDPF3LRCEOYAGYNDSYLXVHFUCD7WD4QACWWQ") == "cache/XJ4BNP4PAHH6UQKBIDPF3LRCEOYAGYNDSYLXVHFUCD7WD4QACWWQ"
	var orig: Dictionary = {"keep": "cache/keep"}
	var r2: Dictionary = state.source_data_asset_update_data_state([97, 98, 99], orig, "cache", -1)
	proof["input_map_not_mutated"] = orig.size() == 1 and r2.get("hash_to_file").size() == 2
	var bin: Dictionary = state.source_data_asset_update_data_state([0, 255, 1, 2], {}, "cache", -1)
	proof["binary_bytes"] = bin.get("string_hash") == "F6D35LFWU4PXLYZEHTQAL6XV3GKALYBLLZZJY7E4EFXPFYVAKRFA"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataAssetUpdateDataProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
