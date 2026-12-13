extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# Mods.listFiles(String, Cons2<LoadedMod, Fi>) (N2754): mods arrive in orderedMods order with root_exists and child descriptors precomputed; GD applies the eachEnabled filter through the already-ported LoadedMod.enabled sibling, skips missing roots, and visits only non-directory children in list order.
	var mods: Array = [
		{"name": "alpha", "state": "enabled", "root_exists": true, "children": [{"name": "a.txt", "is_directory": false}, {"name": "sub", "is_directory": true}, {"name": "b.txt", "is_directory": false}]},
		{"name": "beta", "state": "disabled", "root_exists": true, "children": [{"name": "c.txt", "is_directory": false}]},
		{"name": "gamma", "state": "contentErrors", "root_exists": true, "children": [{"name": "d.txt", "is_directory": false}]},
		{"name": "delta", "state": "enabled", "root_exists": false, "children": [{"name": "e.txt", "is_directory": false}]},
	]
	var r0: Dictionary = state.source_mods_list_files_state("sprites", mods)
	proof["list_files_visits_files"] = r0.get("visited") == [["alpha", "a.txt"], ["alpha", "b.txt"], ["gamma", "d.txt"]]
	proof["list_files_skips_disabled"] = not r0.get("visited").has(["beta", "c.txt"])
	proof["list_files_content_errors_included"] = r0.get("visited").has(["gamma", "d.txt"])
	proof["list_files_missing_root_skipped"] = not r0.get("visited").has(["delta", "e.txt"])
	proof["list_files_directory_child_skipped"] = not r0.get("visited").has(["alpha", "sub"])
	proof["list_files_order_preserved"] = r0.get("visited")[0] == ["alpha", "a.txt"] and r0.get("visited")[2] == ["gamma", "d.txt"]
	proof["list_files_empty_mods"] = state.source_mods_list_files_state("sprites", []).get("visited") == []
	proof["list_files_all_disabled_empty"] = state.source_mods_list_files_state("sprites", [{"name": "beta", "state": "disabled", "root_exists": true, "children": [{"name": "c.txt", "is_directory": false}]}]).get("visited") == []

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsListFilesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
