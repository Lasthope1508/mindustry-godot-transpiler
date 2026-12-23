extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_net_discover_servers_state("cons-a", "done-a")
	proof["delegate_op"] = r0.get("ops") == [["provider_discover_servers", "cons-a", "done-a"]]
	proof["cons_passthrough"] = r0.get("ops")[0][1] == "cons-a"
	proof["done_passthrough"] = r0.get("ops")[0][2] == "done-a"
	proof["null_cons"] = state.source_net_discover_servers_state(null, "done-a").get("ops") == [["provider_discover_servers", null, "done-a"]]
	proof["null_done"] = state.source_net_discover_servers_state("cons-a", null).get("ops") == [["provider_discover_servers", "cons-a", null]]
	proof["both_null"] = state.source_net_discover_servers_state(null, null).get("ops") == [["provider_discover_servers", null, null]]
	proof["order_pinned"] = r0.get("ops")[0][0] == "provider_discover_servers" and r0.get("ops")[0].size() == 3
	proof["single_op"] = r0.get("ops").size() == 1 and r0.keys() == ["ops"]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_NET_DISCOVER_SERVERS_PROOF " + JSON.stringify(proof))
	get_tree().quit()
