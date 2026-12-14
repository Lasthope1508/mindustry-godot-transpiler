extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapIO.generatePreview(Tiles) (N2761, research C8-37 SLOT-B4):
	# MapIO.java:190-206. Frame: pixmap descriptor grid of int colors; minimapColor and colorFor results precomputed per tile (colorFor itself already ported N2655, not re-taken, its exact_exprs not quoted); GD applies the Java branch conditions verbatim, x-outer/y-inner loop, y-flip set(x, height-1-y).

	# 2x2 tiles, index x + y*width. (0,0) solid block minimap 111;
	# (1,0) air+air overlay floor minimap 222; (0,1) synthetic -> colorFor 333;
	# (1,1) block minimap 0 -> colorFor 444.
	var tiles: Array = [
		{"block_synthetic": false, "block_is_air": false, "block_minimap_color": 111, "overlay_is_air": true, "floor_minimap_color": 900, "color_for_result": 901},
		{"block_synthetic": false, "block_is_air": true, "block_minimap_color": 902, "overlay_is_air": true, "floor_minimap_color": 222, "color_for_result": 903},
		{"block_synthetic": true, "block_is_air": false, "block_minimap_color": 904, "overlay_is_air": true, "floor_minimap_color": 905, "color_for_result": 333},
		{"block_synthetic": false, "block_is_air": false, "block_minimap_color": 0, "overlay_is_air": false, "floor_minimap_color": 906, "color_for_result": 444},
	]
	var result: Dictionary = state.source_map_io_generate_preview_tiles_state(2, 2, tiles)
	var pixels: Array = result.get("pixmap", {}).get("pixels", [])
	# y-flip: tile (0,0) -> row 1 index 2; (1,0) -> index 3; (0,1) -> index 0; (1,1) -> index 1.
	proof["preview_block_minimap_color"] = pixels.size() == 4 and pixels[2] == 111
	proof["preview_floor_minimap_color"] = pixels.size() == 4 and pixels[3] == 222
	proof["preview_synthetic_falls_to_color_for"] = pixels.size() == 4 and pixels[0] == 333
	proof["preview_zero_minimap_falls_to_color_for"] = pixels.size() == 4 and pixels[1] == 444
	var overlay_tiles: Array = [{"block_synthetic": false, "block_is_air": true, "block_minimap_color": 902, "overlay_is_air": false, "floor_minimap_color": 222, "color_for_result": 555}]
	proof["preview_overlay_blocks_floor_branch"] = state.source_map_io_generate_preview_tiles_state(1, 1, overlay_tiles).get("pixmap", {}).get("pixels", []) == [555]
	proof["preview_y_flip_rows"] = pixels == [333, 444, 111, 222]
	proof["preview_visited_x_outer_order"] = result.get("visited", []) == [[0, 0], [0, 1], [1, 0], [1, 1]]
	var pixmap: Dictionary = result.get("pixmap", {})
	proof["preview_pixmap_descriptor_shape"] = pixmap.get("width") == 2 and pixmap.get("height") == 2 and pixmap.get("pixels", []).size() == 4

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapIOGeneratePreviewTilesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
