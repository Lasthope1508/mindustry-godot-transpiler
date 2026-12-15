extends Node

const state := preload("res://src/game/SourceDataPatcherState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var patches: Array = [{"token": "p1"}]
	var content: Array = [{"token": "c1"}]
	var r0: Dictionary = state.source_data_patcher_apply_state(patches, content)
	proof["apply_ops_delegate"] = r0.get("ops") == [["apply", patches, content, true]]
	proof["apply_reload_true"] = r0.get("reload_content_world") == true
	proof["apply_patches_identity"] = is_same(r0.get("ops")[0][1], patches)
	proof["apply_content_identity"] = is_same(r0.get("ops")[0][2], content)
	proof["apply_arg_order"] = r0.get("ops")[0][1] == patches and r0.get("ops")[0][2] == content
	proof["apply_single_op"] = r0.get("ops").size() == 1
	var r1: Dictionary = state.source_data_patcher_apply_state([], [])
	proof["apply_empty_seqs"] = r1.get("ops") == [["apply", [], [], true]]
	proof["apply_no_unapply_op"] = r0.get("ops")[0][0] == "apply"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataPatcherApplyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
