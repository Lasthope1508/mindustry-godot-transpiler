extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var present: Dictionary = state.source_map_preview_loader_check_previews_state(true)
	proof["check_previews_runs_when_present"] = present.get("ran") == true
	proof["check_previews_op"] = present.get("ops") == [["check_run"]]
	var absent: Dictionary = state.source_map_preview_loader_check_previews_state(false)
	proof["check_previews_absent_no_run"] = absent.get("ran") == false
	proof["check_previews_absent_no_ops"] = absent.get("ops", [1]).is_empty()
	proof["check_previews_single_op"] = present.get("ops", []).size() == 1
	proof["check_previews_ran_bool"] = typeof(present.get("ran")) == TYPE_BOOL
	proof["check_previews_absent_bool"] = typeof(absent.get("ran")) == TYPE_BOOL
	var again: Dictionary = state.source_map_preview_loader_check_previews_state(true)
	proof["check_previews_deterministic"] = again.get("ran") == true and again.get("ops") == [["check_run"]]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapPreviewLoaderCheckPreviewsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
