extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_net_ping_host_state("example.com", 6567, "valid-a", "failed-a")
	proof["submit_wraps_provider"] = r0.get("ops") == [["ping_executor_submit", ["provider_ping_host", "example.com", 6567, "valid-a", "failed-a"]]]
	proof["address_passthrough"] = r0.get("ops")[0][1][1] == "example.com"
	proof["port_passthrough"] = r0.get("ops")[0][1][2] == 6567
	proof["zero_port"] = state.source_net_ping_host_state("h", 0, null, null).get("ops")[0][1][2] == 0
	proof["negative_port"] = state.source_net_ping_host_state("h", -1, null, null).get("ops")[0][1][2] == -1
	proof["null_callbacks"] = state.source_net_ping_host_state("h", 1, null, null).get("ops") == [["ping_executor_submit", ["provider_ping_host", "h", 1, null, null]]]
	proof["order_pinned"] = r0.get("ops")[0][0] == "ping_executor_submit" and r0.get("ops")[0][1][0] == "provider_ping_host"
	proof["single_op"] = r0.get("ops").size() == 1 and r0.keys() == ["ops"]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_NET_PING_HOST_PROOF " + JSON.stringify(proof))
	get_tree().quit()
