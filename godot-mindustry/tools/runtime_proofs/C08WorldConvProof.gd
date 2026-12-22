extends Node

const state := preload("res://src/game/SourceWorldState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	proof["zero"] = state.source_world_conv_state(0.0, 8.0).get("tile_coord") == 0.0
	proof["one_tile"] = state.source_world_conv_state(8.0, 8.0).get("tile_coord") == 1.0
	proof["half_tile"] = state.source_world_conv_state(4.0, 8.0).get("tile_coord") == 0.5
	proof["negative"] = state.source_world_conv_state(-16.0, 8.0).get("tile_coord") == -2.0
	proof["fractional"] = state.source_world_conv_state(10.0, 8.0).get("tile_coord") == 1.25
	proof["tilesize_frame_input"] = state.source_world_conv_state(10.0, 5.0).get("tile_coord") == 2.0
	var neg_zero: float = 0.0
	neg_zero = -neg_zero
	var r: float = state.source_world_conv_state(neg_zero, 8.0).get("tile_coord")
	proof["negative_zero_sign"] = r == 0.0 and PackedFloat32Array([r]).to_byte_array()[3] & 0x80 != 0
	proof["large_coord"] = state.source_world_conv_state(80000.0, 8.0).get("tile_coord") == 10000.0
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_WORLD_CONV_PROOF " + JSON.stringify(proof))
	get_tree().quit()
