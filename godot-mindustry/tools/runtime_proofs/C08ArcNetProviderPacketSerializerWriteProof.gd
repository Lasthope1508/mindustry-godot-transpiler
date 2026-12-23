extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_arc_net_provider_packet_serializer_write_state("raw", "rawbuf", 12, null, 0, null, "", 0, 0, false, 0, 3, -1, "")
	var r0b := state.source_arc_net_provider_packet_serializer_write_state("framework", null, 0, "ping", 6, null, "", 0, 0, false, 0, 3, -1, "")
	proof["raw_and_framework"] = r0.get("ops") == [["put_raw", "rawbuf"]] and r0.get("final_position") == 15 and r0b.get("ops") == [["put_byte", -2], ["write_framework", "ping"]] and r0b.get("final_position") == 10
	var r1 := state.source_arc_net_provider_packet_serializer_write_state("other", null, 0, null, 0, null, "class X", 0, 0, false, 0, 0, -1, "")
	var r1b := state.source_arc_net_provider_packet_serializer_write_state("packet", null, 0, null, 0, "pkt", "class P", -1, 10, false, 0, 0, -1, "")
	proof["non_packet_and_unknown_throw"] = r1.get("error") == "RuntimeException: All sent objects must extend Packet! Class: class X" and r1.get("ops") == [] and r1b.get("error") == "ArcRuntimeException: Unknown packet type: class P" and r1b.get("ops") == []
	var r2 := state.source_arc_net_provider_packet_serializer_write_state("packet", null, 0, null, 0, "pkt", "class P", 5, 35, false, 0, 0, -1, "")
	proof["small_packet_direct"] = r2.get("ops") == [["put_byte", 5], ["pack_write", "pkt"], ["put_short", 35], ["put_byte", 0], ["put_bytes", 35]] and r2.get("final_position") == 39 and r2.get("length") == 35
	var r3 := state.source_arc_net_provider_packet_serializer_write_state("packet", null, 0, null, 0, "pkt", "class P", 5, 36, false, 20, 0, -1, "")
	proof["length_36_compresses"] = r3.get("ops")[3] == ["put_byte", 1] and r3.get("ops")[4] == ["compress", 36, 20] and r3.get("final_position") == 24
	var r4 := state.source_arc_net_provider_packet_serializer_write_state("packet", null, 0, null, 0, "pkt", "class P", 5, 1000, false, 400, 2, -1, "")
	proof["large_packet_compressed"] = r4.get("ops")[2] == ["put_short", 1000] and r4.get("ops")[4] == ["compress", 1000, 400] and r4.get("final_position") == 406
	var r5 := state.source_arc_net_provider_packet_serializer_write_state("packet", null, 0, null, 0, "chunk", "class C", 7, 1000, true, 0, 0, -1, "")
	proof["stream_chunk_always_direct"] = r5.get("ops")[3] == ["put_byte", 0] and r5.get("ops")[4] == ["put_bytes", 1000] and r5.get("final_position") == 1004
	var r6 := state.source_arc_net_provider_packet_serializer_write_state("packet", null, 0, null, 0, "pkt", "class P", 5, 40000, false, 0, 0, -1, "")
	proof["short_length_overflow_throws"] = r6.get("length") == -25536 and r6.get("ops")[3] == ["put_byte", 0] and r6.get("error") == "IndexOutOfBoundsException" and r6.get("final_position") == null
	var r7 := state.source_arc_net_provider_packet_serializer_write_state("packet", null, 0, null, 0, "pkt", "class P", 5, 1000, false, 400, 0, 4, "BufferOverflowException")
	proof["throw_truncates"] = r7.get("ops").size() == 5 and r7.get("error") == "BufferOverflowException" and r7.get("final_position") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_ARC_NET_PROVIDER_PACKET_SERIALIZER_WRITE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
