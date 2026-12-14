extends Node

const state := preload("res://src/game/SourceFileTreeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_file_tree_get_audio_path_state("sounds/pew", true, true)
	proof["file_tree_get_audio_path_ops"] = r.get("ops") == [["tree_get", "sounds/pew.ogg"], ["tree_get", "sounds/pew.mp3"]]
	proof["file_tree_get_audio_path_ogg_wins"] = r.get("path") == "sounds/pew.ogg"
	proof["file_tree_get_audio_path_mp3"] = state.source_file_tree_get_audio_path_state("sounds/pew", false, true).get("path") == "sounds/pew.mp3"
	var rm: Dictionary = state.source_file_tree_get_audio_path_state("sounds/pew", false, false)
	proof["file_tree_get_audio_path_missing_warn"] = rm.get("warning") == "Audio file not found: sounds/pew (.mp3 or .ogg)"
	proof["file_tree_get_audio_path_null"] = rm.get("path") == null
	proof["file_tree_get_audio_path_keys"] = r.keys() == ["ops", "path", "warning"]
	proof["file_tree_get_audio_path_repeatable"] = state.source_file_tree_get_audio_path_state("sounds/pew", true, true).get("ops") == r.get("ops")
	proof["file_tree_get_audio_path_not_empty"] = not r.get("ops", []).is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FileTreeGetAudioPathProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
