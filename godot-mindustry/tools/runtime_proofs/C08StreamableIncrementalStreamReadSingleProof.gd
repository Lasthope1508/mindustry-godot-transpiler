extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := state.source_streamable_incremental_stream_read_single_state(false, false, PackedByteArray([128, 65]), 0, [], false, PackedByteArray([0]))
	proof["byte_unsigned_0x80"] = r1.get("result") == 128 and r1.get("single_byte") == PackedByteArray([128]) and r1.get("current_offset") == 1 and r1.get("error") == null
	var r2 := state.source_streamable_incremental_stream_read_single_state(false, false, null, 0, [PackedByteArray([255])], false, PackedByteArray([0]))
	proof["delegate_takes_next_chunk"] = r2.get("result") == 255 and r2.get("single_byte") == PackedByteArray([255]) and r2.get("queue") == [] and r2.get("ops") == [["queue_take"], ["arraycopy", 0, 0, 1]]
	var r3 := state.source_streamable_incremental_stream_read_single_state(false, true, null, 0, ["closed_signal"], false, PackedByteArray([85]))
	proof["eof_finished_minus_one_single_unchanged"] = r3.get("result") == -1 and r3.get("single_byte") == PackedByteArray([85]) and r3.get("queue") == ["closed_signal"] and r3.get("current_buffer") == "closed_signal" and r3.get("error") == null
	var r4 := state.source_streamable_incremental_stream_read_single_state(true, false, PackedByteArray([1]), 0, [], false, PackedByteArray([85]))
	proof["closed_throws_single_unchanged"] = r4.get("error") == "ClosedChannelException" and r4.get("result") == null and r4.get("single_byte") == PackedByteArray([85]) and r4.get("current_offset") == 0
	var r5 := state.source_streamable_incremental_stream_read_single_state(false, false, null, 0, ["closed_signal"], false, PackedByteArray([85]))
	proof["signal_unfinished_throws"] = r5.get("error") == "ClosedChannelException" and r5.get("result") == null and r5.get("queue") == ["closed_signal"] and r5.get("single_byte") == PackedByteArray([85])
	var r6 := state.source_streamable_incremental_stream_read_single_state(false, false, null, 0, [PackedByteArray([5])], true, PackedByteArray([85]))
	proof["interrupted_wrapped_state_kept"] = r6.get("error") == "IOException: InterruptedException" and r6.get("queue") == [PackedByteArray([5])] and r6.get("current_buffer") == null and r6.get("single_byte") == PackedByteArray([85]) and r6.get("blocked") == false
	var r7 := state.source_streamable_incremental_stream_read_single_state(false, false, null, 0, [], false, PackedByteArray([85]))
	proof["empty_queue_blocked"] = r7.get("blocked") == true and r7.get("result") == null and r7.get("error") == null and r7.get("single_byte") == PackedByteArray([85])
	var r8 := state.source_streamable_incremental_stream_read_single_state(false, false, PackedByteArray([10, 20]), 0, [], false, PackedByteArray([0]))
	var r8b := state.source_streamable_incremental_stream_read_single_state(false, false, r8.get("current_buffer"), r8.get("current_offset"), r8.get("queue"), false, r8.get("single_byte"))
	var r8c := state.source_streamable_incremental_stream_read_single_state(false, false, r8b.get("current_buffer"), r8b.get("current_offset"), r8b.get("queue"), false, r8b.get("single_byte"))
	proof["sequential_reads_overwrite_single"] = r8.get("result") == 10 and r8.get("single_byte") == PackedByteArray([10]) and r8b.get("result") == 20 and r8b.get("single_byte") == PackedByteArray([20]) and r8b.get("current_offset") == 2 and r8c.get("blocked") == true and r8c.get("single_byte") == PackedByteArray([20])
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_STREAMABLE_INCREMENTAL_STREAM_READ_SINGLE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
