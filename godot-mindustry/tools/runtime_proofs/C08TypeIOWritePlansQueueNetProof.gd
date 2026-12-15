extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var plans: Array = ["plan_a", "plan_b", "plan_c"]
	var r: Dictionary = state.source_type_io_write_plans_queue_net_state(false, 2, plans)
	proof["null_writes_minus_one"] = state.source_type_io_write_plans_queue_net_state(true, 3, plans).get("ops") == [["i", -1]]
	proof["used_written_first"] = r.get("ops")[0] == ["i", 2]
	proof["plans_visited_order"] = r.get("ops") == [["i", 2], ["write_plan", "plan_a"], ["write_plan", "plan_b"]]
	proof["used_caps_written"] = r.get("count") == 2 and not r.get("ops").has(["write_plan", "plan_c"])
	proof["empty_queue_zero"] = state.source_type_io_write_plans_queue_net_state(false, 0, []).get("ops") == [["i", 0]]
	var over: Dictionary = state.source_type_io_write_plans_queue_net_state(false, 5, plans)
	proof["overflow_throws_partial"] = over.get("throws") == true and over.get("count") == 3 and over.get("ops").size() == 4
	proof["input_not_mutated"] = plans == ["plan_a", "plan_b", "plan_c"]
	proof["no_extra_ops"] = r.get("ops").size() == 3 and r.get("throws") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOWritePlansQueueNetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
