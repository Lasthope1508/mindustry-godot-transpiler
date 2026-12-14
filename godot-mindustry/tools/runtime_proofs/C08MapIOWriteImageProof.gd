extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapIO.writeImage(Tiles) (N2761, research C8-37 SLOT-B4):
	# MapIO.java:215-224. Frame: pixmap descriptor grid of int colors; mapColor rgba precomputed per tile; GD applies hasColor && !hasBuilding verbatim, Tiles iteration order, y-flip set(x, height-1-y).

	var tiles: Array = [
		{"x": 0, "y": 0, "block_has_color": true, "block_has_building": false, "block_map_color": 111, "floor_map_color": 900},
		{"x": 1, "y": 0, "block_has_color": false, "block_has_building": false, "block_map_color": 901, "floor_map_color": 222},
		{"x": 0, "y": 1, "block_has_color": true, "block_has_building": true, "block_map_color": 902, "floor_map_color": 333},
		{"x": 1, "y": 1, "block_has_color": true, "block_has_building": false, "block_map_color": 444, "floor_map_color": 903},
	]
	var result: Dictionary = state.source_map_io_write_image_state(2, 2, tiles)
	var pixels: Array = result.get("pixmap", {}).get("pixels", [])
	proof["write_image_block_color_when_has_color"] = pixels.size() == 4 and pixels[2] == 111 and pixels[1] == 444
	proof["write_image_floor_when_no_color"] = pixels.size() == 4 and pixels[3] == 222
	proof["write_image_floor_when_has_building"] = pixels.size() == 4 and pixels[0] == 333
	proof["write_image_y_flip_rows"] = pixels == [333, 444, 111, 222]
	proof["write_image_visited_iteration_order"] = result.get("visited", []) == [[0, 0], [1, 0], [0, 1], [1, 1]]
	var pixmap: Dictionary = result.get("pixmap", {})
	proof["write_image_pixmap_descriptor_shape"] = pixmap.get("width") == 2 and pixmap.get("height") == 2 and pixmap.get("pixels", []).size() == 4
	proof["write_image_deterministic"] = state.source_map_io_write_image_state(2, 2, tiles) == result
	proof["write_image_stateless_across_calls"] = state.source_map_io_write_image_state(1, 1, [tiles[0]]).get("pixmap", {}).get("pixels", []) == [111] and result.get("pixmap", {}).get("pixels", []) == pixels

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapIOWriteImageProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
