extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := state.source_streamable_incremental_stream_read_bytes_state(PackedByteArray([0, 0]), -1, 1, true, false, null, 0, [], false)
	var r1b := state.source_streamable_incremental_stream_read_bytes_state(PackedByteArray([0, 0]), 3, 0, false, false, null, 0, [], false)
	proof["bounds_before_closed_and_len_zero_off_beyond"] = r1.get("error") == "IndexOutOfBoundsException" and r1.get("result") == null and r1.get("b_length_evaluated") == false and r1b.get("error") == "IndexOutOfBoundsException" and r1b.get("b_length_evaluated") == true
	var r2 := state.source_streamable_incremental_stream_read_bytes_state(PackedByteArray([7, 7]), 2, 0, true, false, PackedByteArray([9]), 0, [PackedByteArray([1])], false)
	proof["len_zero_returns_zero_when_closed"] = r2.get("result") == 0 and r2.get("error") == null and r2.get("current_buffer") == PackedByteArray([9]) and r2.get("queue") == [PackedByteArray([1])] and r2.get("ops") == []
	var r3 := state.source_streamable_incremental_stream_read_bytes_state(null, 0, 1, false, false, null, 0, [], false)
	var r3b := state.source_streamable_incremental_stream_read_bytes_state(null, -1, 1, false, false, null, 0, [], false)
	var r3c := state.source_streamable_incremental_stream_read_bytes_state(null, 0, -1, false, false, null, 0, [], false)
	proof["null_b_npe_and_negative_short_circuit"] = r3.get("error") == "NullPointerException" and r3.get("b_length_evaluated") == true and r3b.get("error") == "IndexOutOfBoundsException" and r3b.get("b_length_evaluated") == false and r3c.get("error") == "IndexOutOfBoundsException" and r3c.get("b_length_evaluated") == false
	var r4 := state.source_streamable_incremental_stream_read_bytes_state(PackedByteArray([0]), 0, 1, true, false, PackedByteArray([9, 9]), 0, [PackedByteArray([1])], false)
	proof["closed_throws_with_buffer_left"] = r4.get("error") == "ClosedChannelException" and r4.get("b") == PackedByteArray([0]) and r4.get("current_buffer") == PackedByteArray([9, 9]) and r4.get("current_offset") == 0 and r4.get("queue") == [PackedByteArray([1])] and r4.get("ops") == []
	var q5: Array = [PackedByteArray([1, 2]), PackedByteArray([3])]
	var r5 := state.source_streamable_incremental_stream_read_bytes_state(PackedByteArray([0, 0, 0, 0]), 1, 3, false, false, null, 0, q5, false)
	var r5b := state.source_streamable_incremental_stream_read_bytes_state(PackedByteArray([0]), 0, 1, false, false, PackedByteArray([8, 9, 10]), 1, [PackedByteArray([4])], false)
	proof["take_copy_short_at_chunk_boundary"] = r5.get("result") == 2 and r5.get("b") == PackedByteArray([0, 1, 2, 0]) and r5.get("current_buffer") == PackedByteArray([1, 2]) and r5.get("current_offset") == 2 and r5.get("queue") == [PackedByteArray([3])] and r5.get("ops") == [["queue_take"], ["arraycopy", 0, 1, 2]] and q5.size() == 2 and r5b.get("result") == 1 and r5b.get("b") == PackedByteArray([9]) and r5b.get("current_offset") == 2 and r5b.get("ops") == [["arraycopy", 1, 0, 1]] and r5b.get("queue") == [PackedByteArray([4])]
	var r6 := state.source_streamable_incremental_stream_read_bytes_state(PackedByteArray([0, 0]), 0, 2, false, true, PackedByteArray([7]), 1, ["closed_signal"], false)
	var r6b := state.source_streamable_incremental_stream_read_bytes_state(PackedByteArray([0, 0]), 0, 2, false, true, r6.get("current_buffer"), r6.get("current_offset"), r6.get("queue"), false)
	proof["signal_finished_eof_repeats"] = r6.get("result") == -1 and r6.get("error") == null and r6.get("current_buffer") == "closed_signal" and r6.get("current_offset") == 0 and r6.get("queue") == ["closed_signal"] and r6b.get("result") == -1 and r6b.get("queue") == ["closed_signal"]
	var r7 := state.source_streamable_incremental_stream_read_bytes_state(PackedByteArray([0]), 0, 1, false, false, null, 0, ["closed_signal", PackedByteArray([4])], false)
	var r7b := state.source_streamable_incremental_stream_read_bytes_state(PackedByteArray([0]), 0, 1, false, false, r7.get("current_buffer"), r7.get("current_offset"), ["closed_signal"], false)
	proof["signal_unfinished_throws_requeued_tail"] = r7.get("error") == "ClosedChannelException" and r7.get("result") == null and r7.get("current_buffer") == "closed_signal" and r7.get("queue") == [PackedByteArray([4]), "closed_signal"] and r7.get("ops") == [["queue_take"], ["requeue_closed_signal"]] and r7b.get("error") == "ClosedChannelException" and r7b.get("queue") == ["closed_signal"]
	var r8 := state.source_streamable_incremental_stream_read_bytes_state(PackedByteArray([0]), 0, 1, false, false, null, 0, [PackedByteArray([5])], true)
	var r8b := state.source_streamable_incremental_stream_read_bytes_state(PackedByteArray([0]), 0, 1, false, false, null, 0, [], false)
	proof["interrupted_wrapped_and_empty_queue_blocked"] = r8.get("error") == "IOException: InterruptedException" and r8.get("queue") == [PackedByteArray([5])] and r8.get("current_buffer") == null and r8.get("blocked") == false and r8b.get("blocked") == true and r8b.get("result") == null and r8b.get("error") == null and r8b.get("ops") == [["queue_take"]]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_STREAMABLE_INCREMENTAL_STREAM_READ_BYTES_PROOF " + JSON.stringify(proof))
	get_tree().quit()
