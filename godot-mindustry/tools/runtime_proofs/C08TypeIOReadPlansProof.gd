extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var neg: Dictionary = state.source_type_io_read_plans_state(-1, [])
	proof["minus_one_returns_null"] = neg.get("result") == null and neg.get("is_null") == true and neg.get("ops") == [["read_s", -1]]
	var zero: Dictionary = state.source_type_io_read_plans_state(0, [])
	proof["zero_returns_empty"] = zero.get("result") == [] and zero.get("is_null") == false
	var two: Dictionary = state.source_type_io_read_plans_state(2, ["plan_a", "plan_b"])
	proof["plans_filled_in_order"] = two.get("result") == ["plan_a", "plan_b"]
	var hole: Dictionary = state.source_type_io_read_plans_state(3, ["plan_a", null, "plan_c"])
	proof["null_plan_leaves_null_slot"] = hole.get("result") == ["plan_a", null, "plan_c"]
	proof["ops_read_s_then_read_plan_each"] = two.get("ops") == [["read_s", 2], ["read_plan", 0], ["read_plan", 1]]
	var bad: Dictionary = state.source_type_io_read_plans_state(-2, [])
	proof["negative_below_minus_one_throws"] = bad.get("throws") == true and bad.get("error") == "-2"
	proof["throw_after_read_s_only"] = bad.get("ops") == [["read_s", -2]]
	proof["result_length_matches_count"] = hole.get("result").size() == 3

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadPlansProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
