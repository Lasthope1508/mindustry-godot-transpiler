extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r0 := state.source_arc_net_provider_close_server_state()
	proof["clear_before_submit"] = r0.get("ops") == [["connections_clear"], ["submit_server_stop"]]
	proof["two_ops"] = r0.get("ops").size() == 2
	proof["connections_empty"] = r0.get("connections") == []
	proof["stop_submitted"] = r0.get("stop_submitted") == true
	proof["async_not_direct_stop"] = not r0.get("ops").has(["server_stop"])
	proof["three_keys"] = r0.keys() == ["ops", "connections", "stop_submitted"]
	proof["deterministic"] = state.source_arc_net_provider_close_server_state() == r0
	proof["fresh_each_call"] = not is_same(r0.get("ops"), state.source_arc_net_provider_close_server_state().get("ops")) and not is_same(r0.get("connections"), state.source_arc_net_provider_close_server_state().get("connections"))
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_ARC_NET_PROVIDER_CLOSE_SERVER_PROOF " + JSON.stringify(proof))
	get_tree().quit()
