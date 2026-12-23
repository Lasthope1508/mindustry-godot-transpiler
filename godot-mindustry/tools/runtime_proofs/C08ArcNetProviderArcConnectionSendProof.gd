extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var tcp := state.source_arc_net_provider_arc_connection_send_state("pkt", true, true, "", null, false, ["a"])
	proof["reliable_sends_tcp"] = tcp.get("ops") == [["send_tcp", "pkt"]] and tcp.get("sent") == true and tcp.get("error") == null
	var udp := state.source_arc_net_provider_arc_connection_send_state("pkt", false, true, "", null, false, ["a"])
	proof["unreliable_sends_udp"] = udp.get("ops") == [["send_udp", "pkt"]] and udp.get("sent") == true
	var off := state.source_arc_net_provider_arc_connection_send_state("pkt", true, false, "", null, false, ["a"])
	proof["disconnected_noop"] = off.get("ops") == [] and off.get("sent") == false and off.get("closed") == false
	var off_err := state.source_arc_net_provider_arc_connection_send_state("pkt", true, false, "boom", "a", true, ["a"])
	proof["disconnected_error_ignored"] = off_err.get("ops") == [] and off_err.get("error") == null and off_err.get("remaining_connections") == ["a"]
	var err := state.source_arc_net_provider_arc_connection_send_state("pkt", true, true, "boom", "a", true, ["a", "b"])
	proof["error_logs_and_closes"] = err.get("ops")[1] == ["log_err", "boom"] and err.get("ops")[2][0] == "log_info" and err.get("ops")[3] == ["connection_close", "error"] and err.get("closed") == true and err.get("sent") == false
	proof["error_removes_arc_connection"] = err.get("remaining_connections") == ["b"] and err.get("ops")[4] == ["connections_remove", "a"]
	var other := state.source_arc_net_provider_arc_connection_send_state("pkt", false, true, "boom", "zzz", false, ["a", "b"])
	proof["error_keeps_other_data"] = other.get("remaining_connections") == ["a", "b"] and other.get("closed") == true
	proof["error_keeps_connections_when_not_arc"] = other.get("ops").size() == 4 and other.get("error") == "boom"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_ARC_NET_PROVIDER_ARC_CONNECTION_SEND_PROOF " + JSON.stringify(proof))
	get_tree().quit()
