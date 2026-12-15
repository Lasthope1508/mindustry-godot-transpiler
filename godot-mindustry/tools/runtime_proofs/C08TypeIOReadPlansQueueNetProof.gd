extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var plans: Array = []
	for i in 25:
		plans.append("plan_" + str(i))
	var r: Dictionary = state.source_type_io_read_plans_queue_net_state(3, plans)
	var nul: Dictionary = state.source_type_io_read_plans_queue_net_state(-1, plans)
	proof["minus_one_null"] = nul.get("is_null") == true and nul.get("ops") == [["read_i", -1]]
	proof["cap_twenty_ok"] = state.source_type_io_read_plans_queue_net_state(20, plans).get("result").size() == 20
	var over: Dictionary = state.source_type_io_read_plans_queue_net_state(21, plans)
	proof["over_cap_throws_exact"] = over.get("throws") == true and over.get("error") == "Queue too long: 21"
	proof["plans_visited_order"] = r.get("result") == ["plan_0", "plan_1", "plan_2"] and r.get("ops")[1] == ["read_plan", "plan_0"]
	proof["zero_empty_queue"] = state.source_type_io_read_plans_queue_net_state(0, plans).get("result") == []
	proof["below_minus_one_empty"] = state.source_type_io_read_plans_queue_net_state(-5, plans).get("result") == []
	proof["throw_before_read_plan"] = over.get("ops") == [["read_i", 21]]
	proof["input_not_mutated"] = plans.size() == 25 and plans[24] == "plan_24"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadPlansQueueNetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
