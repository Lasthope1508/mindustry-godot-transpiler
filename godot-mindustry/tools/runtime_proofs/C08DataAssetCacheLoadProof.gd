extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_data_asset_cache_load_state(["cache/AAA", "cache/BBB"], {})
	proof["data_asset_cache_load_basic"] = r.get("hash_to_file") == {"AAA": "cache/AAA", "BBB": "cache/BBB"}
	proof["data_asset_cache_load_count"] = r.get("loaded") == 2
	var keep: Dictionary = state.source_data_asset_cache_load_state(["cache/AAA"], {"OLD": "cache/OLD"})
	proof["data_asset_cache_load_no_clear"] = keep.get("hash_to_file") == {"OLD": "cache/OLD", "AAA": "cache/AAA"}
	var dup: Dictionary = state.source_data_asset_cache_load_state(["a/SAME", "b/SAME"], {})
	proof["data_asset_cache_load_duplicate_overwrites"] = dup.get("hash_to_file") == {"SAME": "b/SAME"} and dup.get("loaded") == 2
	var empty: Dictionary = state.source_data_asset_cache_load_state([], {"OLD": "cache/OLD"})
	proof["data_asset_cache_load_empty"] = empty.get("hash_to_file") == {"OLD": "cache/OLD"} and empty.get("loaded") == 0
	var deep: Dictionary = state.source_data_asset_cache_load_state(["x/y/z/HASH"], {})
	proof["data_asset_cache_load_basename_key"] = deep.get("hash_to_file") == {"HASH": "x/y/z/HASH"}
	var input: Dictionary = {"OLD": "cache/OLD"}
	var _r2: Dictionary = state.source_data_asset_cache_load_state(["cache/AAA"], input)
	proof["data_asset_cache_load_input_not_mutated"] = input == {"OLD": "cache/OLD"}
	var over: Dictionary = state.source_data_asset_cache_load_state(["new/AAA"], {"AAA": "old/AAA"})
	proof["data_asset_cache_load_overwrites_existing"] = over.get("hash_to_file") == {"AAA": "new/AAA"}

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataAssetCacheLoadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
