extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var drop := state.source_net_handle_client_received_state({"allow": false, "kind": "packet", "priority": 2}, true, {}, {}, [], null, false)
	proof["allow_false_drops"] = drop.get("ops") == []
	var begin_packet := {"allow": true, "kind": "stream_begin", "id": 7, "type": 3, "incremental": false, "incremental_stream": "inc7"}
	var begin := state.source_net_handle_client_received_state(begin_packet, false, {}, {"StreamBegin": "lis"}, [], null, false)
	proof["stream_begin_registers"] = begin.get("streams").has(7) and begin.get("current_stream").get("id") == 7 and begin.get("ops")[1] == ["stream_begin", 7, 3, false, "inc7"] and begin.get("ops")[2][0] == "listener"
	var orphan := state.source_net_handle_client_received_state({"allow": true, "kind": "stream_chunk", "id": 9, "data": "x"}, true, {}, {}, [], null, false)
	proof["chunk_without_begin_throws"] = orphan.get("thrown") == "RuntimeException: Received stream chunk without a StreamBegin beforehand!" and orphan.get("ops").size() == 1
	var built := {"allow": true, "kind": "packet", "priority": 1, "packet_class": "Built"}
	var builder := {"id": 7, "incremental": false, "incremental_stream": "inc7", "done": true, "progress": 1.0, "built_packet": built}
	var chunk := state.source_net_handle_client_received_state({"allow": true, "kind": "stream_chunk", "id": 7, "data": "d"}, true, {7: builder}, {}, [], builder, true)
	proof["chunk_done_recurses"] = not chunk.get("streams").has(7) and chunk.get("current_stream") == null and chunk.get("ops").has(["handle_client", built]) and chunk.get("ops").has(["reset_timeout"])
	var inc_builder := {"id": 8, "incremental": true, "incremental_stream": "inc8", "done": true, "progress": 0.5, "built_packet": built}
	var inc := state.source_net_handle_client_received_state({"allow": true, "kind": "stream_chunk", "id": 8, "data": "d"}, false, {8: inc_builder}, {}, [], inc_builder, false)
	proof["incremental_finish_keeps_current"] = inc.get("ops").has(["incremental_finish", 8]) and inc.get("current_stream") == inc_builder and not inc.get("streams").has(8)
	var high := {"allow": true, "kind": "packet", "priority": 2, "packet_class": "High"}
	var dispatched := state.source_net_handle_client_received_state(high, false, {}, {}, [], null, false)
	proof["priority_gate_dispatch"] = dispatched.get("ops") == [["handled", high], ["handle_client", high]]
	var low := {"allow": true, "kind": "packet", "priority": 0, "packet_class": "Low"}
	var dropped := state.source_net_handle_client_received_state(low, false, {}, {}, [], null, false)
	proof["low_priority_dropped"] = dropped.get("ops") == [["handled", low]] and dropped.get("packet_queue") == []
	var normal := {"allow": true, "kind": "packet", "priority": 1, "packet_class": "Normal"}
	var queued := state.source_net_handle_client_received_state(normal, false, {}, {"Normal": "lis"}, [], null, false)
	proof["normal_priority_queued"] = queued.get("packet_queue") == [normal] and queued.get("ops") == [["handled", normal], ["queue", normal]]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_NET_HANDLE_CLIENT_RECEIVED_PROOF " + JSON.stringify(proof))
	get_tree().quit()
