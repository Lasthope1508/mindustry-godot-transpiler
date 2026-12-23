extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_net_dispose_state()
	proof["provider_dispose_op"] = r0.get("ops") == [["provider_dispose"]]
	proof["server_cleared"] = r0.get("server") == false
	proof["active_cleared"] = r0.get("active") == false
	proof["single_op"] = r0.get("ops").size() == 1
	proof["three_keys"] = r0.keys() == ["ops", "server", "active"]
	proof["deterministic"] = state.source_net_dispose_state() == r0
	proof["fresh_ops_each_call"] = not is_same(r0.get("ops"), state.source_net_dispose_state().get("ops"))
	proof["no_close_server_op"] = not r0.get("ops").has(["close_server"])
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_NET_DISPOSE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
