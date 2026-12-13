extends Node

const state := preload("res://src/game/SourceDataManagerState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# DataManager.reloadAudio() (N2758): the getSounds()/getMusic() lists precomputed; GD emits soundLoader unload/load descriptor ops in Java order with list identity passthrough, then delegates rebuildOrderedAssets to the already-ported N2723 sibling.
	var sounds: Array = ["s1"]
	var music: Array = ["m1"]
	var types: Array = [{"embedded": false, "has_seq": true, "assets": ["a"]}, {"embedded": true, "has_seq": true, "assets": ["b"]}, {"embedded": false, "has_seq": false, "assets": ["c"]}]
	var r0: Dictionary = state.source_data_manager_reload_audio_state(sounds, music, types)
	proof["reload_audio_unload_first"] = r0.get("ops")[0] == ["sound_loader_unload"]
	proof["reload_audio_load_args_identity"] = is_same(r0.get("ops")[1][1], sounds) and is_same(r0.get("ops")[1][2], music)
	proof["reload_audio_rebuild_last"] = r0.get("ops")[2] == ["rebuild_ordered_assets"]
	proof["reload_audio_ordered_assets"] = r0.get("ordered_assets") == ["a", "b"]
	proof["reload_audio_external_assets"] = r0.get("ordered_external_assets") == ["a"]
	proof["reload_audio_ops_count"] = r0.get("ops").size() == 3
	proof["reload_audio_empty_lists"] = state.source_data_manager_reload_audio_state([], [], types).get("ops")[1][1] == []
	proof["reload_audio_no_types"] = state.source_data_manager_reload_audio_state(sounds, music, []).get("ordered_assets") == []
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataManagerReloadAudioProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
