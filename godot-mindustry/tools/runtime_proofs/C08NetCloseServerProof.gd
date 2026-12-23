extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r := state.source_net_close_server_state(["a", "b", "c"])
	var empty := state.source_net_close_server_state([])
	proof["kick_each_first"] = r.get("ops")[0] == ["call_kick", "a", "server_close"] and r.get("ops")[2] == ["call_kick", "c", "server_close"]
	proof["kick_reason_server_close"] = r.get("ops")[1][2] == "server_close"
	proof["provider_close_last"] = r.get("ops")[3] == ["provider_close_server"] and r.get("ops").size() == 4
	proof["fields_cleared"] = r.get("server") == false and r.get("active") == false
	proof["empty_still_closes"] = empty.get("ops") == [["provider_close_server"]] and empty.get("server") == false
	proof["order_preserved"] = r.get("ops")[0][1] == "a" and r.get("ops")[1][1] == "b" and r.get("ops")[2][1] == "c"
	proof["kicked_count"] = r.get("kicked_count") == 3 and empty.get("kicked_count") == 0
	proof["single_connection"] = state.source_net_close_server_state(["x"]).get("ops") == [["call_kick", "x", "server_close"], ["provider_close_server"]]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_NET_CLOSE_SERVER_PROOF " + JSON.stringify(proof))
	get_tree().quit()
