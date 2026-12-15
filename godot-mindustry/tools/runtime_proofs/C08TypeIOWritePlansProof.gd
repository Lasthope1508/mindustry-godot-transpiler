extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var plans: Array = ["plan_a", null, "plan_c"]
	var r: Dictionary = state.source_type_io_write_plans_state(false, plans)
	proof["null_writes_minus_one"] = state.source_type_io_write_plans_state(true, plans).get("ops") == [["s", -1]]
	proof["length_first"] = r.get("ops")[0] == ["s", 3]
	proof["plans_visited_order"] = r.get("ops") == [["s", 3], ["write_plan", "plan_a"], ["write_plan", null], ["write_plan", "plan_c"]]
	proof["empty_array_zero"] = state.source_type_io_write_plans_state(false, []).get("ops") == [["s", 0]]
	var many: Array = []
	many.resize(40000)
	proof["length_narrowing"] = state.source_type_io_write_plans_state(false, many).get("ops")[0] == ["s", -25536]
	proof["null_element_token"] = r.get("ops")[2] == ["write_plan", null]
	proof["input_not_mutated"] = plans == ["plan_a", null, "plan_c"]
	proof["no_extra_ops"] = r.get("ops").size() == 4 and r.get("count") == 3

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOWritePlansProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
