extends Node

const state := preload("res://src/game/SourceFileTreeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var cached_token: Dictionary = {"kind": "Music", "name": "a", "path": "music/a.ogg"}
	var cache: Dictionary = {"a": cached_token}
	var headless_r: Dictionary = state.source_file_tree_load_music_state(true, cache, "a", true, true)
	proof["load_music_headless"] = headless_r.get("music", {}).get("path") == null and headless_r.get("ops", [1]).is_empty() and headless_r.get("loaded_cache") == cache
	var hit: Dictionary = state.source_file_tree_load_music_state(false, cache, "a", false, false)
	proof["load_music_cache_hit_identity"] = is_same(hit.get("music"), cached_token) and hit.get("cached") == true
	proof["load_music_cache_hit_no_ops"] = hit.get("ops", [1]).is_empty()
	var ogg: Dictionary = state.source_file_tree_load_music_state(false, {}, "b", true, true)
	proof["load_music_ogg_preferred"] = ogg.get("music", {}).get("path") == "music/b.ogg" and ogg.get("loaded_cache", {}).has("b")
	var mp3: Dictionary = state.source_file_tree_load_music_state(false, {}, "c", false, true)
	proof["load_music_mp3_fallback"] = mp3.get("music", {}).get("path") == "music/c.mp3"
	var missing: Dictionary = state.source_file_tree_load_music_state(false, {}, "d", false, false)
	proof["load_music_missing_warns_and_caches"] = missing.get("ops") == [["log_warn", "Audio file not found: music/d (.mp3 or .ogg)"]] and missing.get("music", {}).get("path") == null and missing.get("loaded_cache", {}).has("d")
	proof["load_music_asset_load_ops"] = ogg.get("ops") == [["asset_load", "music/b.ogg", "Music", "MusicParameter"], ["desc_errored", "print_stack_trace"]]
	proof["load_music_input_cache_not_mutated"] = cache.size() == 1 and is_same(cache.get("a"), cached_token)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FileTreeLoadMusicProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
