extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var host := {"name": "direct", "port": 6567}
	var ok := state.source_arc_net_provider_ping_host_state("example.com", 6567, 6567, {"host": host}, [], "valid_cb", "invalid_cb")
	proof["direct_success_posts_valid"] = ok.get("posted") == "valid" and ok.get("host") == host and ok.get("ops") == [["ping_host_impl", "example.com", 6567], ["post_valid", "valid_cb", host]]
	proof["direct_success_no_srv"] = not ok.get("ops").any(func(op): return op[0] == "srv_records")
	var wrong := state.source_arc_net_provider_ping_host_state("example.com", 1234, 6567, {"error": "orig"}, [{"target": "t", "port": 1, "result": {"host": host}}], "valid_cb", "invalid_cb")
	proof["wrong_port_no_srv_invalid_original"] = wrong.get("posted") == "invalid" and wrong.get("error") == "orig" and wrong.get("ops") == [["ping_host_impl", "example.com", 1234], ["post_invalid", "invalid_cb", "orig"]]
	var srv_host := {"name": "srv", "port": 7000}
	var first := state.source_arc_net_provider_ping_host_state("example.com", 6567, 6567, {"error": "orig"}, [{"target": "a.example", "port": 7000, "result": {"host": srv_host}}, {"target": "b.example", "port": 7001, "result": {"host": host}}], "valid_cb", "invalid_cb")
	proof["srv_first_record_success_returns"] = first.get("posted") == "valid" and first.get("host") == srv_host and first.get("ops").size() == 4 and first.get("ops")[3] == ["post_valid", "valid_cb", srv_host]
	var second := state.source_arc_net_provider_ping_host_state("example.com", 6567, 6567, {"error": "orig"}, [{"target": "a.example", "port": 7000, "result": {"error": "rec_err"}}, {"target": "b.example", "port": 7001, "result": {"host": srv_host}}], "valid_cb", "invalid_cb")
	proof["srv_record_fail_then_success"] = second.get("posted") == "valid" and second.get("host") == srv_host and second.get("ops")[2] == ["ping_host_impl", "a.example", 7000] and second.get("ops")[3] == ["ping_host_impl", "b.example", 7001]
	var all_fail := state.source_arc_net_provider_ping_host_state("example.com", 6567, 6567, {"error": "orig"}, [{"target": "a.example", "port": 7000, "result": {"error": "rec_err"}}], "valid_cb", "invalid_cb")
	proof["srv_all_fail_invalid_original_error"] = all_fail.get("posted") == "invalid" and all_fail.get("error") == "orig" and all_fail.get("ops")[3] == ["post_invalid", "invalid_cb", "orig"]
	proof["srv_query_name_prefixed"] = all_fail.get("ops")[1] == ["srv_records", "_mindustry._tcp.example.com"]
	proof["callbacks_posted_once"] = ok.get("ops").filter(func(op): return op[0].begins_with("post_")).size() == 1 and all_fail.get("ops").filter(func(op): return op[0].begins_with("post_")).size() == 1 and wrong.get("ops").filter(func(op): return op[0].begins_with("post_")).size() == 1
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_ARC_NET_PROVIDER_PING_HOST_PROOF " + JSON.stringify(proof))
	get_tree().quit()
