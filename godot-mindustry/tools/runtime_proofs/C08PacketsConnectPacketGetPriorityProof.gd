extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	proof["key_1"] = state.source_packets_connect_packet_get_priority_state().get("priority") == 2
	proof["key_2"] = typeof(state.source_packets_connect_packet_get_priority_state().get("priority")) == TYPE_INT
	proof["key_3"] = state.source_packets_connect_packet_get_priority_state().size() == 1
	proof["key_4"] = state.source_packets_connect_packet_get_priority_state().has("priority")
	proof["key_5"] = state.source_packets_connect_packet_get_priority_state().get("priority") != 1
	proof["key_6"] = state.source_packets_connect_packet_get_priority_state().get("priority") > 0
	proof["key_7"] = state.source_packets_connect_packet_get_priority_state() == state.source_packets_connect_packet_get_priority_state()
	proof["key_8"] = state.source_packets_connect_packet_get_priority_state().get("priority") == 1 + 1
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_PACKETS_CONNECT_PACKET_GET_PRIORITY_PROOF " + JSON.stringify(proof))
	get_tree().quit()
