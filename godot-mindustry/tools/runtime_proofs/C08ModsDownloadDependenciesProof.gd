extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# Mods.downloadDependencies(Seq<String>) (N2754): remaining_after_import is what ui.mods.importDependencies left in the remaining copy; GD applies arc Seq.removeAll semantics (first occurrence per remaining entry) to derive success, sets requiresReload only when success is non-empty, and emits the status-display op with (remaining, success).
	var r0: Dictionary = state.source_mods_download_dependencies_state(["a", "b"], [])
	proof["download_deps_all_succeed"] = r0.get("success") == ["a", "b"] and r0.get("requires_reload") == true
	var r1: Dictionary = state.source_mods_download_dependencies_state(["a", "b"], ["a", "b"])
	proof["download_deps_all_fail_no_reload"] = r1.get("success") == [] and r1.get("requires_reload") == false
	var r2: Dictionary = state.source_mods_download_dependencies_state(["a", "b", "c"], ["b"])
	proof["download_deps_partial"] = r2.get("success") == ["a", "c"] and r2.get("remaining") == ["b"]
	var r3: Dictionary = state.source_mods_download_dependencies_state(["a", "a", "b"], ["a"])
	proof["download_deps_remove_all_first_occurrence"] = r3.get("success") == ["a", "b"]
	proof["download_deps_ops_order"] = r2.get("ops") == [["import_dependencies", ["a", "b", "c"]], ["display_status", ["b"], ["a", "c"]]]
	var r4: Dictionary = state.source_mods_download_dependencies_state([], [])
	proof["download_deps_empty_import"] = r4.get("success") == [] and r4.get("requires_reload") == false
	var input: Array = ["a", "b"]
	state.source_mods_download_dependencies_state(input, ["a"])
	proof["download_deps_input_not_mutated"] = input == ["a", "b"]
	proof["download_deps_remaining_is_copy"] = not is_same(r0.get("remaining"), r0.get("success"))

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsDownloadDependenciesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
