extends Node

const state := preload("res://src/game/SourceWorldState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	proof["key_1"] = state.source_world_tile_xy_state({"1,2": "t"}, 3, 3, 1, 2).get("tile") == "t"
	proof["key_2"] = state.source_world_tile_xy_state({"1,2": "t"}, 3, 3, 0, 0).get("tile") == null
	proof["key_3"] = state.source_world_tile_xy_state({"1,2": "t"}, 3, 3, -1, 2).get("tile") == null
	proof["key_4"] = state.source_world_tile_xy_state({"1,2": "t"}, 3, 3, 3, 2).get("tile") == null
	proof["key_5"] = state.source_world_tile_xy_state({"1,2": "t"}, 3, 3, 1, 3).get("tile") == null
	proof["key_6"] = state.source_world_tile_xy_state({"0,0": "a"}, 1, 1, 0, 0).get("tile") == "a"
	proof["key_7"] = state.source_world_tile_xy_state({}, 0, 0, 0, 0).get("tile") == null
	proof["key_8"] = state.source_world_tile_xy_state({"2,2": null}, 3, 3, 2, 2).get("tile") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_WORLD_TILE_XY_PROOF " + JSON.stringify(proof))
	get_tree().quit()
