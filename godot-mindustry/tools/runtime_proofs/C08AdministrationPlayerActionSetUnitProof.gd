extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var s0 := {"player": "old-p", "type": "breakBlock", "tile": "tile-stale", "unit": "unit-old", "item_amount": 7}
	var r0 := state.source_administration_player_action_set_unit_state(s0, "player-a", "control", "unit-a")
	proof["assigns_player_type_unit"] = r0.get("player") == "player-a" and r0.get("type") == "control" and r0.get("unit") == "unit-a"
	proof["stale_tile_survives"] = r0.get("tile") == "tile-stale" and s0.get("tile") == "tile-stale"
	proof["other_fields_untouched"] = s0.get("item_amount") == 7
	var s1 := {"tile": "t1"}
	var r1 := state.source_administration_player_action_set_unit_state(s1, "p", "respawn", null)
	proof["null_unit_assigns"] = r1.get("unit") == null and s1.has("unit") and r1.get("tile") == "t1"
	var r2 := state.source_administration_player_action_set_unit_state({}, null, null, "u")
	proof["null_player_type_assign"] = r2.get("player") == null and r2.get("type") == null and r2.get("unit") == "u"
	proof["returns_same_state"] = is_same(r0.get("state"), s0)
	var r3 := state.source_administration_player_action_set_unit_state(s0, "player-b", "command", "unit-b")
	proof["overwrites_previous"] = r3.get("player") == "player-b" and r3.get("unit") == "unit-b" and r3.get("tile") == "tile-stale"
	var r4 := state.source_administration_player_action_set_unit_state({"tile": null}, "p", "control", "u2")
	proof["tile_null_stays_null"] = r4.get("tile") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_ADMINISTRATION_PLAYER_ACTION_SET_UNIT_PROOF " + JSON.stringify(proof))
	get_tree().quit()
