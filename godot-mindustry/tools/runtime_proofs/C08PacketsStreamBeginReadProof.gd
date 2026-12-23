extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_packets_stream_begin_read_state(7, 1000, 3)
	proof["fields_assigned"] = r0.get("id") == 7 and r0.get("total") == 1000 and r0.get("type") == 3
	proof["ops_order"] = r0.get("ops") == [["i"], ["i"], ["b"]]
	var r2 := state.source_packets_stream_begin_read_state(-5, -9, -1)
	proof["negative_values"] = r2.get("id") == -5 and r2.get("total") == -9 and r2.get("type") == -1
	proof["zero_values"] = state.source_packets_stream_begin_read_state(0, 0, 0).get("id") == 0
	proof["type_negative_byte"] = state.source_packets_stream_begin_read_state(0, 0, -128).get("type") == -128
	proof["large_total"] = state.source_packets_stream_begin_read_state(0, 2147483647, 0).get("total") == 2147483647
	proof["ops_fresh_each_call"] = not is_same(state.source_packets_stream_begin_read_state(1, 1, 1).get("ops"), state.source_packets_stream_begin_read_state(1, 1, 1).get("ops"))
	var w := state.source_packets_stream_begin_write_state(9, 8, 7)
	var r7 := state.source_packets_stream_begin_read_state(w.get("id"), w.get("total"), w.get("type"))
	proof["roundtrip_shape"] = r7.get("id") == 9 and r7.get("total") == 8 and r7.get("type") == 7
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_PACKETS_STREAM_BEGIN_READ_PROOF " + JSON.stringify(proof))
	get_tree().quit()
