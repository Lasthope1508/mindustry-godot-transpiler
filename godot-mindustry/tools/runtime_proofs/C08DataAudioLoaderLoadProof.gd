extends Node

const state := preload("res://src/game/SourceDataManagerState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var sounds: Array = [
		{"name": "shoot", "cache_file": "shoot.ogg"},
		{"name": "missing", "cache_file": null},
	]
	var musics: Array = [
		{"name": "theme", "cache_file": "theme.ogg"},
		{"name": "gone", "cache_file": null},
	]
	var r: Dictionary = state.source_data_audio_loader_load_state(false, true, sounds, musics)
	var ops: Array = r.get("ops")
	proof["sound_ids_from_100001"] = ops.has(["register_sound", "shoot", 100001]) and ops.has(["register_sound", "missing", 100002]) and r.get("next_sound_id") == 100003
	proof["stream_sound_registered_asset"] = ops.has(["create_sound", "shoot", "stream"]) and ops.has(["add_asset", "dp-shoot", "Sound"])
	proof["null_cache_sound_skips_asset"] = ops.has(["create_sound", "missing", "new"]) and not ops.has(["add_asset", "dp-missing", "Sound"])
	var headless: Dictionary = state.source_data_audio_loader_load_state(true, true, sounds, musics)
	proof["headless_no_assets"] = headless.get("registered").is_empty() and headless.get("loaded_sounds")[0].get("kind") == "new" and headless.get("loaded_music")[0].get("kind") == "new"
	var uninit: Dictionary = state.source_data_audio_loader_load_state(false, false, sounds, musics)
	proof["uninitialized_audio_skips"] = uninit.get("registered").is_empty() and uninit.get("loaded_sounds")[0].get("kind") == "stream"
	proof["music_registered_no_id"] = ops.has(["create_music", "theme", "create"]) and ops.has(["add_asset", "dp-theme", "Music"]) and not ops.has(["register_sound", "theme", 100003])
	proof["null_cache_music_skips"] = ops.has(["create_music", "gone", "new"]) and not ops.has(["add_asset", "dp-gone", "Music"])
	proof["registered_visited_order"] = r.get("registered") == ["dp-shoot", "dp-theme"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataAudioLoaderLoadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
