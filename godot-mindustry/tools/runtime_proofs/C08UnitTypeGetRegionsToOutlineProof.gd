extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var weapons := [{"parts": [{"outlines": ["a", "b"]}, {"outlines": ["c"]}]}, {"parts": [{"outlines": ["d"]}]}]
	var parts := [{"outlines": ["e"]}, {"outlines": ["f", "g"]}]
	var out: Array = []
	var r0 := state.source_unit_type_get_regions_to_outline_state(weapons, parts, out)
	proof["weapon_parts_first"] = r0.get("out").slice(0, 4) == ["a", "b", "c", "d"]
	proof["own_parts_last"] = r0.get("out").slice(4) == ["e", "f", "g"]
	var out2: Array = ["pre"]
	var r1 := state.source_unit_type_get_regions_to_outline_state([], parts, out2)
	proof["existing_out_kept"] = r1.get("out") == ["pre", "e", "f", "g"]
	proof["empty_weapons"] = r1.get("weapon_part_count") == 0
	var r2 := state.source_unit_type_get_regions_to_outline_state(weapons, [], [])
	proof["empty_parts"] = r2.get("part_count") == 0 and r2.get("out") == ["a", "b", "c", "d"]
	proof["counts"] = r0.get("weapon_part_count") == 3 and r0.get("part_count") == 2
	proof["order_preserved"] = r0.get("out") == ["a", "b", "c", "d", "e", "f", "g"]
	proof["out_identity"] = is_same(r0.get("out"), out)
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_UNIT_TYPE_GET_REGIONS_TO_OUTLINE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
