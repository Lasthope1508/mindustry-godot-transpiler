extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var read_host := {"name": "srv", "port": 9999}
	var ok := state.source_arc_net_provider_ping_host_impl_state("example.com", 6567, 1000, 1042, [1, 2, 3], "1.2.3.4", {"host": read_host}, "")
	proof["packet_bytes_and_length"] = ok.get("ops")[1] == ["socket_send", [-2, 1], 2, "example.com", 6567]
	proof["timeout_2000_after_send"] = ok.get("ops")[2] == ["set_so_timeout", 2000]
	proof["ping_millis_delta"] = ok.get("ping_millis") == 42 and ok.get("ops")[5] == ["read_server_data", 42, "1.2.3.4", [1, 2, 3]]
	proof["host_port_overwritten"] = ok.get("host").get("port") == 6567 and ok.get("host").get("name") == "srv"
	proof["socket_closed_on_success"] = ok.get("socket_closed") == true and ok.get("error") == null
	var recv := state.source_arc_net_provider_ping_host_impl_state("example.com", 6567, 1000, 3000, [], "1.2.3.4", {}, "receive")
	proof["socket_closed_on_receive_error"] = recv.get("socket_closed") == true and recv.get("error") == "receive" and recv.get("host") == null
	var send := state.source_arc_net_provider_ping_host_impl_state("example.com", 6567, 1000, 1001, [], "1.2.3.4", {}, "send")
	proof["send_error_propagates_no_receive"] = send.get("error") == "send" and not send.get("ops").any(func(op): return op[0] == "socket_receive") and send.get("socket_closed") == true
	var read := state.source_arc_net_provider_ping_host_impl_state("example.com", 6567, 1000, 1010, [9], "1.2.3.4", {"error": "bad_data"}, "read")
	proof["read_error_propagates"] = read.get("error") == "bad_data" and read.get("host") == null and read.get("socket_closed") == true
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_ARC_NET_PROVIDER_PING_HOST_IMPL_PROOF " + JSON.stringify(proof))
	get_tree().quit()
