extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r0 := state.source_arc_net_provider_disconnect_client_state()
	proof["reset_before_close"] = r0.get("ops") == [["client_udp_error_rate_reset"], ["client_close"]]
	proof["two_ops"] = r0.get("ops").size() == 2
	proof["reset_flag"] = r0.get("udp_error_rate_reset") == true
	proof["closed_flag"] = r0.get("client_closed") == true
	proof["three_keys"] = r0.keys() == ["ops", "udp_error_rate_reset", "client_closed"]
	proof["deterministic"] = state.source_arc_net_provider_disconnect_client_state() == r0
	proof["fresh_ops_each_call"] = not is_same(r0.get("ops"), state.source_arc_net_provider_disconnect_client_state().get("ops"))
	proof["no_server_op"] = not r0.get("ops").has(["close_server"])
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_ARC_NET_PROVIDER_DISCONNECT_CLIENT_PROOF " + JSON.stringify(proof))
	get_tree().quit()
