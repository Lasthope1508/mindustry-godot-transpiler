extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_packets_connect_packet_write_state(146, "release", "bob", "en", "usid1", "uuid64", [1, 2, 3], 424242, true, 255, ["mod-a", "mod-b"])
	proof["ops_order"] = r0.get("ops") == [["i", 146], ["write_string", "release"], ["write_string", "bob"], ["write_string", "en"], ["write_string", "usid1"], ["decode_uuid", "uuid64"], ["b", [1, 2, 3]], ["crc32", "uuid64"], ["l", 424242], ["b", 1], ["i", 255], ["b", 2], ["write_string", "mod-a"], ["write_string", "mod-b"]]
	proof["version_build_not_field"] = r0.get("ops")[0] == ["i", 146]
	proof["mobile_byte"] = state.source_packets_connect_packet_write_state(0, null, null, null, null, "u", [], 0, false, 0, []).get("ops")[9] == ["b", 0] and r0.get("ops")[9] == ["b", 1]
	var many: Array = []
	many.resize(128)
	proof["mods_count_byte_wrap"] = state.source_packets_connect_packet_write_state(0, null, null, null, null, "u", [], 0, false, 0, many).get("mods_count_byte") == -128
	proof["mods_written_each"] = r0.get("ops").slice(12) == [["write_string", "mod-a"], ["write_string", "mod-b"]]
	proof["empty_mods"] = state.source_packets_connect_packet_write_state(0, null, null, null, null, "u", [], 0, false, 0, []).get("ops").size() == 12
	proof["crc_long_written"] = r0.get("ops")[8] == ["l", 424242] and r0.get("crc_value") == 424242
	proof["uuid_decoded_twice"] = r0.get("ops")[5] == ["decode_uuid", "uuid64"] and r0.get("ops")[7] == ["crc32", "uuid64"]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_PACKETS_CONNECT_PACKET_WRITE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
