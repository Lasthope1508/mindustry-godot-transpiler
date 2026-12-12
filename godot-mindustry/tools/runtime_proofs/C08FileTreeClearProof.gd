extends Node

const state := preload("res://src/game/SourceFileTreeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- FileTree.clear() (N2719): core/src/mindustry/core/FileTree.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var files: Dictionary = {"a.png": "mod/a.png"}
	var sounds: Dictionary = {"s.ogg": "mod/s.ogg"}
	var music: Dictionary = {"m.ogg": "mod/m.ogg"}
	var r: Dictionary = state.source_file_tree_clear_state(files, sounds, music)
	proof["files_emptied"] = (r.get("files") as Dictionary).is_empty()
	proof["sounds_kept"] = (r.get("loaded_sounds") as Dictionary).get("s.ogg") == "mod/s.ogg"
	proof["music_kept"] = (r.get("loaded_music") as Dictionary).get("m.ogg") == "mod/m.ogg"
	var empty: Dictionary = state.source_file_tree_clear_state({}, {}, {})
	proof["already_empty_stays"] = (empty.get("files") as Dictionary).is_empty() and (empty.get("loaded_sounds") as Dictionary).is_empty()
	proof["input_files_not_mutated"] = files.size() == 1 and files.get("a.png") == "mod/a.png"
	proof["input_sounds_not_mutated"] = sounds.size() == 1 and music.size() == 1
	proof["result_files_new_dict"] = not is_same(r.get("files"), files)
	var twice: Dictionary = state.source_file_tree_clear_state(r.get("files"), r.get("loaded_sounds"), r.get("loaded_music"))
	proof["clear_twice_idempotent"] = (twice.get("files") as Dictionary).is_empty() and (twice.get("loaded_sounds") as Dictionary).get("s.ogg") == "mod/s.ogg"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FileTreeClearProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
