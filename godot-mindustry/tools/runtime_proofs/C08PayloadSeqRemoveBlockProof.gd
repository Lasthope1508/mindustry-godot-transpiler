extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_payload_seq_remove_block_state([{"content": "a", "amount": 2}], 2, "a")
	proof["remove_one"] = r0.get("entries") == [{"content": "a", "amount": 1}] and r0.get("total") == 1
	proof["remove_op"] = r0.get("ops") == [["add", "a", -1]]
	var r1 := state.source_payload_seq_remove_block_state([{"content": "a", "amount": 1}], 1, "a")
	proof["zero_entry_stays"] = r1.get("entries") == [{"content": "a", "amount": 0}] and r1.get("total") == 0
	var r2 := state.source_payload_seq_remove_block_state([], 0, "x")
	proof["absent_goes_negative"] = r2.get("entries") == [{"content": "x", "amount": -1}] and r2.get("total") == -1
	var r3 := state.source_payload_seq_remove_block_state([{"content": "a", "amount": 2}], 2, null)
	proof["null_block_noop"] = r3.get("entries") == [{"content": "a", "amount": 2}] and r3.get("total") == 2
	var inp: Array = [{"content": "a", "amount": 1}]
	var r4 := state.source_payload_seq_remove_block_state(inp, 1, "a")
	proof["input_not_mutated"] = inp == [{"content": "a", "amount": 1}]
	var r5 := state.source_payload_seq_remove_block_state([{"content": "a", "amount": -2147483648}], -2147483648, "a")
	proof["int_wraparound"] = r5.get("entries") == [{"content": "a", "amount": 2147483647}] and r5.get("total") == 2147483647
	var r6 := state.source_payload_seq_remove_block_state([{"content": "a", "amount": 1}, {"content": "b", "amount": 1}], 2, "b")
	proof["other_entry_kept"] = r6.get("entries") == [{"content": "a", "amount": 1}, {"content": "b", "amount": 0}]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_PAYLOAD_SEQ_REMOVE_BLOCK_PROOF " + JSON.stringify(proof))
	get_tree().quit()
