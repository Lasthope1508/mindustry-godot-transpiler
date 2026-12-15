extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var cached: Dictionary = {"a": "1"}
	var r0: Dictionary = state.source_bundle_asset_try_load_cache_state(cached, {"token": "f"}, {"b": "2"}, null)
	proof["try_load_cached_early_return"] = r0.get("ops") == []
	var r1: Dictionary = state.source_bundle_asset_try_load_cache_state(null, null, {"b": "2"}, null)
	proof["try_load_no_file_empty_map"] = r1.get("cached_bundle") == {}
	var loaded: Dictionary = {"b": "2"}
	var r2: Dictionary = state.source_bundle_asset_try_load_cache_state(null, {"token": "f"}, loaded, null)
	proof["try_load_loads_bundle"] = is_same(r2.get("cached_bundle"), loaded)
	proof["try_load_ops_order"] = r2.get("ops") == [["get_cache_file"], ["properties_load", {"token": "f"}]]
	var r3: Dictionary = state.source_bundle_asset_try_load_cache_state(null, {"token": "f"}, loaded, {"error": "io"})
	proof["try_load_error_keeps_empty_map"] = r3.get("cached_bundle") == {}
	proof["try_load_error_logs"] = r3.get("ops") == [["get_cache_file"], ["properties_load", {"token": "f"}], ["log_err", {"error": "io"}]]
	proof["try_load_no_load_without_file"] = r1.get("ops") == [["get_cache_file"]]
	proof["try_load_cached_identity"] = is_same(r0.get("cached_bundle"), cached)
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BundleAssetTryLoadCacheProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
