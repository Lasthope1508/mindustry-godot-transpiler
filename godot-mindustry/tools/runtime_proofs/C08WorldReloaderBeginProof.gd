extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var group: Array = [{"player": "a", "is_local": true}, {"player": "b", "is_local": false}, {"player": "c", "is_local": false}]
	var noop := state.source_world_reloader_begin_state(true, true, ["old"], group, false, true)
	proof["began_noop_keeps_state"] = noop.get("ops") == [] and noop.get("began") == true and noop.get("was_server") == true and noop.get("players") == ["old"] and noop.get("net_server_evaluated") == false and noop.get("net_client_evaluated") == false
	var server := state.source_world_reloader_begin_state(false, false, ["stale"], group, true, true)
	proof["server_clears_and_collects_nonlocal"] = server.get("players") == ["b", "c"]
	proof["server_ops_order"] = server.get("ops") == [["players_clear"], ["players_add", "b"], ["clear_unit", "b"], ["players_add", "c"], ["clear_unit", "c"], ["logic_reset"], ["world_data_begin"]]
	proof["server_sets_flags"] = server.get("was_server") == true and server.get("began") == true and server.get("net_server_evaluated") == true and server.get("net_client_evaluated") == false
	var client := state.source_world_reloader_begin_state(false, true, ["stale"], group, false, true)
	proof["client_resets_net_and_logic"] = client.get("ops") == [["net_reset"], ["logic_reset"]] and client.get("was_server") == false and client.get("net_client_evaluated") == true
	proof["client_keeps_stale_players"] = client.get("players") == ["stale"] and client.get("began") == true
	var plain := state.source_world_reloader_begin_state(false, false, [], group, false, false)
	proof["nonclient_logic_only"] = plain.get("ops") == [["logic_reset"]] and plain.get("net_client_evaluated") == true and plain.get("began") == true
	var empty := state.source_world_reloader_begin_state(false, false, ["stale"], [], true, false)
	proof["empty_group_server"] = empty.get("players") == [] and empty.get("ops") == [["players_clear"], ["logic_reset"], ["world_data_begin"]]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_WORLD_RELOADER_BEGIN_PROOF " + JSON.stringify(proof))
	get_tree().quit()
