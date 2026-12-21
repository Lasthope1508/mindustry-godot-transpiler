extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_payload_seq_add_amount_state([], 0, "a", 3)
	proof["add_amount"] = r0.get("entries") == [{"content": "a", "amount": 3}] and r0.get("total") == 3
	proof["increment_op"] = r0.get("ops") == [["increment", "a", 3]]
	var r1 := state.source_payload_seq_add_amount_state([{"content": "a", "amount": 2}, {"content": "b", "amount": 1}], 3, "a", 4)
	proof["merge_existing"] = r1.get("entries") == [{"content": "a", "amount": 6}, {"content": "b", "amount": 1}] and r1.get("total") == 7
	var r2 := state.source_payload_seq_add_amount_state([], 0, "x", 0)
	proof["zero_amount_new_entry"] = r2.get("entries") == [{"content": "x", "amount": 0}] and r2.get("total") == 0
	var r3 := state.source_payload_seq_add_amount_state([{"content": "a", "amount": 1}], 1, "a", -5)
	proof["negative_amount"] = r3.get("entries") == [{"content": "a", "amount": -4}] and r3.get("total") == -4
	var r4 := state.source_payload_seq_add_amount_state([{"content": "a", "amount": 1}], 1, null, 2)
	proof["null_block_noop"] = r4.get("entries") == [{"content": "a", "amount": 1}] and r4.get("total") == 1 and r4.get("ops") == []
	var r5 := state.source_payload_seq_add_amount_state([{"content": "a", "amount": 2147483647}], 2147483647, "a", 1)
	proof["int_wraparound"] = r5.get("entries") == [{"content": "a", "amount": -2147483648}] and r5.get("total") == -2147483648
	var inp: Array = [{"content": "a", "amount": 1}]
	var r6 := state.source_payload_seq_add_amount_state(inp, 1, "a", 1)
	proof["input_not_mutated"] = inp == [{"content": "a", "amount": 1}]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_PAYLOAD_SEQ_ADD_AMOUNT_PROOF " + JSON.stringify(proof))
	get_tree().quit()
