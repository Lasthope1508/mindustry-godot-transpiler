extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var data := PackedByteArray()
	data.resize(2500)
	for i in range(2500):
		data[i] = i % 251
	var ok := state.source_net_connection_send_stream_state("streamable", data, 7, 42, -1)
	proof["begin_total_available"] = ok.get("begin_total") == 2500 and ok.get("ops")[0] == ["stream_begin", 2500, 7]
	proof["begin_type_packet_id"] = ok.get("begin_type") == 7
	proof["id_read_after_send"] = ok.get("ops")[1] == ["send_begin", true] and ok.get("ops")[2] == ["read_begin_id", 42] and ok.get("stream_id") == 42
	proof["chunks_max_tcp_1100"] = ok.get("chunk_count") == 3 and ok.get("ops")[3][2].size() == 1100 and ok.get("ops")[4][2].size() == 1100 and ok.get("ops")[5][2].size() == 300
	proof["chunk_data_verbatim"] = ok.get("ops")[3][2] == data.slice(0, 1100) and ok.get("ops")[5][2] == data.slice(2200, 2500) and ok.get("ops")[3][1] == 42
	var empty := state.source_net_connection_send_stream_state("s", PackedByteArray(), 1, 9, -1)
	proof["empty_stream_begin_only"] = empty.get("chunk_count") == 0 and empty.get("ops").size() == 3 and empty.get("begin_total") == 0 and empty.get("error") == null
	var failed := state.source_net_connection_send_stream_state("s", data, 7, 42, 1)
	proof["io_error_wrapped_runtime"] = failed.get("error") == "RuntimeException: IOException" and ok.get("error") == null
	proof["partial_chunks_before_error"] = failed.get("chunk_count") == 1 and failed.get("ops").size() == 4
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_NET_CONNECTION_SEND_STREAM_PROOF " + JSON.stringify(proof))
	get_tree().quit()
