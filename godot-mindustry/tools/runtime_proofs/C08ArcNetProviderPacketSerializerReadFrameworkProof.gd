extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_arc_net_provider_packet_serializer_read_framework_state(0, 123456, 1, 0, 10, -1, "")
	proof["ping_reply"] = r0.get("ops") == [["get_byte", 0], ["get_int", 123456], ["get_byte", 1]] and r0.get("result") == {"kind": "ping", "id": 123456, "is_reply": true, "singleton": false} and r0.get("final_position") == 16 and r0.get("error") == null
	var r1 := state.source_arc_net_provider_packet_serializer_read_framework_state(0, -1, 0, 0, 0, -1, "")
	var r1b := state.source_arc_net_provider_packet_serializer_read_framework_state(0, 7, 2, 0, 0, -1, "")
	var r1c := state.source_arc_net_provider_packet_serializer_read_framework_state(0, 7, -1, 0, 0, -1, "")
	proof["is_reply_only_byte_1"] = r1.get("result").get("is_reply") == false and r1b.get("result").get("is_reply") == false and r1c.get("result").get("is_reply") == false
	var r2 := state.source_arc_net_provider_packet_serializer_read_framework_state(1, 0, 0, 0, 3, -1, "")
	var r2b := state.source_arc_net_provider_packet_serializer_read_framework_state(2, 0, 0, 0, 3, -1, "")
	proof["discover_keep_alive_singletons"] = r2.get("result") == {"kind": "discover_host", "singleton": true} and r2.get("final_position") == 4 and r2b.get("result") == {"kind": "keep_alive", "singleton": true} and r2b.get("ops") == [["get_byte", 2]]
	var r3 := state.source_arc_net_provider_packet_serializer_read_framework_state(3, 0, 0, 77, 0, -1, "")
	var r3b := state.source_arc_net_provider_packet_serializer_read_framework_state(4, 0, 0, -2147483648, 0, -1, "")
	proof["register_udp_tcp"] = r3.get("result") == {"kind": "register_udp", "connection_id": 77, "singleton": false} and r3.get("final_position") == 5 and r3b.get("result") == {"kind": "register_tcp", "connection_id": -2147483648, "singleton": false}
	var r4 := state.source_arc_net_provider_packet_serializer_read_framework_state(5, 0, 0, 0, 9, -1, "")
	var r4b := state.source_arc_net_provider_packet_serializer_read_framework_state(-2, 0, 0, 0, 9, -1, "")
	proof["unknown_id_throws"] = r4.get("error") == "RuntimeException: Unknown framework message!" and r4.get("result") == null and r4.get("final_position") == 10 and r4.get("ops") == [["get_byte", 5]] and r4b.get("error") == "RuntimeException: Unknown framework message!"
	var r5 := state.source_arc_net_provider_packet_serializer_read_framework_state(0, 2147483647, 1, 0, 0, -1, "")
	proof["ping_id_int32_bounds"] = r5.get("result").get("id") == 2147483647
	var r6 := state.source_arc_net_provider_packet_serializer_read_framework_state(3, 0, 0, 5, 2, 1, "BufferUnderflowException")
	proof["throw_truncates"] = r6.get("ops") == [["get_byte", 3], ["get_int", 5]] and r6.get("error") == "BufferUnderflowException" and r6.get("result") == null and r6.get("final_position") == null
	var r7 := state.source_arc_net_provider_packet_serializer_read_framework_state(1, 0, 0, 0, 0, 0, "BufferUnderflowException")
	proof["throw_first_byte"] = r7.get("ops") == [["get_byte", 1]] and r7.get("error") == "BufferUnderflowException" and r7.get("result") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_ARC_NET_PROVIDER_PACKET_SERIALIZER_READ_FRAMEWORK_PROOF " + JSON.stringify(proof))
	get_tree().quit()
