extends Node

const state := preload("res://src/game/SourceWeaponsCoreState.gd")

func _run(over: Dictionary) -> Dictionary:
	var d := {"super_throws": false, "atlas_find_results": ["laser_a", "laser_b", "laser_c", "laser_d"], "atlas_find_throw_index": -1, "current_laser": "old_a", "current_laser_end": "old_b", "current_laser_top": "old_c", "current_laser_top_end": "old_d"}
	d.merge(over, true)
	return state.source_repair_beam_weapon_load_state(d["super_throws"], d["atlas_find_results"], d["atlas_find_throw_index"], d["current_laser"], d["current_laser_end"], d["current_laser_top"], d["current_laser_top_end"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["super_first_then_fixed_names"] = r1.get("ops") == [["super_load"], ["atlas_find", "laser-white"], ["atlas_find", "laser-white-end"], ["atlas_find", "laser-top"], ["atlas_find", "laser-top-end"]]
	proof["sequential_assignment"] = r1.get("laser") == "laser_a" and r1.get("laser_end") == "laser_b" and r1.get("laser_top") == "laser_c" and r1.get("laser_top_end") == "laser_d"
	var r3 := _run({"super_throws": true})
	proof["super_throw_skips_finds"] = r3.get("thrown_stage") == "super_load" and r3.get("ops") == [["super_load"]] and r3.get("laser") == "old_a" and r3.get("laser_top_end") == "old_d"
	var r4 := _run({"atlas_find_throw_index": 2})
	proof["find_throw_keeps_prior_regions"] = r4.get("thrown_stage") == "atlas_find" and r4.get("thrown_index") == 2 and r4.get("laser") == "laser_a" and r4.get("laser_end") == "laser_b"
	var r5 := _run({"atlas_find_results": [null, "laser_b", "laser_c", "laser_d"]})
	proof["find_null_result_assigned"] = r5.get("laser") == null and r5.get("thrown_error") == null and r5.get("laser_end") == "laser_b"
	proof["fixed_names_not_weapon_name"] = r1.get("ops")[1] == ["atlas_find", "laser-white"] and r1.get("ops")[4] == ["atlas_find", "laser-top-end"]
	proof["later_fields_keep_old_on_throw"] = r4.get("laser_top") == "old_c" and r4.get("laser_top_end") == "old_d"
	proof["all_four_fields_replaced"] = r1.get("laser") != "old_a" and r1.get("laser_end") != "old_b" and r1.get("laser_top") != "old_c" and r1.get("laser_top_end") != "old_d" and r1.get("thrown_error") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_REPAIR_BEAM_WEAPON_LOAD_PROOF " + JSON.stringify(proof))
	get_tree().quit()
