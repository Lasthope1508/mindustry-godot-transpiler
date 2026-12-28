extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var base := {"puddle_null": false, "amount": 70.0, "x": 0.0, "y": 0.0, "puddle_id": 11, "content_id": 7, "color": Color(0.5, 0.25, 0.1, 0.9), "light_color": Color(1, 1, 1, 0.0), "tile_null": false, "floor_null": false, "floor_is_liquid": false, "block_null": false, "block_solid": true, "build_present": false, "cells": 6, "color_from": Color(0, 0, 0, 1), "color_to": Color(1, 1, 1, 1), "time": 0.0, "throw_at": ""}
	var run := func(over: Dictionary) -> Dictionary:
		var d := base.duplicate()
		d.merge(over, true)
		return state.source_cell_liquid_draw_puddle_state(d["puddle_null"], d["amount"], d["x"], d["y"], d["puddle_id"], d["content_id"], d["color"], d["light_color"], d["tile_null"], d["floor_null"], d["floor_is_liquid"], d["block_null"], d["block_solid"], d["build_present"], d["cells"], d["color_from"], d["color_to"], d["time"], d["throw_at"])
	var r1: Dictionary = run.call({})
	# super ops 6 (no light) + 6 cells * 3 + final reset = 25
	proof["super_first_then_cells"] = r1.get("ops").size() == 25 and r1.get("ops")[0][0] == "draw_color" and r1.get("ops")[5] == ["draw_color_reset"] and r1.get("ops")[6][0] == "draw_z" and r1.get("ops")[24] == ["draw_color_reset"] and r1.get("thrown_error") == null
	proof["base_layer_block_over"] = absf(r1.get("base_layer") - 35.0) < 0.000001 and absf(r1.get("ops")[6][1] - 35.0011) < 0.00001 and absf(r1.get("ops")[9][1] - 35.0021) < 0.00001
	var r3: Dictionary = run.call({"block_solid": false})
	proof["base_layer_debris"] = absf(r3.get("base_layer") - 19.5) < 0.000001 and absf(r3.get("ops")[6][1] - 19.5011) < 0.00001
	var r4: Dictionary = run.call({"block_solid": false, "build_present": true})
	proof["build_present_over"] = absf(r4.get("base_layer") - 35.0) < 0.000001
	var r5: Dictionary = run.call({"tile_null": true})
	proof["tile_null_super_explodes"] = r5.get("thrown_stage") == "tile_floor" and r5.get("base_layer") == null and r5.get("ops") == []
	# seed 11: angle 112.639, dist 8.3725 (length 9), mix 0.47736 gray, radius rand 0.82540, absin scl 75*1.86956
	var cell_color: Color = r1.get("ops")[7][1]
	proof["rand_sequence_cells"] = absf(cell_color.r - 0.47736) < 0.001 and absf(cell_color.g - 0.47736) < 0.001 and r1.get("ops")[8][3] > 0.0 and r1.get("ops")[8][3] < 3.8
	var r7: Dictionary = run.call({"cells": 0})
	proof["cells_zero_reset_no_z"] = r7.get("ops").size() == 7 and r7.get("ops")[6] == ["draw_color_reset"]
	var r8: Dictionary = run.call({"puddle_id": -1, "cells": 1})
	proof["negative_id_mod"] = absf(r8.get("ops")[6][1] - 34.9999) < 0.00001
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_CELL_LIQUID_DRAW_PUDDLE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
