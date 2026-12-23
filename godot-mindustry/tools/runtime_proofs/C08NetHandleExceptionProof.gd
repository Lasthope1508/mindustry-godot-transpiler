extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var arc := state.source_net_handle_exception_state(true, false, "exc-a")
	var closed := state.source_net_handle_exception_state(false, true, "exc-b")
	var other := state.source_net_handle_exception_state(false, false, "exc-c")
	proof["mismatch_branch"] = arc.get("branch") == "mismatch" and arc.get("ops") == [["app_post", ["show_error", ["io_exception", "mismatch", "exc-a"]]]]
	proof["alreadyconnected_branch"] = closed.get("branch") == "alreadyconnected" and closed.get("ops") == [["app_post", ["show_error", ["io_exception", "alreadyconnected", "exc-b"]]]]
	proof["passthrough_branch"] = other.get("branch") == "passthrough" and other.get("ops") == [["app_post", ["show_error", "exc-c"]]]
	proof["arc_wins_over_closed"] = state.source_net_handle_exception_state(true, true, "exc-d").get("branch") == "mismatch"
	proof["null_exception_passthrough"] = state.source_net_handle_exception_state(false, false, null).get("ops") == [["app_post", ["show_error", null]]]
	proof["wrapped_cause_kept"] = arc.get("ops")[0][1][1][2] == "exc-a" and closed.get("ops")[0][1][1][2] == "exc-b"
	proof["post_wraps_show_error"] = arc.get("ops")[0][0] == "app_post" and arc.get("ops")[0][1][0] == "show_error"
	proof["single_op"] = arc.get("ops").size() == 1 and arc.keys() == ["branch", "ops"]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_NET_HANDLE_EXCEPTION_PROOF " + JSON.stringify(proof))
	get_tree().quit()
