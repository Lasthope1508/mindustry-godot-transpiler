extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	proof["key_1"] = state.source_packets_stream_chunk_allow_state(true).get("allow") == false
	proof["key_2"] = state.source_packets_stream_chunk_allow_state(false).get("allow") == true
	proof["key_3"] = typeof(state.source_packets_stream_chunk_allow_state(true).get("allow")) == TYPE_BOOL
	proof["key_4"] = state.source_packets_stream_chunk_allow_state(false).size() == 1
	proof["key_5"] = state.source_packets_stream_chunk_allow_state(true).has("allow")
	proof["key_6"] = state.source_packets_stream_chunk_allow_state(true).get("allow") != state.source_packets_stream_chunk_allow_state(false).get("allow")
	proof["key_7"] = state.source_packets_stream_chunk_allow_state(false) == state.source_packets_stream_chunk_allow_state(false)
	proof["key_8"] = state.source_packets_stream_chunk_allow_state(true).values() == [false]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_PACKETS_STREAM_CHUNK_ALLOW_PROOF " + JSON.stringify(proof))
	get_tree().quit()
