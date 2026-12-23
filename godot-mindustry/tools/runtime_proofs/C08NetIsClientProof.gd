extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	proof["active_client_true"] = state.source_net_is_client_state(false, true).get("client") == true
	proof["active_server_false"] = state.source_net_is_client_state(true, true).get("client") == false
	proof["inactive_client_false"] = state.source_net_is_client_state(false, false).get("client") == false
	proof["inactive_server_false"] = state.source_net_is_client_state(true, false).get("client") == false
	var combos := [[false, true, true], [true, true, false], [false, false, false], [true, false, false]]
	var ok := true
	for c in combos:
		ok = ok and state.source_net_is_client_state(c[0], c[1]).get("client") == c[2]
	proof["truth_table"] = ok
	proof["bool_type"] = typeof(state.source_net_is_client_state(false, true).get("client")) == TYPE_BOOL
	proof["result_shape"] = state.source_net_is_client_state(false, true).keys() == ["client"]
	proof["idempotent"] = state.source_net_is_client_state(false, true) == state.source_net_is_client_state(false, true)
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_NET_IS_CLIENT_PROOF " + JSON.stringify(proof))
	get_tree().quit()
