extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_packets_stream_chunk_write_state(4, [1, 2, 3])
	proof["ops_order"] = r0.get("ops") == [["i", 4], ["s", 3], ["b", [1, 2, 3]]] and r0.get("short_length") == 3 and r0.get("data_length") == 3
	proof["short_length_normal"] = state.source_packets_stream_chunk_write_state(0, [9]).get("short_length") == 1
	var d1: Array = []
	d1.resize(32767)
	proof["short_32767_kept"] = state.source_packets_stream_chunk_write_state(0, d1).get("short_length") == 32767
	var d2: Array = []
	d2.resize(32768)
	var r3 := state.source_packets_stream_chunk_write_state(0, d2)
	proof["short_32768_wraps_negative"] = r3.get("short_length") == -32768 and r3.get("data_length") == 32768
	var d3: Array = []
	d3.resize(65536)
	proof["short_65536_wraps_zero"] = state.source_packets_stream_chunk_write_state(0, d3).get("short_length") == 0
	proof["empty_data"] = state.source_packets_stream_chunk_write_state(2, []).get("ops") == [["i", 2], ["s", 0], ["b", []]]
	proof["all_bytes_written_on_overflow"] = r3.get("data").size() == 32768 and r3.get("ops")[2][1].size() == 32768
	proof["negative_id"] = state.source_packets_stream_chunk_write_state(-1, []).get("ops")[0] == ["i", -1]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_PACKETS_STREAM_CHUNK_WRITE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
