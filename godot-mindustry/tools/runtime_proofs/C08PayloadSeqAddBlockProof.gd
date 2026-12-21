extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_payload_seq_add_block_state([], 0, "copper-wall")
	proof["add_new"] = r0.get("entries") == [{"content": "copper-wall", "amount": 1}] and r0.get("total") == 1
	proof["add_op"] = r0.get("ops") == [["add", "copper-wall", 1]]
	var r1 := state.source_payload_seq_add_block_state([{"content": "copper-wall", "amount": 2}], 2, "copper-wall")
	proof["add_existing_merges"] = r1.get("entries") == [{"content": "copper-wall", "amount": 3}] and r1.get("total") == 3
	var r2 := state.source_payload_seq_add_block_state([{"content": "copper-wall", "amount": 2}], 2, null)
	proof["null_block_noop"] = r2.get("entries") == [{"content": "copper-wall", "amount": 2}] and r2.get("total") == 2 and r2.get("ops") == [["add", null, 1]]
	var inp: Array = [{"content": "a", "amount": 1}]
	var r3 := state.source_payload_seq_add_block_state(inp, 1, "b")
	proof["append_order"] = r3.get("entries") == [{"content": "a", "amount": 1}, {"content": "b", "amount": 1}]
	proof["input_not_mutated"] = inp == [{"content": "a", "amount": 1}]
	var r4 := state.source_payload_seq_add_block_state([{"content": "a", "amount": -1}], -1, "a")
	proof["negative_entry_increments"] = r4.get("entries") == [{"content": "a", "amount": 0}] and r4.get("total") == 0
	var r5 := state.source_payload_seq_add_block_state([{"content": "a", "amount": 2147483647}], 2147483647, "a")
	proof["int_wraparound"] = r5.get("entries") == [{"content": "a", "amount": -2147483648}] and r5.get("total") == -2147483648
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_PAYLOAD_SEQ_ADD_BLOCK_PROOF " + JSON.stringify(proof))
	get_tree().quit()
