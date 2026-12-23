extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var idb := [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
	var r0 := state.source_packets_connect_packet_read_state(146, "release", "bob", "en", "usid1", idb, 1, 255, 2, ["mod-a", "mod-b"])
	proof["fields_assigned"] = r0.get("version") == 146 and r0.get("version_type") == "release" and r0.get("name") == "bob" and r0.get("locale") == "en" and r0.get("usid") == "usid1" and r0.get("color") == 255 and r0.get("error") == null
	proof["ops_order_no_crc_read"] = r0.get("ops") == [["i"], ["read_string"], ["read_string"], ["read_string"], ["read_string"], ["b", 16], ["b"], ["i"], ["b"], ["read_string"], ["read_string"]]
	proof["uuid_base64_of_16"] = r0.get("uuid") == Marshalls.raw_to_base64(PackedByteArray(idb))
	proof["mobile_exactly_one"] = r0.get("mobile") == true and state.source_packets_connect_packet_read_state(0, null, null, null, null, idb, 2, 0, 0, []).get("mobile") == false and state.source_packets_connect_packet_read_state(0, null, null, null, null, idb, 0, 0, 0, []).get("mobile") == false
	proof["mods_read_in_order"] = r0.get("mods") == ["mod-a", "mod-b"]
	proof["zero_mods"] = state.source_packets_connect_packet_read_state(0, null, null, null, null, idb, 0, 0, 0, []).get("mods") == []
	var r6 := state.source_packets_connect_packet_read_state(9, "v", "n", "l", "u", idb, 1, 7, -128, [])
	proof["negative_total_mods_throws"] = r6.get("error") == "NegativeArraySizeException" and r6.get("mods") == []
	proof["fields_kept_on_throw"] = r6.get("version") == 9 and r6.get("name") == "n" and r6.get("mobile") == true and r6.get("color") == 7
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_PACKETS_CONNECT_PACKET_READ_PROOF " + JSON.stringify(proof))
	get_tree().quit()
