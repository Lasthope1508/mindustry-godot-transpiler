extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var loaded := state.source_net_set_client_loaded_state(true, ["pkt-a", "pkt-b"])
	var unloaded := state.source_net_set_client_loaded_state(false, ["pkt-a", "pkt-b"])
	proof["loaded_handles_all"] = loaded.get("ops") == [["handle_client_received", "pkt-a"], ["handle_client_received", "pkt-b"], ["packet_queue_clear"]]
	proof["handle_order"] = loaded.get("ops")[0][1] == "pkt-a" and loaded.get("ops")[1][1] == "pkt-b"
	proof["clear_after_handle"] = loaded.get("ops")[2] == ["packet_queue_clear"]
	proof["unloaded_drops_queue"] = unloaded.get("ops") == [["packet_queue_clear"]] and unloaded.get("handled_count") == 0
	proof["queue_empty_after"] = loaded.get("packet_queue") == [] and unloaded.get("packet_queue") == []
	proof["client_loaded_flag"] = loaded.get("client_loaded") == true and unloaded.get("client_loaded") == false
	proof["empty_queue_loaded"] = state.source_net_set_client_loaded_state(true, []).get("ops") == [["packet_queue_clear"]]
	proof["handled_count"] = loaded.get("handled_count") == 2
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_NET_SET_CLIENT_LOADED_PROOF " + JSON.stringify(proof))
	get_tree().quit()
