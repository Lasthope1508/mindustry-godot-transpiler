extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_net_reset_state()
	proof["close_server_first"] = r0.get("ops")[0] == ["close_server"]
	proof["disconnect_no_reset_second"] = r0.get("ops")[1] == ["net_client_disconnect_no_reset"]
	proof["two_ops"] = r0.get("ops").size() == 2
	proof["order_pinned"] = r0.get("ops") == [["close_server"], ["net_client_disconnect_no_reset"]]
	proof["no_extra_ops"] = not r0.get("ops").has(["provider_dispose"])
	proof["ops_only_key"] = r0.keys() == ["ops"]
	proof["fresh_array_each_call"] = not is_same(r0.get("ops"), state.source_net_reset_state().get("ops"))
	proof["deterministic"] = state.source_net_reset_state() == r0
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_NET_RESET_PROOF " + JSON.stringify(proof))
	get_tree().quit()
