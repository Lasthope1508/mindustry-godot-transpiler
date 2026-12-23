extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var a := {"id": 1}
	var twin := {"id": 1}
	var r := state.source_net_send_except_state([a, twin, "c"], a, "pkt", true)
	proof["skips_except"] = r.get("ops").size() == 2 and r.get("ops")[1][1] == "c"
	proof["sends_others"] = r.get("ops")[0] == ["con_send", twin, "pkt", true]
	proof["identity_not_equality"] = r.get("ops")[0][1] == twin
	proof["null_except_sends_all"] = state.source_net_send_except_state(["a", "b"], null, "pkt", true).get("sent_count") == 2
	proof["except_absent_sends_all"] = state.source_net_send_except_state(["a", "b"], "z", "pkt", true).get("sent_count") == 2
	proof["no_server_check"] = r.get("ops").size() == 2
	proof["reliable_passthrough"] = state.source_net_send_except_state(["a"], "z", "pkt", false).get("ops")[0][3] == false
	proof["sent_count"] = r.get("sent_count") == 2
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_NET_SEND_EXCEPT_PROOF " + JSON.stringify(proof))
	get_tree().quit()
