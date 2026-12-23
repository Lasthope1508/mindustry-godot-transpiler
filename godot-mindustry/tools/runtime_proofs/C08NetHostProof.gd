extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var ok := state.source_net_host_state(6567, false)
	var thrown := state.source_net_host_state(6567, true)
	proof["provider_op_first"] = ok.get("ops")[0] == ["provider_host_server", 6567]
	proof["active_server_set"] = ok.get("active") == true and ok.get("server") == true
	proof["run_task_60"] = ok.get("ops")[1][0] == "run_task" and ok.get("ops")[1][1] == 60.0
	proof["rpc_op_last"] = ok.get("ops")[1][2] == "platform_update_rpc" and ok.get("ops").size() == 2
	proof["throw_skips_fields"] = thrown.get("active") == null and thrown.get("server") == null and thrown.get("error") == "io_exception"
	proof["throw_skips_run_task"] = thrown.get("ops") == [["provider_host_server", 6567]]
	proof["port_passthrough"] = state.source_net_host_state(0, false).get("ops")[0][1] == 0 and state.source_net_host_state(-1, false).get("ops")[0][1] == -1
	proof["error_null_on_success"] = ok.get("error") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_NET_HOST_PROOF " + JSON.stringify(proof))
	get_tree().quit()
