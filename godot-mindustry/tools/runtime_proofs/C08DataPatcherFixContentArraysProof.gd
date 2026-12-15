extends Node

const state := preload("res://src/game/SourceDataPatcherState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var blocks: Array = [{"token": "syn", "synthetic": true}, {"token": "env", "synthetic": false}]
	var tiles: Array = [{"build": {"token": "b1", "has_items": true, "has_liquids": true}}, {"build": null}]
	var r0: Dictionary = state.source_data_patcher_fix_content_arrays_state(false, 3, 2, blocks, false, true, true, true, 2, 1, tiles)
	proof["fix_noop_when_not_needed"] = r0.get("ops").is_empty() and r0.get("needs_array_fix") == false and r0.get("editor_evaluated") == false
	var r1: Dictionary = state.source_data_patcher_fix_content_arrays_state(true, 3, 2, blocks, false, true, true, true, 2, 1, tiles)
	proof["fix_synthetic_blocks_only"] = r1.get("ops")[0] == ["check_content_array_capacity", "syn", 3, 2] and r1.get("ops").size() == 3
	proof["fix_block_capacity_args"] = r1.get("ops")[0][2] == 3 and r1.get("ops")[0][3] == 2
	proof["fix_editor_branch_ops"] = r1.get("ops")[1] == ["check_array_capacity", "b1", "items", 3]
	proof["fix_liquids_uses_items_bug"] = r1.get("ops")[2] == ["check_array_capacity", "b1", "liquids", 3]
	var r2: Dictionary = state.source_data_patcher_fix_content_arrays_state(true, 3, 2, blocks, true, true, true, true, 2, 1, tiles)
	proof["fix_headless_skips_editor"] = r2.get("ops").size() == 1
	proof["fix_clears_needs_flag"] = r1.get("needs_array_fix") == false and r2.get("needs_array_fix") == false
	var r3: Dictionary = state.source_data_patcher_fix_content_arrays_state(true, 3, 2, blocks, false, false, true, true, 2, 1, tiles)
	proof["fix_editor_short_circuit"] = r3.get("ops").size() == 1 and r3.get("editor_evaluated") == true
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataPatcherFixContentArraysProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
