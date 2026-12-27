extends Node

const state := preload("res://src/game/SourceWeaponsCoreState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"name": "weapon", "atlas_find_results": ["region", "heat", "cell", "outline"], "atlas_find_throw_index": -1, "current_region": "old_region", "current_heat_region": "old_heat", "current_cell_region": "old_cell", "current_outline_region": "old_outline", "parts": ["part_a", "part_b"], "part_load_throw_index": -1}
	d.merge(over, true)
	return state.source_weapon_load_state(d["name"], d["atlas_find_results"], d["atlas_find_throw_index"], d["current_region"], d["current_heat_region"], d["current_cell_region"], d["current_outline_region"], d["parts"], d["part_load_throw_index"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r := _run({})
	proof["four_finds_in_order_with_names"] = r.get("ops").slice(0, 4) == [["atlas_find", "weapon"], ["atlas_find", "weapon-heat"], ["atlas_find", "weapon-cell"], ["atlas_find", "weapon-outline"]]
	proof["regions_assigned_from_finds"] = r.get("region") == "region" and r.get("heat_region") == "heat" and r.get("cell_region") == "cell" and r.get("outline_region") == "outline" and r.get("thrown_error") == null
	var nullname := _run({"name": null})
	proof["null_name_stringified_for_finds"] = nullname.get("ops").slice(0, 4) == [["atlas_find", "null"], ["atlas_find", "null-heat"], ["atlas_find", "null-cell"], ["atlas_find", "null-outline"]] and nullname.get("ops")[4] == ["part_load", "part_a", null]
	var findthrow := _run({"atlas_find_throw_index": 2})
	proof["find_throw_keeps_previous_regions"] = findthrow.get("region") == "region" and findthrow.get("heat_region") == "heat" and findthrow.get("cell_region") == "old_cell" and findthrow.get("outline_region") == "old_outline" and findthrow.get("thrown_stage") == "atlas_find" and findthrow.get("thrown_index") == 2 and findthrow.get("parts_state")[0].get("status") == "untouched"
	proof["parts_shading_cleared_before_load"] = r.get("ops").slice(4) == [["part_load", "part_a", "weapon"], ["part_load", "part_b", "weapon"]] and r.get("parts_state") == [{"part": "part_a", "turret_shading": false, "status": "loaded"}, {"part": "part_b", "turret_shading": false, "status": "loaded"}]
	var partnull := _run({"parts": ["part_a", null, "part_c"]})
	proof["part_null_throws_midway"] = partnull.get("thrown_error") == "NullPointerException" and partnull.get("thrown_stage") == "part_turret_shading" and partnull.get("thrown_index") == 1 and partnull.get("parts_state")[0].get("status") == "loaded" and partnull.get("parts_state")[2].get("status") == "untouched"
	var loadthrow := _run({"part_load_throw_index": 0})
	proof["part_load_throw_shading_set_later_untouched"] = loadthrow.get("thrown_stage") == "part_load" and loadthrow.get("parts_state")[0].get("turret_shading") == false and loadthrow.get("parts_state")[0].get("status") == "shading_cleared" and loadthrow.get("parts_state")[1].get("status") == "untouched"
	var empty := _run({"parts": []})
	proof["empty_parts_is_noop"] = empty.get("ops").size() == 4 and empty.get("parts_state") == [] and empty.get("thrown_error") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_WEAPON_LOAD_PROOF " + JSON.stringify(proof))
	get_tree().quit()
