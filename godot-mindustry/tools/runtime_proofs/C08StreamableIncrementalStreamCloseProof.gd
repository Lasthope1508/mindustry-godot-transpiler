extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var q: Array = [PackedByteArray([1]), PackedByteArray([2])]
	var closed := state.source_streamable_incremental_stream_close_state(false, q)
	proof["sets_closed"] = closed.get("is_closed") == true
	proof["clears_queue"] = closed.get("queue").size() == 1
	proof["signal_only"] = closed.get("queue") == ["closed_signal"]
	proof["ops_order_pinned"] = closed.get("ops") == [["set_closed"], ["clear_queue"], ["enqueue_closed_signal"]]
	proof["cleared_count_pinned"] = closed.get("cleared_count") == 2
	var empty := state.source_streamable_incremental_stream_close_state(false, [])
	proof["empty_close_signal"] = empty.get("queue") == ["closed_signal"] and empty.get("cleared_count") == 0
	var twice := state.source_streamable_incremental_stream_close_state(true, closed.get("queue"))
	proof["twice_still_signal_only"] = twice.get("queue") == ["closed_signal"] and twice.get("cleared_count") == 1
	proof["input_not_mutated"] = q.size() == 2
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_STREAMABLE_INCREMENTAL_STREAM_CLOSE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
