extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var s0 := {"player": "old-p", "type": "breakBlock", "tile": "tile-old", "unit": "unit-stale", "rotation": 3}
	var r0 := state.source_administration_player_action_set_tile_state(s0, "player-a", "placeBlock", "tile-a")
	proof["assigns_player_type_tile"] = r0.get("player") == "player-a" and r0.get("type") == "placeBlock" and r0.get("tile") == "tile-a"
	proof["stale_unit_survives"] = r0.get("unit") == "unit-stale" and s0.get("unit") == "unit-stale"
	proof["other_fields_untouched"] = s0.get("rotation") == 3
	var s1 := {"unit": "u1"}
	var r1 := state.source_administration_player_action_set_tile_state(s1, "p", "configure", null)
	proof["null_tile_assigns"] = r1.get("tile") == null and s1.has("tile") and r1.get("unit") == "u1"
	var r2 := state.source_administration_player_action_set_tile_state({}, null, null, "t")
	proof["null_player_type_assign"] = r2.get("player") == null and r2.get("type") == null and r2.get("tile") == "t"
	proof["returns_same_state"] = is_same(r0.get("state"), s0)
	var r3 := state.source_administration_player_action_set_tile_state(s0, "player-b", "rotate", "tile-b")
	proof["overwrites_previous"] = r3.get("player") == "player-b" and r3.get("tile") == "tile-b" and r3.get("unit") == "unit-stale"
	var r4 := state.source_administration_player_action_set_tile_state({"unit": null}, "p", "control", "t2")
	proof["unit_null_stays_null"] = r4.get("unit") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_ADMINISTRATION_PLAYER_ACTION_SET_TILE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
