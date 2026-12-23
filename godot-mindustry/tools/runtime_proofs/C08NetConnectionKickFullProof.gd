extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var already := state.source_net_connection_kick_full_state(true, "1.2.3.4", "uuid-1", "bye", null, 30000)
	proof["already_kicked_noop"] = already.get("ops") == [] and already.get("kicked") == true and already.get("error") == null
	var msg := state.source_net_connection_kick_full_state(false, "1.2.3.4", "uuid-1", "line1\nline2", null, 30000)
	proof["log_reason_newline_replaced"] = msg.get("log_reason") == "line1 line2" and msg.get("ops")[0] == ["log_info", "Kicking connection 1.2.3.4 / uuid-1; Reason: line1 line2"]
	var typed := state.source_net_connection_kick_full_state(false, "5.6.7.8", "uuid-2", null, "banned", 30000)
	proof["log_reason_kick_type_name"] = typed.get("log_reason") == "banned"
	var npe := state.source_net_connection_kick_full_state(false, "9.9.9.9", "uuid-3", null, null, 30000)
	proof["null_reason_null_type_npe"] = npe.get("error") == "NullPointerException" and npe.get("ops") == [] and npe.get("kicked") == false
	var zero := state.source_net_connection_kick_full_state(false, "1.1.1.1", "uuid-4", null, "kick", 0)
	var neg := state.source_net_connection_kick_full_state(false, "1.1.1.1", "uuid-4", null, "kick", -5)
	proof["handle_kicked_only_positive_duration"] = msg.get("ops")[1] == ["handle_kicked", "uuid-1", "1.2.3.4", 30000] and zero.get("ops").size() == 4 and neg.get("ops").size() == 4
	proof["call_kick_type_vs_reason"] = typed.get("ops")[2] == ["call_kick_type", "banned"] and msg.get("ops")[2] == ["call_kick_reason", "line1\nline2"]
	proof["disconnect_before_save"] = msg.get("ops")[3] == ["kick_disconnect"] and msg.get("ops")[4] == ["admins_save"]
	proof["kicked_set_last"] = msg.get("kicked") == true and msg.get("ops").size() == 5 and typed.get("kicked") == true
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_NET_CONNECTION_KICK_FULL_PROOF " + JSON.stringify(proof))
	get_tree().quit()
