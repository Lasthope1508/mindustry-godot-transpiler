extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	proof["key_1"] = state.source_packets_asset_stream_incremental_state().get("incremental") == true
	proof["key_2"] = typeof(state.source_packets_asset_stream_incremental_state().get("incremental")) == TYPE_BOOL
	proof["key_3"] = state.source_packets_asset_stream_incremental_state().size() == 1
	proof["key_4"] = state.source_packets_asset_stream_incremental_state().has("incremental")
	proof["key_5"] = state.source_packets_asset_stream_incremental_state().get("incremental") != false
	proof["key_6"] = not state.source_packets_asset_stream_incremental_state().get("incremental") == false
	proof["key_7"] = state.source_packets_asset_stream_incremental_state() == state.source_packets_asset_stream_incremental_state()
	proof["key_8"] = state.source_packets_asset_stream_incremental_state().values() == [true]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_PACKETS_ASSET_STREAM_INCREMENTAL_PROOF " + JSON.stringify(proof))
	get_tree().quit()
