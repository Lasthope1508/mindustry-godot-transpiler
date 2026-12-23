extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_arc_net_provider_packet_serializer_write_framework_state("ping", 123456, true, 0, 10, -1, "")
	proof["ping_reply"] = r0.get("ops") == [["put_byte", 0], ["put_int", 123456], ["put_byte", 1]] and r0.get("written") == 6 and r0.get("final_position") == 16 and r0.get("error") == null
	var r1 := state.source_arc_net_provider_packet_serializer_write_framework_state("ping", -1, false, 0, 0, -1, "")
	proof["ping_not_reply"] = r1.get("ops") == [["put_byte", 0], ["put_int", -1], ["put_byte", 0]] and r1.get("written") == 6
	var r2 := state.source_arc_net_provider_packet_serializer_write_framework_state("discover_host", 0, false, 0, 3, -1, "")
	var r2b := state.source_arc_net_provider_packet_serializer_write_framework_state("keep_alive", 0, false, 0, 3, -1, "")
	proof["discover_and_keep_alive"] = r2.get("ops") == [["put_byte", 1]] and r2.get("written") == 1 and r2.get("final_position") == 4 and r2b.get("ops") == [["put_byte", 2]] and r2b.get("written") == 1
	var r3 := state.source_arc_net_provider_packet_serializer_write_framework_state("register_udp", 0, false, 77, 0, -1, "")
	var r3b := state.source_arc_net_provider_packet_serializer_write_framework_state("register_tcp", 0, false, -2147483648, 0, -1, "")
	proof["register_udp_tcp"] = r3.get("ops") == [["put_byte", 3], ["put_int", 77]] and r3.get("written") == 5 and r3b.get("ops") == [["put_byte", 4], ["put_int", -2147483648]] and r3b.get("written") == 5
	var r4 := state.source_arc_net_provider_packet_serializer_write_framework_state("other", 0, false, 0, 9, -1, "")
	var r4b := state.source_arc_net_provider_packet_serializer_write_framework_state("null", 0, false, 0, 9, -1, "")
	proof["unknown_kind_silent_noop"] = r4.get("ops") == [] and r4.get("written") == 0 and r4.get("error") == null and r4.get("final_position") == 9 and r4b.get("ops") == [] and r4b.get("error") == null
	var r5 := state.source_arc_net_provider_packet_serializer_write_framework_state("ping", 2147483647, true, 0, 0, -1, "")
	proof["ping_id_int32_bounds"] = r5.get("ops")[1] == ["put_int", 2147483647]
	var r6 := state.source_arc_net_provider_packet_serializer_write_framework_state("register_udp", 0, false, 5, 2, 1, "BufferOverflowException")
	proof["throw_truncates"] = r6.get("ops") == [["put_byte", 3], ["put_int", 5]] and r6.get("error") == "BufferOverflowException" and r6.get("final_position") == null and r6.get("written") == null
	var r7 := state.source_arc_net_provider_packet_serializer_write_framework_state("keep_alive", 0, false, 0, 0, 0, "BufferOverflowException")
	proof["throw_first_byte"] = r7.get("ops") == [["put_byte", 2]] and r7.get("error") == "BufferOverflowException"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_ARC_NET_PROVIDER_PACKET_SERIALIZER_WRITE_FRAMEWORK_PROOF " + JSON.stringify(proof))
	get_tree().quit()
