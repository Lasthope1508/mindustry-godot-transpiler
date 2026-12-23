extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r0 := state.source_arc_net_provider_dispose_state("")
	var r1 := state.source_arc_net_provider_dispose_state("IOException")
	var r2 := state.source_arc_net_provider_dispose_state("IllegalStateException")
	proof["op_order"] = r0.get("ops") == [["disconnect_client"], ["close_server"], ["client_dispose"]]
	proof["three_ops"] = r0.get("ops").size() == 3
	proof["io_swallowed"] = r1.get("io_swallowed") == true
	proof["io_error_null"] = r1.get("error") == null
	proof["other_error_propagates"] = r2.get("error") == "IllegalStateException"
	proof["no_swallow_other"] = r2.get("io_swallowed") == false and r0.get("io_swallowed") == false
	proof["deterministic"] = state.source_arc_net_provider_dispose_state("") == r0
	proof["fresh_ops_each_call"] = not is_same(r0.get("ops"), state.source_arc_net_provider_dispose_state("").get("ops"))
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_ARC_NET_PROVIDER_DISPOSE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
