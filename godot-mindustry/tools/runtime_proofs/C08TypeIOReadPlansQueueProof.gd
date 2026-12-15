extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var plans: Array = []
	for i in 30:
		plans.append("plan_" + str(i))
	var r: Dictionary = state.source_type_io_read_plans_queue_state(3, plans)
	proof["minus_one_null"] = state.source_type_io_read_plans_queue_state(-1, plans).get("is_null") == true
	proof["no_cap_over_twenty"] = state.source_type_io_read_plans_queue_state(25, plans).get("result").size() == 25
	proof["plans_visited_order"] = r.get("result") == ["plan_0", "plan_1", "plan_2"]
	proof["zero_empty_queue"] = state.source_type_io_read_plans_queue_state(0, plans).get("result") == []
	proof["below_minus_one_empty"] = state.source_type_io_read_plans_queue_state(-2, plans).get("result") == []
	proof["large_count_ok"] = state.source_type_io_read_plans_queue_state(30, plans).get("result").size() == 30
	proof["read_int_first"] = r.get("ops")[0] == ["read_i", 3]
	proof["input_not_mutated"] = plans.size() == 30

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadPlansQueueProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
