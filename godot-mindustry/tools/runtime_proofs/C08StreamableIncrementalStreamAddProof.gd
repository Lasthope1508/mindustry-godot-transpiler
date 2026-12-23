extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var bytes := PackedByteArray([5, 6])
	var q: Array = [PackedByteArray([1])]
	var open_add := state.source_streamable_incremental_stream_add_state(false, false, bytes, q)
	proof["open_adds"] = open_add.get("added") == true and open_add.get("queue").size() == 2 and open_add.get("ops") == [["enqueue", bytes]]
	proof["closed_silent"] = state.source_streamable_incremental_stream_add_state(true, false, bytes, q).get("added") == false
	proof["finished_silent"] = state.source_streamable_incremental_stream_add_state(false, true, bytes, q).get("added") == false
	proof["null_silent"] = state.source_streamable_incremental_stream_add_state(false, false, null, q).get("added") == false
	proof["empty_silent"] = state.source_streamable_incremental_stream_add_state(false, false, PackedByteArray(), q).get("added") == false
	var dropped := state.source_streamable_incremental_stream_add_state(true, true, null, q)
	proof["queue_preserved_on_drop"] = dropped.get("queue") == q and dropped.get("ops") == []
	proof["order_appended_last"] = open_add.get("queue")[0] == PackedByteArray([1]) and open_add.get("queue")[1] == bytes
	proof["input_queue_not_mutated"] = q.size() == 1
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_STREAMABLE_INCREMENTAL_STREAM_ADD_PROOF " + JSON.stringify(proof))
	get_tree().quit()
