extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var conn := {"has_connected": true}
	var fresh := {"has_connected": false}
	proof["allow_false_drops"] = state.source_net_handle_server_received_state(conn, {"allow": false, "priority": 2}, {}).get("ops") == []
	proof["not_connected_drops"] = state.source_net_handle_server_received_state(fresh, {"allow": true, "priority": 1, "packet_class": "P"}, {}).get("ops") == []
	var high := {"allow": true, "priority": 2, "packet_class": "P"}
	proof["high_priority_bypasses"] = state.source_net_handle_server_received_state(fresh, high, {}).get("ops") == [["handled", high], ["handle_server", fresh, high]]
	var pkt := {"allow": true, "priority": 1, "packet_class": "P"}
	proof["listener_dispatch"] = state.source_net_handle_server_received_state(conn, pkt, {"P": "lis"}).get("ops") == [["handled", pkt], ["listener", "P", conn, pkt]]
	proof["handle_server_fallback"] = state.source_net_handle_server_received_state(conn, pkt, {}).get("ops") == [["handled", pkt], ["handle_server", conn, pkt]]
	var validate := {"allow": true, "priority": 1, "packet_class": "P", "error": {"kind": "validate", "player": "pl", "message": "bad"}}
	var swallowed := state.source_net_handle_server_received_state(conn, validate, {})
	proof["validate_swallowed"] = swallowed.get("thrown") == "" and swallowed.get("ops") == [["handled", validate], ["debug", "pl", "bad"]]
	var wrapped := {"allow": true, "priority": 1, "packet_class": "P", "error": {"kind": "runtime", "cause_validate": true, "player": "pl2", "message": "worse"}}
	var wrapped_result := state.source_net_handle_server_received_state(conn, wrapped, {})
	proof["wrapped_validate_swallowed"] = wrapped_result.get("thrown") == "" and wrapped_result.get("ops")[1] == ["debug", "pl2", "worse"]
	var boom := {"allow": true, "priority": 1, "packet_class": "P", "error": {"kind": "runtime", "cause_validate": false}}
	var rethrown := state.source_net_handle_server_received_state(conn, boom, {})
	proof["runtime_rethrown"] = rethrown.get("thrown") == "RuntimeException" and rethrown.get("ops") == [["handled", boom]]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_NET_HANDLE_SERVER_RECEIVED_PROOF " + JSON.stringify(proof))
	get_tree().quit()
