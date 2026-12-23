extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r0 := state.source_arc_net_provider_arc_connection_close_state(true)
	var r1 := state.source_arc_net_provider_arc_connection_close_state(false)
	proof["connected_closes"] = r0.get("ops").size() == 1
	proof["closed_reason"] = r0.get("ops") == [["connection_close", "closed"]]
	proof["connected_flag"] = r0.get("closed") == true
	proof["disconnected_noop"] = r1.get("ops") == []
	proof["disconnected_flag"] = r1.get("closed") == false
	proof["empty_ops_when_disconnected"] = r1.get("ops").size() == 0
	proof["deterministic"] = state.source_arc_net_provider_arc_connection_close_state(true) == r0
	proof["fresh_ops_each_call"] = not is_same(r0.get("ops"), state.source_arc_net_provider_arc_connection_close_state(true).get("ops"))
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_ARC_NET_PROVIDER_ARC_CONNECTION_CLOSE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
