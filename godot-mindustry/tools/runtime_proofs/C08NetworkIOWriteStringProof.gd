extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_network_io_write_string_state("buffer-a", "hello")
	proof["delegate_op"] = r0.get("ops") == [["write_string", "buffer-a", "hello", 32]]
	proof["maxlen_32"] = r0.get("maxlen") == 32 and r0.get("ops")[0][3] == 32
	proof["buffer_passthrough"] = r0.get("ops")[0][1] == "buffer-a"
	proof["string_passthrough"] = r0.get("ops")[0][2] == "hello"
	proof["null_string"] = state.source_network_io_write_string_state("buffer-a", null).get("ops") == [["write_string", "buffer-a", null, 32]]
	proof["empty_string"] = state.source_network_io_write_string_state("buffer-a", "").get("ops")[0][2] == ""
	proof["order_pinned"] = r0.get("ops")[0] == ["write_string", "buffer-a", "hello", 32]
	proof["single_op"] = r0.get("ops").size() == 1
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_NETWORK_IO_WRITE_STRING_PROOF " + JSON.stringify(proof))
	get_tree().quit()
