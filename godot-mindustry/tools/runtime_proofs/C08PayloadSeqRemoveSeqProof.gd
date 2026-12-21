extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_payload_seq_remove_seq_state([{"content": "a", "amount": 3}, {"content": "b", "amount": 2}], 5, [{"item": "a", "amount": 1}, {"item": "b", "amount": 2}])
	proof["remove_each"] = r0.get("entries") == [{"content": "a", "amount": 2}, {"content": "b", "amount": 0}] and r0.get("total") == 2
	proof["ops_order"] = r0.get("ops") == [["remove", "a", 1], ["remove", "b", 2]]
	proof["no_error"] = r0.get("error") == ""
	var r1 := state.source_payload_seq_remove_seq_state([], 0, [])
	proof["empty_stacks"] = r1.get("entries") == [] and r1.get("total") == 0 and r1.get("ops") == []
	var r2 := state.source_payload_seq_remove_seq_state([{"content": "a", "amount": 1}], 1, null)
	proof["null_stacks_throws"] = r2.get("error") != "" and r2.get("entries") == [{"content": "a", "amount": 1}] and r2.get("total") == 1
	var r3 := state.source_payload_seq_remove_seq_state([], 0, [{"item": "x", "amount": 2}])
	proof["absent_goes_negative"] = r3.get("entries") == [{"content": "x", "amount": -2}] and r3.get("total") == -2
	var r4 := state.source_payload_seq_remove_seq_state([{"content": "a", "amount": 1}], 1, [{"item": null, "amount": 3}, {"item": "a", "amount": 1}])
	proof["null_item_leg_noop"] = r4.get("entries") == [{"content": "a", "amount": 0}] and r4.get("total") == 0
	var r5 := state.source_payload_seq_remove_seq_state([{"content": "a", "amount": 5}], 5, [{"item": "a", "amount": 2}, {"item": "a", "amount": 2}])
	proof["repeat_stacks_accumulate"] = r5.get("entries") == [{"content": "a", "amount": 1}] and r5.get("total") == 1
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_PAYLOAD_SEQ_REMOVE_SEQ_PROOF " + JSON.stringify(proof))
	get_tree().quit()
