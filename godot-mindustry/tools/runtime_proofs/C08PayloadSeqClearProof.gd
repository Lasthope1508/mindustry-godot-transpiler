extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_payload_seq_clear_state([{"content": "a", "amount": 2}], 2)
	proof["clears_entries"] = r0.get("entries") == []
	proof["total_zero"] = r0.get("total") == 0
	proof["clear_op"] = r0.get("ops") == [["clear"]]
	var r1 := state.source_payload_seq_clear_state([], 0)
	proof["clear_empty"] = r1.get("entries") == [] and r1.get("total") == 0
	var r2 := state.source_payload_seq_clear_state([{"content": "a", "amount": -3}], -3)
	proof["negative_total_reset"] = r2.get("total") == 0 and r2.get("entries") == []
	var inp: Array = [{"content": "a", "amount": 1}]
	var r3 := state.source_payload_seq_clear_state(inp, 5)
	proof["stale_total_reset"] = r3.get("total") == 0
	proof["input_not_mutated"] = inp == [{"content": "a", "amount": 1}]
	var r4 := state.source_payload_seq_clear_state([{"content": "a", "amount": 1}, {"content": "b", "amount": 2}], 3)
	proof["multi_entry"] = r4.get("entries") == [] and r4.get("ops") == [["clear"]]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_PAYLOAD_SEQ_CLEAR_PROOF " + JSON.stringify(proof))
	get_tree().quit()
