extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var chunks: Array = [{"len": 3, "bytes": [1, 2, 3]}, {"len": 2, "bytes": [9, 8]}]
	var r0 := state.source_network_io_load_assets_state(2, chunks, -1)
	proof["ops_order_adds_in_order"] = r0.get("ops") == [["read_int", 2], ["read_int", 3], ["read_fully", 3], ["add", [1, 2, 3]], ["read_int", 2], ["read_fully", 2], ["add", [9, 8]]] and r0.get("added") == [[1, 2, 3], [9, 8]] and r0.get("error") == null and r0.get("closed_ignored") == false
	var rz := state.source_network_io_load_assets_state(0, chunks, -1)
	proof["zero_amount_noop"] = rz.get("ops") == [["read_int", 0]] and rz.get("added") == []
	var rneg := state.source_network_io_load_assets_state(-3, chunks, -1)
	proof["negative_amount_noop"] = rneg.get("added") == [] and rneg.get("error") == null
	var rlen := state.source_network_io_load_assets_state(1, [{"len": -1, "bytes": []}], -1)
	proof["negative_len_throws"] = rlen.get("error") == "NegativeArraySizeException" and rlen.get("added") == []
	var rshort := state.source_network_io_load_assets_state(2, [chunks[0], {"len": 5, "bytes": [7, 7]}], -1)
	proof["short_chunk_eof_propagates_partial"] = rshort.get("error") == "IOException" and rshort.get("added") == [[1, 2, 3]] and rshort.get("closed_ignored") == false
	var rclosed := state.source_network_io_load_assets_state(2, chunks, 2)
	proof["closed_channel_swallowed_partial"] = rclosed.get("error") == null and rclosed.get("closed_ignored") == true and rclosed.get("added") == [[1, 2, 3]]
	var rclosed0 := state.source_network_io_load_assets_state(2, chunks, 0)
	proof["closed_at_amount_swallowed"] = rclosed0.get("error") == null and rclosed0.get("closed_ignored") == true and rclosed0.get("added") == []
	var rextra := state.source_network_io_load_assets_state(1, [{"len": 2, "bytes": [4, 5, 6, 7]}], -1)
	proof["extra_bytes_not_consumed"] = rextra.get("added") == [[4, 5]]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_NETWORK_IO_LOAD_ASSETS_PROOF " + JSON.stringify(proof))
	get_tree().quit()
