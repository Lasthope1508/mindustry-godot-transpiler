extends Node

const state := preload("res://src/game/SourceDataManagerState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var sounds: Array = [{"token": "s1", "dispose_throws": false}, {"token": "s2", "dispose_throws": false}]
	var music: Array = [{"token": "m1", "dispose_throws": false}]
	var registered: Array = [{"name": "dp-a", "throws": false}]
	var r0: Dictionary = state.source_data_audio_loader_unload_state(sounds, music, registered, false)
	proof["unload_happy_ops_order"] = r0.get("ops") == [["dispose_sound", "s1"], ["unregister_sound", "s1"], ["dispose_sound", "s2"], ["unregister_sound", "s2"], ["dispose_music", "m1"], ["assets_unload", "dp-a"], ["clear_loaded_sounds"], ["clear_loaded_music"], ["clear_registered"]]
	var r1: Dictionary = state.source_data_audio_loader_unload_state(sounds, music, registered, true)
	proof["unload_headless_skips_assets"] = not r1.get("ops").has(["assets_unload", "dp-a"]) and r1.get("clears_done") == true
	var r2: Dictionary = state.source_data_audio_loader_unload_state([{"token": "s1", "dispose_throws": true}], music, registered, false)
	proof["unload_sound_dispose_throws"] = r2.get("error") != null and r2.get("clears_done") == false and r2.get("loaded_sounds_after") == ["s1"] and not r2.get("ops").has(["unregister_sound", "s1"])
	var r3: Dictionary = state.source_data_audio_loader_unload_state(sounds, [{"token": "m1", "dispose_throws": true}], registered, false)
	proof["unload_music_dispose_throws"] = r3.get("error") != null and r3.get("registered_after") == ["dp-a"] and r3.get("clears_done") == false
	var r4: Dictionary = state.source_data_audio_loader_unload_state(sounds, music, [{"name": "dp-a", "throws": true}], false)
	proof["unload_asset_throws"] = r4.get("error") != null and r4.get("clears_done") == false and r4.get("loaded_sounds_after") == ["s1", "s2"]
	var r5: Dictionary = state.source_data_audio_loader_unload_state([], [], [], false)
	proof["unload_empty_lists"] = r5.get("ops") == [["clear_loaded_sounds"], ["clear_loaded_music"], ["clear_registered"]] and r5.get("error") == null
	proof["unload_clears_all"] = r0.get("loaded_sounds_after").is_empty() and r0.get("loaded_music_after").is_empty() and r0.get("registered_after").is_empty()
	proof["unload_registered_names_kept_on_throw"] = r4.get("registered_after") == ["dp-a"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataAudioLoaderUnloadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
