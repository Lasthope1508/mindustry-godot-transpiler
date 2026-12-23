extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var s0 := {"item": "copper", "item_amount": 42, "config": "cfg", "player": "p", "type": "placeBlock", "tile": "t", "block": "b", "unit": "u", "plans": [1, 2], "rotation": 2, "payload": "pay", "unit_ids": [3], "unit_command": "cmd", "building_positions": [4], "ping_text": "hi", "ping_x": 1.5, "ping_y": -2.5}
	var r0 := state.source_administration_player_action_reset_state(s0)
	proof["clears_nine_fields"] = r0.get("item") == null and r0.get("config") == null and r0.get("player") == null and r0.get("type") == null and r0.get("tile") == null and r0.get("block") == null and r0.get("unit") == null and r0.get("plans") == null
	proof["item_amount_zero"] = r0.get("item_amount") == 0 and s0.get("item_amount") == 0
	proof["stale_rotation_payload"] = r0.get("rotation") == 2 and r0.get("payload") == "pay"
	proof["stale_unit_ids_command"] = r0.get("unit_ids") == [3] and r0.get("unit_command") == "cmd"
	proof["stale_building_ping"] = r0.get("building_positions") == [4] and r0.get("ping_text") == "hi" and r0.get("ping_x") == 1.5 and r0.get("ping_y") == -2.5
	proof["returns_same_state"] = is_same(r0.get("state"), s0)
	var r1 := state.source_administration_player_action_reset_state({})
	proof["empty_state_resets"] = r1.get("item") == null and r1.get("item_amount") == 0 and r1.get("rotation") == 0 and r1.get("ping_text") == null
	var r2 := state.source_administration_player_action_reset_state(s0)
	proof["idempotent"] = r2.get("player") == null and r2.get("rotation") == 2 and r2.get("ping_text") == "hi"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_ADMINISTRATION_PLAYER_ACTION_RESET_PROOF " + JSON.stringify(proof))
	get_tree().quit()
