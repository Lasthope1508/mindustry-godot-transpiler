extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var ok := state.source_arc_net_provider_connect_client_state("example.com", 6567, "success_cb", "", null, true, "")
	proof["reset_before_daemon"] = ok.get("ops")[0] == ["client_udp_error_rate_reset"] and ok.get("ops")[1] == ["threads_daemon"]
	proof["stop_then_daemon_then_connect_order"] = ok.get("ops")[2] == ["client_stop"] and ok.get("ops")[3] == ["threads_daemon_named", "Net Client"] and ok.get("ops")[4][0] == "client_connect" and ok.get("run_ops") == [["client_run"]]
	proof["connect_5000_same_port_both_legs"] = ok.get("ops")[4] == ["client_connect", 5000, "example.com", 6567, 6567]
	proof["success_after_connect"] = ok.get("ops")[5] == ["success_run", "success_cb"] and ok.get("success_ran") == true and ok.get("error") == null and ok.get("handled") == false
	var handled := state.source_arc_net_provider_connect_client_state("example.com", 6567, "success_cb", "connect", "conn_err", true, "")
	proof["error_handled_when_connecting"] = handled.get("handled") == true and handled.get("error") == "conn_err" and handled.get("success_ran") == false and handled.get("ops").back() == ["net_handle_exception", "conn_err"]
	var swallowed := state.source_arc_net_provider_connect_client_state("example.com", 6567, "success_cb", "connect", "conn_err", false, "")
	proof["error_swallowed_when_not_connecting"] = swallowed.get("handled") == false and swallowed.get("error") == "conn_err" and not swallowed.get("ops").any(func(op): return op[0] == "net_handle_exception") and swallowed.get("success_ran") == false
	var closed := state.source_arc_net_provider_connect_client_state("example.com", 6567, "success_cb", "", null, true, "ClosedSelectorException")
	var other := state.source_arc_net_provider_connect_client_state("example.com", 6567, "success_cb", "", null, true, "run_err")
	proof["run_closed_selector_swallowed_other_handled"] = closed.get("run_handled") == false and closed.get("run_ops") == [["client_run"]] and other.get("run_handled") == true and other.get("run_ops") == [["client_run"], ["net_handle_exception", "run_err"]]
	var stop_fail := state.source_arc_net_provider_connect_client_state("example.com", 6567, "success_cb", "stop", "stop_err", true, "run_err")
	proof["stop_error_skips_daemon_and_success"] = stop_fail.get("run_ops") == [] and stop_fail.get("run_handled") == false and stop_fail.get("success_ran") == false and stop_fail.get("ops") == [["client_udp_error_rate_reset"], ["threads_daemon"], ["client_stop"], ["net_handle_exception", "stop_err"]]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_ARC_NET_PROVIDER_CONNECT_CLIENT_PROOF " + JSON.stringify(proof))
	get_tree().quit()
