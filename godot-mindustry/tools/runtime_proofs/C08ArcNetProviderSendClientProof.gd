extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var obj := {"packet": 7}
	var r0 := state.source_arc_net_provider_send_client_state(obj, true, "")
	var r1 := state.source_arc_net_provider_send_client_state(obj, false, "")
	var r2 := state.source_arc_net_provider_send_client_state(obj, true, "BufferOverflowException")
	var r3 := state.source_arc_net_provider_send_client_state(obj, false, "BufferUnderflowException")
	var r4 := state.source_arc_net_provider_send_client_state(obj, true, "IllegalStateException")
	proof["reliable_tcp"] = r0.get("ops") == [["client_send_tcp", obj]]
	proof["unreliable_udp"] = r1.get("ops") == [["client_send_udp", obj]]
	proof["overflow_shown"] = r2.get("shown_error") == true and r2.get("error") == null and r2.get("ops")[1] == ["show_error", "BufferOverflowException"]
	proof["underflow_shown"] = r3.get("shown_error") == true and r3.get("error") == null and r3.get("ops")[0] == ["client_send_udp", obj]
	proof["other_error_propagates"] = r4.get("error") == "IllegalStateException" and r4.get("shown_error") == false and r4.get("ops").size() == 1
	proof["object_identity"] = is_same(r0.get("ops")[0][1], obj)
	proof["no_error_null"] = r0.get("error") == null and r1.get("error") == null
	proof["fresh_ops_each_call"] = not is_same(r0.get("ops"), state.source_arc_net_provider_send_client_state(obj, true, "").get("ops"))
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_ARC_NET_PROVIDER_SEND_CLIENT_PROOF " + JSON.stringify(proof))
	get_tree().quit()
