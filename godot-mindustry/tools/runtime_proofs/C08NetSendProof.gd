extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var srv := state.source_net_send_state(true, ["a", "b"], "pkt", true)
	var cli := state.source_net_send_state(false, ["a", "b"], "pkt", false)
	proof["server_sends_each"] = srv.get("ops") == [["con_send", "a", "pkt", true], ["con_send", "b", "pkt", true]]
	proof["reliable_passthrough"] = srv.get("ops")[0][3] == true and cli.get("ops")[0][2] == false
	proof["client_uses_provider"] = cli.get("ops") == [["provider_send_client", "pkt", false]]
	proof["object_passthrough"] = srv.get("ops")[1][2] == "pkt" and cli.get("ops")[0][1] == "pkt"
	proof["server_empty_no_ops"] = state.source_net_send_state(true, [], "pkt", true).get("ops") == []
	proof["client_ignores_connections"] = cli.get("ops").size() == 1
	proof["order_preserved"] = srv.get("ops")[0][1] == "a" and srv.get("ops")[1][1] == "b"
	proof["sent_count"] = srv.get("sent_count") == 2 and cli.get("sent_count") == 1
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_NET_SEND_PROOF " + JSON.stringify(proof))
	get_tree().quit()
