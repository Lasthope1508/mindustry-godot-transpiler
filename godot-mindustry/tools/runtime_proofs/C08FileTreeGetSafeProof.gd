extends Node

const state := preload("res://src/game/SourceFileTreeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- FileTree.get(String, boolean) (N2719): core/src/mindustry/core/FileTree.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var files: Dictionary = {"a.png": "mod/a.png", "/b.png": "mod/b.png", "c.png": "mod/c.png", "/c.png": "mod/slash-c.png"}
	var r1: Dictionary = state.source_file_tree_get_safe_state(files, "a.png", false, false)
	proof["stored_exact"] = r1.get("file") == "mod/a.png" and r1.get("kind") == "stored"
	var r2: Dictionary = state.source_file_tree_get_safe_state(files, "b.png", false, false)
	proof["stored_slash_prefix"] = r2.get("file") == "mod/b.png" and r2.get("kind") == "stored"
	var r3: Dictionary = state.source_file_tree_get_safe_state(files, "c.png", false, false)
	proof["exact_beats_slash"] = r3.get("file") == "mod/c.png" and r3.get("kind") == "stored"
	var r4: Dictionary = state.source_file_tree_get_safe_state(files, "a.png", false, true)
	proof["stored_beats_headless"] = r4.get("file") == "mod/a.png" and r4.get("kind") == "stored"
	var r5: Dictionary = state.source_file_tree_get_safe_state(files, "miss.png", false, true)
	proof["headless_when_null_unsafe"] = r5.get("file") == "miss.png" and r5.get("kind") == "headless"
	var r6: Dictionary = state.source_file_tree_get_safe_state(files, "miss.png", true, true)
	proof["internal_when_safe"] = r6.get("file") == "miss.png" and r6.get("kind") == "internal"
	var r7: Dictionary = state.source_file_tree_get_safe_state(files, "miss.png", false, false)
	proof["internal_when_files_present"] = r7.get("file") == "miss.png" and r7.get("kind") == "internal"
	var r8: Dictionary = state.source_file_tree_get_safe_state(files, "/d.png", false, false)
	proof["miss_falls_to_internal"] = r8.get("file") == "/d.png" and r8.get("kind") == "internal"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FileTreeGetSafeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
