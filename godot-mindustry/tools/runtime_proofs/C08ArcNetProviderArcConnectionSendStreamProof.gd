extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var ok := state.source_arc_net_provider_arc_connection_send_stream_state("streamable", 2500, 7, 42, [[1, 2], [3]])
	proof["listener_chunk_1024"] = ok.get("listener_chunk_size") == 1024 and ok.get("ops")[0] == ["add_listener", "input_stream_sender", "streamable", 1024]
	proof["begin_total_from_available"] = ok.get("begin_total") == 2500 and ok.get("ops")[1] == ["stream_begin", 2500, 7]
	proof["begin_type_packet_id"] = ok.get("begin_type") == 7
	proof["id_read_after_send_tcp"] = ok.get("ops")[2] == ["send_tcp_begin"] and ok.get("ops")[3] == ["read_begin_id", 42] and ok.get("stream_id") == 42
	proof["chunks_wrapped_with_id"] = ok.get("ops")[4] == ["stream_chunk", 42, [1, 2]] and ok.get("ops")[5] == ["stream_chunk", 42, [3]] and ok.get("chunk_count") == 2
	var empty := state.source_arc_net_provider_arc_connection_send_stream_state("s", 0, 1, 9, [])
	proof["empty_stream_begin_only"] = empty.get("chunk_count") == 0 and empty.get("ops").size() == 4 and empty.get("begin_total") == 0
	proof["chunk_data_verbatim"] = ok.get("ops")[4][2] == [1, 2]
	proof["ops_order_listener_begin_chunks"] = ok.get("ops").map(func(op): return op[0]) == ["add_listener", "stream_begin", "send_tcp_begin", "read_begin_id", "stream_chunk", "stream_chunk"]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_ARC_NET_PROVIDER_ARC_CONNECTION_SEND_STREAM_PROOF " + JSON.stringify(proof))
	get_tree().quit()
