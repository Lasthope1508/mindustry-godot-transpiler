extends Node

const state := preload("res://src/game/SourceFileTreeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- FileTree.addFile(String, Fi) (N2719): core/src/mindustry/core/FileTree.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var base: Dictionary = {"a.png": "mod/a.png"}
	var r1: Dictionary = state.source_file_tree_add_file_state(base, "b.png", "mod/b.png").get("files")
	proof["add_new_entry"] = r1.get("b.png") == "mod/b.png" and r1.size() == 2
	var r2: Dictionary = state.source_file_tree_add_file_state(base, "sprites\\unit.png", "mod/unit.png").get("files")
	proof["backslash_normalized"] = r2.get("sprites/unit.png") == "mod/unit.png" and not r2.has("sprites\\unit.png")
	var r3: Dictionary = state.source_file_tree_add_file_state(base, "a\\b\\c.png", "mod/c.png").get("files")
	proof["multiple_backslashes"] = r3.get("a/b/c.png") == "mod/c.png"
	var r4: Dictionary = state.source_file_tree_add_file_state(base, "a.png", "mod/new-a.png").get("files")
	proof["overwrite_existing"] = r4.get("a.png") == "mod/new-a.png" and r4.size() == 1
	proof["other_entries_kept"] = r1.get("a.png") == "mod/a.png"
	var r5: Dictionary = state.source_file_tree_add_file_state(base, "", "mod/empty.png").get("files")
	proof["empty_path_key"] = r5.get("") == "mod/empty.png"
	proof["input_not_mutated"] = base.size() == 1 and base.get("a.png") == "mod/a.png"
	proof["result_is_new_dict"] = not is_same(r1, base)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FileTreeAddFileProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
