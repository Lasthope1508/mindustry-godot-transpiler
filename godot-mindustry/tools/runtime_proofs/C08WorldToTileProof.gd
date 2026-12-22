extends Node

const state := preload("res://src/game/SourceWorldState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	proof["zero"] = state.source_world_to_tile_state(0.0, 8.0).get("tile") == 0
	proof["exact_half_up"] = state.source_world_to_tile_state(4.0, 8.0).get("tile") == 1
	proof["below_half_down"] = state.source_world_to_tile_state(3.9, 8.0).get("tile") == 0
	proof["negative_half_toward_plus_inf"] = state.source_world_to_tile_state(-4.0, 8.0).get("tile") == 0
	proof["negative_below_half"] = state.source_world_to_tile_state(-4.1, 8.0).get("tile") == -1
	proof["tile_center"] = state.source_world_to_tile_state(24.0, 8.0).get("tile") == 3
	proof["tilesize_frame_input"] = state.source_world_to_tile_state(7.5, 5.0).get("tile") == 2
	proof["large_coord"] = state.source_world_to_tile_state(80004.0, 8.0).get("tile") == 10001
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_WORLD_TO_TILE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
