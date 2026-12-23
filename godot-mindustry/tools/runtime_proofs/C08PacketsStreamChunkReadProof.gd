extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_packets_stream_chunk_read_state(4, 3, [1, 2, 3, 99])
	proof["fields_assigned"] = r0.get("id") == 4 and r0.get("data") == [1, 2, 3] and r0.get("error") == null
	proof["ops_order"] = r0.get("ops") == [["i"], ["s"], ["b", 3]]
	proof["zero_length"] = state.source_packets_stream_chunk_read_state(1, 0, [5]).get("data") == []
	var r3 := state.source_packets_stream_chunk_read_state(2, -32768, [])
	proof["negative_length_throws"] = r3.get("error") == "NegativeArraySizeException" and r3.get("data") == []
	proof["id_assigned_before_throw"] = r3.get("id") == 2
	proof["exact_length_slice"] = state.source_packets_stream_chunk_read_state(0, 2, [7, 8, 9]).get("data") == [7, 8]
	var big: Array = []
	big.resize(32767)
	proof["large_positive_length"] = state.source_packets_stream_chunk_read_state(0, 32767, big).get("data").size() == 32767
	proof["negative_id"] = state.source_packets_stream_chunk_read_state(-3, 0, []).get("id") == -3
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_PACKETS_STREAM_CHUNK_READ_PROOF " + JSON.stringify(proof))
	get_tree().quit()
