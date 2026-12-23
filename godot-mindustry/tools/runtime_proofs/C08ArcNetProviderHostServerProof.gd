extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r0 := state.source_arc_net_provider_host_server_state(6567, "", "")
	var r1 := state.source_arc_net_provider_host_server_state(6567, "IOException", "")
	var r2 := state.source_arc_net_provider_host_server_state(6567, "", "ClosedSelectorException")
	var r3 := state.source_arc_net_provider_host_server_state(6567, "", "RuntimeException")
	proof["clear_before_bind"] = r0.get("ops")[0] == ["connections_clear"] and r0.get("ops")[1][0] == "server_bind"
	proof["bind_same_port_twice"] = r0.get("ops")[1] == ["server_bind", 6567, 6567]
	proof["daemon_thread_started"] = r0.get("thread_started") == true and r0.get("ops").has(["thread_set_daemon", true]) and r0.get("ops").has(["thread_start"])
	proof["bind_error_no_thread"] = r1.get("error") == "IOException" and r1.get("thread_started") == false and r1.get("ops").size() == 2 and r1.get("run_error_handling") == "not_started"
	proof["closed_selector_swallowed"] = r2.get("run_error_handling") == "swallowed" and r2.get("error") == null
	proof["other_run_error_throws"] = r3.get("run_error_handling") == "throw_app_exception"
	proof["thread_name"] = r0.get("ops").has(["thread_create", "Net Server"])
	proof["fresh_ops_each_call"] = not is_same(r0.get("ops"), state.source_arc_net_provider_host_server_state(6567, "", "").get("ops"))
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_ARC_NET_PROVIDER_HOST_SERVER_PROOF " + JSON.stringify(proof))
	get_tree().quit()
