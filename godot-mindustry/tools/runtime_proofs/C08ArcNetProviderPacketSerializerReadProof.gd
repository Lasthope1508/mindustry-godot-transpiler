extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_arc_net_provider_packet_serializer_read_state(0, 0, 5, null, "pkt", "class P", true, true, 10, 0, 10, -1, "")
	proof["zero_limit_null"] = r0.get("result") == null and r0.get("ops") == [] and r0.get("error") == null
	var r1 := state.source_arc_net_provider_packet_serializer_read_state(9, 0, -2, "fw-result", null, "", false, false, 0, 0, 0, -1, "")
	proof["framework_minus_two"] = r1.get("ops") == [["read_framework"]] and r1.get("result") == "fw-result"
	var r2 := state.source_arc_net_provider_packet_serializer_read_state(20, 0, 5, null, "pkt", "class P", false, true, 10, 0, 10, -1, "")
	proof["invalid_endpoint_throws"] = r2.get("error") == "RuntimeException: Invalid packet type for endpoint: class P" and r2.get("ops") == [["new_packet", 5], ["allow", true]] and r2.get("result") == null
	var r3 := state.source_arc_net_provider_packet_serializer_read_state(20, 0, 5, null, "pkt", "class P", true, false, 10, 0, 7, -1, "")
	proof["uncompressed_advance_by_read"] = r3.get("ops") == [["new_packet", 5], ["allow", false], ["get_short", 10], ["get_compression", 0], ["copy", 10], ["packet_read", "pkt", 10], ["advance", 7]] and r3.get("final_position") == 11 and r3.get("result") == "pkt"
	var r4 := state.source_arc_net_provider_packet_serializer_read_state(30, 0, 5, null, "pkt", "class P", true, true, 100, 1, 100, -1, "")
	proof["compressed_advance_to_limit"] = r4.get("ops")[4] == ["decompress", 26, 100] and r4.get("final_position") == 30 and r4.get("length") == 100
	var r5 := state.source_arc_net_provider_packet_serializer_read_state(40, 0, 5, null, "pkt", "class P", true, true, -1, 2, 0, -1, "")
	proof["unsigned_length_nonzero_compression"] = r5.get("length") == 65535 and r5.get("ops")[3] == ["get_compression", 2] and r5.get("ops")[4] == ["decompress", 36, 65535]
	var r6 := state.source_arc_net_provider_packet_serializer_read_state(20, 0, 99, null, null, "", true, true, 10, 0, 0, -1, "")
	proof["unknown_id_npe"] = r6.get("error") == "NullPointerException" and r6.get("ops") == [["new_packet", 99]]
	var r7 := state.source_arc_net_provider_packet_serializer_read_state(30, 0, 5, null, "pkt", "class P", true, true, 100, 1, 100, 4, "DataFormatException")
	proof["throw_truncates"] = r7.get("ops").size() == 5 and r7.get("error") == "DataFormatException" and r7.get("result") == null and r7.get("final_position") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_ARC_NET_PROVIDER_PACKET_SERIALIZER_READ_PROOF " + JSON.stringify(proof))
	get_tree().quit()
