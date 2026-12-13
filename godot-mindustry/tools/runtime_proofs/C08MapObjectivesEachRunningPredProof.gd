extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var all: Array = [{"name": "a", "qualified": true, "pred_result": true}, {"name": "b", "qualified": false, "pred_result": true}, {"name": "c", "qualified": true, "pred_result": false}, {"name": "d", "qualified": true, "pred_result": true}]
	var r: Dictionary = state.source_map_objectives_each_running_pred_state(all)
	proof["pred_visited_both_true"] = r.get("visited") == ["a", "d"]
	proof["pred_short_circuit_unqualified"] = r.get("pred_evaluated") == ["a", "c", "d"]
	proof["pred_visited_order"] = r.get("visited")[0] == "a" and r.get("visited")[1] == "d"
	var e: Dictionary = state.source_map_objectives_each_running_pred_state([])
	proof["pred_empty"] = e.get("visited") == [] and e.get("pred_evaluated") == [] and e.get("visited_count") == 0
	var none_q: Dictionary = state.source_map_objectives_each_running_pred_state([{"name": "x", "qualified": false, "pred_result": true}])
	proof["pred_none_qualified"] = none_q.get("visited") == [] and none_q.get("pred_evaluated") == []
	var all_v: Dictionary = state.source_map_objectives_each_running_pred_state([{"name": "x", "qualified": true, "pred_result": true}, {"name": "y", "qualified": true, "pred_result": true}])
	proof["pred_all_visited"] = all_v.get("visited") == ["x", "y"] and all_v.get("pred_evaluated") == ["x", "y"]
	proof["pred_count"] = r.get("visited_count") == 2
	proof["pred_input_not_mutated"] = all.size() == 4 and all[1].get("qualified") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesEachRunningPredProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
