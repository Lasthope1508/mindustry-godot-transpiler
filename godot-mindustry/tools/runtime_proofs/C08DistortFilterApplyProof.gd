extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var grid: Dictionary = {"12,7": {"block": "stone-wall", "floor": "sand", "overlay": "ore-copper", "block_synthetic": false}, "0,0": {"block": "b0", "floor": "f0", "overlay": "o0", "block_synthetic": false}, "19,14": {"block": "b1", "floor": "f1", "overlay": "o1", "block_synthetic": true}}
	var r0 := state.source_distort_filter_apply_state("air", "stone", "air", false, 10, 10, 40.0, 5.0, 4.5, 0.0, 20, 15, grid)
	proof["sample_offset"] = r0.get("sample_x") == 12.0 and r0.get("sample_y") == 7.5 and r0.get("tile_x") == 12 and r0.get("tile_y") == 7
	proof["floor_overlay_copy"] = r0.get("floor") == "sand" and r0.get("overlay") == "ore-copper"
	proof["block_replace"] = r0.get("block") == "stone-wall" and r0.get("block_replaced") == true
	var r1 := state.source_distort_filter_apply_state("keep", "stone", "air", false, 17, 12, 40.0, 5.0, 4.5, 4.5, 20, 15, grid)
	proof["tile_synthetic_guard"] = r1.get("block") == "keep" and r1.get("block_replaced") == false and r1.get("in_block_synthetic_evaluated") == false and r1.get("floor") == "f1"
	var r2 := state.source_distort_filter_apply_state("keep", "stone", "air", true, 10, 10, 40.0, 5.0, 4.5, 0.0, 20, 15, grid)
	proof["in_synthetic_guard"] = r2.get("block") == "keep" and r2.get("block_replaced") == false and r2.get("in_block_synthetic_evaluated") == true
	var r3 := state.source_distort_filter_apply_state("air", "stone", "air", false, 10, 10, 40.0, 5.0, 99.9, 99.9, 20, 15, grid)
	proof["truncate_clamp"] = r3.get("tile_x") == 19 and r3.get("tile_y") == 14
	var r4 := state.source_distort_filter_apply_state("air", "stone", "air", false, 0, 0, 40.0, 5.0, 2.0, 2.0, 20, 15, grid)
	proof["negative_truncate"] = r4.get("sample_x") == -0.5 and r4.get("tile_x") == 0 and r4.get("floor") == "f0"
	proof["ops_order"] = r0.get("ops") == [["noise", 0, 40.0, 5.0], ["noise", 1, 40.0, 5.0]]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_DISTORT_FILTER_APPLY_PROOF " + JSON.stringify(proof))
	get_tree().quit()
