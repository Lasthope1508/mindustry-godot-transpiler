extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var players: Array = [{"player": "a", "con": "c1", "admin": true, "assigned_team": "blue"}, {"player": "b", "con": null, "admin": false, "assigned_team": "red"}, {"player": "c", "con": "c2", "admin": false, "assigned_team": "green"}]
	var noop := state.source_world_reloader_end_state(false, true, players, true)
	proof["not_server_noop"] = noop.get("ops") == [] and noop.get("processed") == [] and noop.get("skipped") == [] and noop.get("began") == true and noop.get("was_server") == false and noop.get("pvp_evaluated") == false
	var plain := state.source_world_reloader_end_state(true, true, players, false)
	proof["skips_null_con"] = plain.get("processed") == ["a", "c"] and plain.get("skipped") == ["b"]
	proof["admin_preserved"] = plain.get("admin_after") == [["a", true], ["c", false]]
	proof["ops_order_no_pvp"] = plain.get("ops") == [["player_reset", "a"], ["set_admin", "a", true], ["send_world_and_assets", "a"], ["player_reset", "c"], ["set_admin", "c", false], ["send_world_and_assets", "c"]] and plain.get("teams") == []
	var pvp := state.source_world_reloader_end_state(true, true, players, true)
	proof["pvp_assigns_team_with_all_players"] = pvp.get("teams") == [["a", "blue"], ["c", "green"]] and pvp.get("ops")[2] == ["assign_team", "a", "blue", ["a", "b", "c"]] and pvp.get("ops")[6] == ["assign_team", "c", "green", ["a", "b", "c"]] and pvp.get("pvp_evaluated") == true
	var ghost: Array = [{"player": "b", "con": null, "admin": true, "assigned_team": "red"}]
	var none := state.source_world_reloader_end_state(true, true, ghost, true)
	proof["pvp_not_evaluated_without_con"] = none.get("ops") == [] and none.get("processed") == [] and none.get("skipped") == ["b"] and none.get("pvp_evaluated") == false
	proof["end_keeps_began_and_players"] = pvp.get("began") == true and pvp.get("was_server") == true and pvp.get("players") == ["a", "b", "c"]
	var dup: Array = [players[0], players[1], players[0]]
	var twice := state.source_world_reloader_end_state(true, false, dup, false)
	proof["duplicate_players_processed_twice"] = twice.get("processed") == ["a", "a"] and twice.get("skipped") == ["b"] and twice.get("began") == false
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_WORLD_RELOADER_END_PROOF " + JSON.stringify(proof))
	get_tree().quit()
