extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var q: Array = [PackedByteArray([1])]
	var fin := state.source_streamable_incremental_stream_finish_state(false, q)
	proof["sets_finished"] = fin.get("is_finished") == true and fin.get("ops")[0] == ["set_finished"]
	proof["enqueues_signal"] = fin.get("ops")[1] == ["enqueue_closed_signal"] and fin.get("queue").size() == 2
	proof["signal_last"] = fin.get("queue")[1] == "closed_signal"
	proof["queue_preserved"] = fin.get("queue")[0] == PackedByteArray([1])
	var twice := state.source_streamable_incremental_stream_finish_state(true, fin.get("queue"))
	proof["twice_two_signals"] = twice.get("queue").size() == 3 and twice.get("queue")[2] == "closed_signal"
	proof["already_finished_still_enqueues"] = state.source_streamable_incremental_stream_finish_state(true, []).get("queue") == ["closed_signal"]
	proof["empty_queue_gets_signal"] = state.source_streamable_incremental_stream_finish_state(false, []).get("queue") == ["closed_signal"]
	proof["input_not_mutated"] = q.size() == 1
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_STREAMABLE_INCREMENTAL_STREAM_FINISH_PROOF " + JSON.stringify(proof))
	get_tree().quit()
