extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _pkt(address: String, is_local: bool, now_millis: int, result: Dictionary, post_error: String = "") -> Dictionary:
	return {"address": address, "is_local": is_local, "now_millis": now_millis, "data": [1, 2], "read_result": result, "post_error": post_error}


func _ready() -> void:
	var proof: Dictionary = {}
	var host_a := {"name": "a", "port": 6567}
	var host_b := {"name": "b", "port": 6568}
	var basic := state.source_arc_net_provider_discover_servers_state("cb", "done_cb", 6567, "239.0.0.1", 6568, 1000, [_pkt("1.2.3.4", false, 1250, {"host": host_a})])
	proof["discover_args_3000_multicast"] = basic.get("ops")[0] == ["time_millis", 1000] and basic.get("ops")[1] == ["discover_hosts", 6567, "239.0.0.1", 6568, 3000]
	proof["post_before_found_add"] = basic.get("ops")[2] == ["read_server_data", 250, "1.2.3.4", [1, 2]] and basic.get("ops")[3] == ["post_callback", "cb", host_a] and basic.get("ops")[4] == ["found_addresses_add", "1.2.3.4"] and basic.get("found_addresses") == ["1.2.3.4"] and basic.get("posted_hosts") == [host_a]
	var dup := state.source_arc_net_provider_discover_servers_state("cb", "done_cb", 6567, "g", 1, 0, [_pkt("1.2.3.4", false, 10, {"host": host_a}), _pkt("1.2.3.4", false, 20, {"host": host_b})])
	proof["dedupe_same_address"] = dup.get("deduped_count") == 1 and dup.get("posted_hosts") == [host_a] and dup.get("ops").any(func(op): return op == ["packet_deduped", "1.2.3.4"])
	var both_local := state.source_arc_net_provider_discover_servers_state("cb", "done_cb", 6567, "g", 1, 0, [_pkt("127.0.0.1", true, 10, {"host": host_a}), _pkt("192.168.1.5", true, 20, {"host": host_b})])
	proof["dedupe_both_local_different_address"] = both_local.get("deduped_count") == 1 and both_local.get("found_addresses") == ["127.0.0.1"] and both_local.get("posted_hosts") == [host_a]
	var one_local := state.source_arc_net_provider_discover_servers_state("cb", "done_cb", 6567, "g", 1, 0, [_pkt("127.0.0.1", true, 10, {"host": host_a}), _pkt("8.8.8.8", false, 20, {"host": host_b}), _pkt("9.9.9.9", true, 30, {"host": host_b})])
	proof["one_local_not_deduped"] = one_local.get("found_addresses") == ["127.0.0.1", "8.8.8.8"] and one_local.get("deduped_count") == 1 and one_local.get("posted_hosts") == [host_a, host_b]
	var retry := state.source_arc_net_provider_discover_servers_state("cb", "done_cb", 6567, "g", 1, 100, [_pkt("1.2.3.4", false, 110, {"error": "parse_err"}), _pkt("1.2.3.4", false, 160, {"host": host_a})])
	proof["parse_error_printed_and_retry_succeeds"] = retry.get("error_count") == 1 and retry.get("ops").any(func(op): return op == ["print_stack_trace", "parse_err"]) and retry.get("found_addresses") == ["1.2.3.4"] and retry.get("posted_hosts") == [host_a] and retry.get("deduped_count") == 0
	var post_retry := state.source_arc_net_provider_discover_servers_state("cb", "done_cb", 6567, "g", 1, 0, [_pkt("1.2.3.4", false, 10, {"host": host_a}, "post_err"), _pkt("1.2.3.4", false, 20, {"host": host_a})])
	proof["post_error_not_added_then_retry"] = post_retry.get("error_count") == 1 and post_retry.get("found_addresses") == ["1.2.3.4"] and post_retry.get("posted_hosts") == [host_a] and post_retry.get("ops").filter(func(op): return op[0] == "found_addresses_add").size() == 1
	proof["done_posted_last_ping_elapsed"] = basic.get("ops").back() == ["post_done", "done_cb"] and retry.get("ops").filter(func(op): return op[0] == "read_server_data")[1] == ["read_server_data", 60, "1.2.3.4", [1, 2]] and retry.get("ops").back() == ["post_done", "done_cb"]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_ARC_NET_PROVIDER_DISCOVER_SERVERS_PROOF " + JSON.stringify(proof))
	get_tree().quit()
