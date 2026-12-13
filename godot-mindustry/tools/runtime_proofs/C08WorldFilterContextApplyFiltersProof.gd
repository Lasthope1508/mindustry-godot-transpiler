extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.FilterContext.applyFilters() (N2749, core/src/mindustry/core/World.java)
	var empty: Dictionary = state.source_world_filter_context_apply_filters_state([], 30, 40)
	proof["filters_empty_no_input"] = empty.get("ops").is_empty() and empty.get("input_created") == false
	var f1: Dictionary = {"filter": "ore"}
	var f2: Dictionary = {"filter": "noise"}
	var r: Dictionary = state.source_world_filter_context_apply_filters_state([f1, f2], 30, 40)
	var ops: Array = r.get("ops")
	proof["filters_ops_order"] = ops.size() == 6 and ops[0][0] == "randomize" and ops[1][0] == "begin" and ops[2][0] == "apply" and ops[3][0] == "randomize" and ops[5][0] == "apply"
	proof["filters_begin_dims"] = ops[1] == ["begin", 30, 40] and ops[4] == ["begin", 30, 40]
	proof["filters_identity"] = is_same(ops[0][1], f1) and is_same(ops[2][1], f1) and is_same(ops[5][1], f2)
	var single: Dictionary = state.source_world_filter_context_apply_filters_state([f1], 7, 9)
	proof["filters_single"] = single.get("ops").size() == 3 and single.get("input_created") == true
	proof["filters_randomize_before_apply"] = ops[0][0] == "randomize" and ops[2][0] == "apply"
	proof["filters_begin_each_filter"] = ops[1][0] == "begin" and ops[4][0] == "begin"
	proof["filters_result_keys"] = r.keys() == ["ops", "input_created"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldFilterContextApplyFiltersProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
