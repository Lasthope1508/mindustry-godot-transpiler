extends Node

const state := preload("res://src/game/SourceSchematicState.gd")


func _tile(block: Variant, offset: Variant, x: int, y: int, kind: String, config: Variant, rotation: int) -> Dictionary:
	return {"block": block, "offset": offset, "x": x, "y": y, "config_kind": kind, "config": config, "rotation": rotation}


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_schematics_rotated_state(true, false, 4, 2, [_tile("a", 0.0, 3, 0, "point", [2, -1], 0)], true)
	var t0: Dictionary = r0.get("tiles")[0]
	proof["counter_basic"] = r0.get("target") == "tmpSchem" and r0.get("direction") == 1 and r0.get("width") == 2 and r0.get("height") == 4 and r0.get("error") == null and t0.get("x") == 3 and t0.get("y") == 2 and t0.get("rotation") == 1 and t0.get("config") == [1, 2]
	var r1 := state.source_schematics_rotated_state(true, false, 4, 2, [_tile("a", 0.0, 3, 0, "point", [2, -1], 0)], false)
	var t1: Dictionary = r1.get("tiles")[0]
	proof["clockwise_basic"] = r1.get("direction") == -1 and r1.get("width") == 2 and r1.get("height") == 4 and t1.get("x") == 1 and t1.get("y") == 0 and t1.get("rotation") == 3 and t1.get("config") == [-1, -2]
	var r2 := state.source_schematics_rotated_state(true, false, 5, 5, [_tile("big", 4.0, 2, 3, "other", "keep", 2)], true)
	var t2: Dictionary = r2.get("tiles")[0]
	proof["even_offset_multiblock"] = t2.get("x") == 0 and t2.get("y") == 2 and t2.get("rotation") == 3 and t2.get("config") == "keep" and r2.get("width") == 5 and r2.get("height") == 5
	var r3 := state.source_schematics_rotated_state(true, false, 2, 2, [_tile("p", 0.0, 0, 0, "points", [[1, 0], [0, 2]], 0), _tile("logic", 0.0, 1, 1, "logic_links", [[3, 1, "a"], [-1, 2, "b"]], 1)], true)
	proof["points_and_logic_links"] = r3.get("tiles")[0].get("config") == [[0, 1], [-2, 0]] and r3.get("tiles")[1].get("config") == [[-1, 3, "a"], [-2, -1, "b"]]
	var r4 := state.source_schematics_rotated_state(true, true, 3, 7, [], false)
	proof["tmp_target_and_swap"] = r4.get("target") == "tmpSchem2" and r4.get("width") == 7 and r4.get("height") == 3 and r4.get("tiles") == [] and r4.get("ops") == [["free_all", "tmpSchem2"], ["clear", "tmpSchem2"]]
	var r5 := state.source_schematics_rotated_state(true, false, 4, 2, [_tile("a", 0.0, 3, 0, "point", [0, 0], 0), _tile(null, null, 1, 1, "point", [1, 2], 2), _tile("c", 0.0, 0, 0, "other", 9, 3)], true)
	proof["null_block_partial"] = r5.get("error") == "NullPointerException" and r5.get("width") == 4 and r5.get("height") == 2 and r5.get("tiles")[0].get("rotation") == 1 and r5.get("tiles")[1].get("config") == [-2, 1] and r5.get("tiles")[1].get("x") == 1 and r5.get("tiles")[1].get("rotation") == 2 and r5.get("tiles")[2].get("x") == 0 and r5.get("tiles")[2].get("rotation") == 3
	var r6 := state.source_schematics_rotated_state(false, false, 0, 0, [], true)
	proof["null_input"] = r6.get("error") == "NullPointerException" and r6.get("target") == "tmpSchem" and r6.get("ops") == [] and r6.get("tiles") == []
	var r7 := state.source_schematics_rotated_state(true, false, 2, 4, [_tile("a", 0.0, 32767, 2, "other", null, 3), _tile("b", 0.0, 1, 2, "other", null, -1)], true)
	var r8 := state.source_schematics_rotated_state(true, false, 2, 2, [_tile("b", 0.0, 1, 1, "other", null, -1)], false)
	proof["rotation_and_short_wrap"] = r7.get("tiles")[0].get("y") == -32768 and r7.get("tiles")[0].get("rotation") == 0 and r7.get("tiles")[1].get("rotation") == 0 and r8.get("tiles")[0].get("rotation") == 2
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_SCHEMATICS_ROTATED_PROOF " + JSON.stringify(proof))
	get_tree().quit()
