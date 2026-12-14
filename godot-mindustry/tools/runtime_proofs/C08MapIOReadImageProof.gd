extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapIO.readImage(Pixmap, Tiles) (N2773, research C8-37
	# SLOT-C3): MapIO.java:226-251. Pixmap-frame confirmed by main
	# thread at numbering 2026-12-14 (B4 N2761 precedent): pixmap
	# descriptor grid + ColorMapper.get result precomputed per color,
	# GD applies hasBuilding skip and overlay/floor/multiblock/block
	# branches verbatim, y-flip get, stone default second pass.

	# 3x2 pixmap, rows top-first: y=1 row [10,20,30], y=0 row [40,50,60].
	var pixels: Array = [10, 20, 30, 40, 50, 60]
	var blocks: Dictionary = {
		10: {"name": "turret", "has_building": true, "is_overlay": false, "is_floor": false, "is_multiblock": false},
		20: {"name": "ore", "has_building": false, "is_overlay": true, "is_floor": true, "is_multiblock": false},
		30: {"name": "sand", "has_building": false, "is_overlay": false, "is_floor": true, "is_multiblock": false},
		40: {"name": "bigwall", "has_building": false, "is_overlay": false, "is_floor": false, "is_multiblock": true},
		50: {"name": "wall", "has_building": false, "is_overlay": false, "is_floor": false, "is_multiblock": false},
		60: {"name": "air", "has_building": false, "is_overlay": false, "is_floor": false, "is_multiblock": false},
	}
	var tiles: Array = [
		{"x": 0, "y": 1, "floor": "stone"},
		{"x": 1, "y": 1, "floor": "air"},
		{"x": 2, "y": 1, "floor": "air"},
		{"x": 0, "y": 0, "floor": "air"},
		{"x": 1, "y": 0, "floor": "grass"},
		{"x": 2, "y": 0, "floor": "air"},
	]
	var result: Dictionary = state.source_map_io_read_image_state(3, 2, pixels, tiles, blocks)
	var ops: Array = result.get("ops", [])
	var out_tiles: Array = result.get("tiles", [])
	proof["read_image_building_skipped"] = ops.size() == 8 and not ops.has({"op": "set_block", "x": 0, "y": 1, "block": "turret"})
	proof["read_image_overlay_branch"] = ops.has({"op": "set_overlay", "x": 1, "y": 1, "block": "ore"})
	proof["read_image_floor_branch"] = ops.has({"op": "set_floor", "x": 2, "y": 1, "block": "sand"})
	proof["read_image_multiblock_branch"] = ops.has({"op": "set_block", "x": 0, "y": 0, "block": "bigwall", "team": "derelict", "rotation": 0})
	proof["read_image_block_branch"] = ops.has({"op": "set_block", "x": 1, "y": 0, "block": "wall"})
	# y-flip: tile (0,1) reads pixels[0]=10 (building, skipped);
	# without flip it would read 40 (multiblock).
	proof["read_image_y_flip_color"] = result.get("visited", [])[0] == [0, 1, 10]
	# Second pass: floors still air -> stone: (1,1) overlay only,
	# (0,0) multiblock only, (2,0) air block; (2,1) sand, (1,0) grass.
	proof["read_image_stone_default"] = out_tiles.size() == 6 and out_tiles[1].get("floor") == "stone" and out_tiles[3].get("floor") == "stone" and out_tiles[5].get("floor") == "stone" and out_tiles[2].get("floor") == "sand" and out_tiles[4].get("floor") == "grass"
	proof["read_image_visited_order"] = result.get("visited", []) == [[0, 1, 10], [1, 1, 20], [2, 1, 30], [0, 0, 40], [1, 0, 50], [2, 0, 60]]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapIOReadImageProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
