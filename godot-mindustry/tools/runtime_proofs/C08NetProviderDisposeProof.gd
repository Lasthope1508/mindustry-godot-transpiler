extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_net_provider_dispose_state()
	proof["disconnect_client_first"] = r0.get("ops")[0] == ["disconnect_client"]
	proof["close_server_second"] = r0.get("ops")[1] == ["close_server"]
	proof["two_ops"] = r0.get("ops").size() == 2
	proof["order_pinned"] = r0.get("ops") == [["disconnect_client"], ["close_server"]]
	proof["ops_only_key"] = r0.keys() == ["ops"]
	proof["deterministic"] = state.source_net_provider_dispose_state() == r0
	proof["fresh_array_each_call"] = not is_same(r0.get("ops"), state.source_net_provider_dispose_state().get("ops"))
	proof["no_provider_op"] = not r0.get("ops").has(["provider_dispose"])
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_NET_PROVIDER_DISPOSE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
