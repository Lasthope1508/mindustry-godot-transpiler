extends Node

const state := preload("res://src/game/SourceGameState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_game_state_set_state("menu", "menu")
	proof["same_no_fire"] = r0.get("state") == "menu" and r0.get("changed") == false and r0.get("ops") == []
	var r1 := state.source_game_state_set_state("menu", "playing")
	proof["change_fire_then_assign"] = r1.get("ops") == [["fire", "StateChangeEvent", "menu", "playing"], ["assign", "playing"]] and r1.get("state") == "playing" and r1.get("changed") == true
	var r2 := state.source_game_state_set_state("menu", "playing")
	proof["menu_to_playing"] = r2.get("ops")[0][2] == "menu" and r2.get("ops")[0][3] == "playing"
	var r3 := state.source_game_state_set_state("playing", "paused")
	proof["playing_to_paused"] = r3.get("state") == "paused" and r3.get("ops") == [["fire", "StateChangeEvent", "playing", "paused"], ["assign", "paused"]]
	var r4 := state.source_game_state_set_state("menu", null)
	proof["null_astate_fires"] = r4.get("changed") == true and r4.get("state") == null and r4.get("ops") == [["fire", "StateChangeEvent", "menu", null], ["assign", null]]
	var r5 := state.source_game_state_set_state(null, null)
	proof["null_to_null_noop"] = r5.get("changed") == false and r5.get("state") == null and r5.get("ops") == []
	var r6 := state.source_game_state_set_state(null, "menu")
	proof["null_to_menu_fires"] = r6.get("changed") == true and r6.get("state") == "menu" and r6.get("ops")[0][2] == null
	var r7 := state.source_game_state_set_state(r1.get("state"), "menu")
	proof["round_trip_pairs"] = r7.get("ops") == [["fire", "StateChangeEvent", "playing", "menu"], ["assign", "menu"]] and r7.get("state") == "menu"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_GAME_STATE_SET_PROOF " + JSON.stringify(proof))
	get_tree().quit()
