extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var client := state.source_net_disconnect_state(true, false, ["s1", "s2"])
	var server := state.source_net_disconnect_state(true, true, [])
	var idle := state.source_net_disconnect_state(false, false, ["s1"])
	proof["log_when_active_client"] = client.get("ops")[0] == ["log_info", "Disconnecting."]
	proof["no_log_when_server"] = server.get("ops") == [["provider_disconnect_client"]]
	proof["no_log_when_inactive"] = idle.get("ops")[0] == ["provider_disconnect_client"]
	proof["provider_before_stream_close"] = client.get("ops")[1] == ["provider_disconnect_client"] and client.get("ops")[2] == ["stream_close", "s1"]
	proof["streams_closed_each"] = client.get("ops")[3] == ["stream_close", "s2"] and client.get("ops").size() == 4
	proof["fields_cleared"] = client.get("server") == false and client.get("active") == false and idle.get("active") == false
	proof["current_stream_null"] = client.get("current_stream") == null
	proof["streams_map_kept"] = client.get("stream_count") == 2 and idle.get("stream_count") == 1
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_NET_DISCONNECT_PROOF " + JSON.stringify(proof))
	get_tree().quit()
