extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var zeros: Array = []
	for i in 32: zeros.append(0)
	var ones: Array = []
	for i in 32: ones.append(255)
	var r0 := state.source_network_io_read_required_assets_state(2, [zeros, ones], -1)
	proof["result_encoded_in_order"] = r0.get("result") == ["A".repeat(52), "7".repeat(51) + "Q"] and r0.get("error") == null
	proof["ops_order"] = r0.get("ops") == [["read_int", 2], ["read_fully", 32], ["read_fully", 32]]
	proof["zero_amount_empty"] = state.source_network_io_read_required_assets_state(0, [], -1).get("result") == []
	proof["negative_amount_empty_no_throw"] = state.source_network_io_read_required_assets_state(-3, [zeros], -1).get("result") == [] and state.source_network_io_read_required_assets_state(-3, [zeros], -1).get("error") == null
	var rs := state.source_network_io_read_required_assets_state(2, [zeros, [1, 2, 3]], -1)
	proof["short_chunk_eof_wraps_partial"] = rs.get("error") == "RuntimeException" and rs.get("result") == ["A".repeat(52)]
	var rl := state.source_network_io_read_required_assets_state(1, [zeros + [9, 9, 9]], -1)
	proof["only_first_32_consumed"] = rl.get("result") == ["A".repeat(52)] and rl.get("ops")[1] == ["read_fully", 32]
	var rt := state.source_network_io_read_required_assets_state(2, [zeros, ones], 0)
	proof["io_throw_at_amount_wraps"] = rt.get("error") == "RuntimeException" and rt.get("result") == [] and rt.get("ops") == [["read_int", 2]]
	proof["missing_chunk_eof"] = state.source_network_io_read_required_assets_state(1, [], -1).get("error") == "RuntimeException"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_NETWORK_IO_READ_REQUIRED_ASSETS_PROOF " + JSON.stringify(proof))
	get_tree().quit()
