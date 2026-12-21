extends Node

const state := preload("res://src/game/SourceWorldState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	proof["key_1"] = state.source_world_tile_world_state({"1,1": "t"}, 3, 3, 8.0, 8.0, 8).get("tile") == "t"
	proof["key_2"] = state.source_world_tile_world_state({"1,0": "t"}, 3, 3, 4.0, 0.0, 8).get("tile_x") == 1
	proof["key_3"] = state.source_world_tile_world_state({"0,0": "t"}, 3, 3, 3.9, 0.0, 8).get("tile_x") == 0
	proof["key_4"] = state.source_world_tile_world_state({"0,0": "t"}, 3, 3, -4.0, 0.0, 8).get("tile_x") == 0
	proof["key_5"] = state.source_world_tile_world_state({"0,0": "t"}, 3, 3, -4.1, 0.0, 8).get("tile_x") == -1
	proof["key_6"] = state.source_world_tile_world_state({"2,2": "t"}, 3, 3, 17.0, 12.0, 8).get("tile") == "t"
	proof["key_7"] = state.source_world_tile_world_state({"2,2": "t"}, 3, 3, 100.0, 12.0, 8).get("tile") == null
	proof["key_8"] = state.source_world_tile_world_state({"0,1": "t"}, 3, 3, 0.0, 4.0, 8).get("tile_y") == 1
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_WORLD_TILE_WORLD_PROOF " + JSON.stringify(proof))
	get_tree().quit()
