extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_packets_stream_begin_write_state(7, 1000, 3)
	proof["ops_order"] = r0.get("ops") == [["i", 7], ["i", 1000], ["b", 3]] and r0.get("id") == 7 and r0.get("total") == 1000 and r0.get("type") == 3
	proof["type_byte_wrap"] = state.source_packets_stream_begin_write_state(1, 2, 200).get("type") == -56
	var r2 := state.source_packets_stream_begin_write_state(-5, -9, -1)
	proof["negative_id_total"] = r2.get("ops") == [["i", -5], ["i", -9], ["b", -1]]
	proof["zero_fields"] = state.source_packets_stream_begin_write_state(0, 0, 0).get("ops") == [["i", 0], ["i", 0], ["b", 0]]
	proof["large_values"] = state.source_packets_stream_begin_write_state(2147483647, 2147483647, 0).get("ops")[1] == ["i", 2147483647]
	var ra := state.source_packets_stream_begin_write_state(1, 1, 1)
	var rb := state.source_packets_stream_begin_write_state(1, 1, 1)
	proof["ops_fresh_each_call"] = not is_same(ra.get("ops"), rb.get("ops"))
	proof["type_127_kept"] = state.source_packets_stream_begin_write_state(0, 0, 127).get("type") == 127
	proof["type_128_wraps"] = state.source_packets_stream_begin_write_state(0, 0, 128).get("type") == -128
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_PACKETS_STREAM_BEGIN_WRITE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
