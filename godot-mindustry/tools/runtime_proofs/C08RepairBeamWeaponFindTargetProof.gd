extends Node

const state := preload("res://src/game/SourceWeaponsCoreState.gd")

func _run(over: Dictionary) -> Dictionary:
	var d := {"unit_null": false, "unit_team": "sharded", "x": 10.0, "y": 20.0, "target_range": 80.0, "air": true, "ground": false, "target_units": true, "target_buildings": true, "closest_result": "ally_unit", "closest_throws": false, "find_ally_tile_result": "ally_tile", "find_ally_tile_throws": false}
	d.merge(over, true)
	return state.source_repair_beam_weapon_find_target_state(d["unit_null"], d["unit_team"], d["x"], d["y"], d["target_range"], d["air"], d["ground"], d["target_units"], d["target_buildings"], d["closest_result"], d["closest_throws"], d["find_ally_tile_result"], d["find_ally_tile_throws"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["closest_hit_skips_tile"] = r1.get("result") == "ally_unit" and r1.get("closest_called") == true and r1.get("find_ally_tile_called") == false and r1.get("ops") == [["closest", "sharded", 10.0, 20.0, 80.0]]
	var r2 := _run({"closest_result": null})
	proof["closest_null_falls_to_tile"] = r2.get("out") == null and r2.get("result") == "ally_tile" and r2.get("find_ally_tile_called") == true
	var r3 := _run({"target_units": false, "target_buildings": false})
	proof["both_flags_false_no_callee"] = r3.get("result") == null and r3.get("ops") == [] and r3.get("closest_called") == false and r3.get("find_ally_tile_called") == false
	var r4 := _run({"target_units": false})
	proof["target_units_false_tile_only"] = r4.get("result") == "ally_tile" and r4.get("ops") == [["find_ally_tile", "sharded", 10.0, 20.0, 80.0]]
	var r5 := _run({"unit_null": true})
	proof["unit_null_closest_team_throws"] = r5.get("thrown_error") == "NullPointerException" and r5.get("thrown_stage") == "unit_team" and r5.get("ops") == [] and r5.get("closest_called") == false
	var r6 := _run({"unit_null": true, "target_units": false})
	proof["unit_null_tile_team_throws"] = r6.get("thrown_stage") == "unit_team" and r6.get("ops") == [] and r6.get("find_ally_tile_called") == false
	var r7 := _run({"air": false, "ground": true})
	proof["air_ground_ignored"] = r7.get("result") == "ally_unit" and r7.get("ops") == r1.get("ops")
	var r8 := _run({"closest_throws": true})
	proof["closest_throw_propagates"] = r8.get("thrown_stage") == "closest" and r8.get("find_ally_tile_called") == false and r8.get("result") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_REPAIR_BEAM_WEAPON_FIND_TARGET_PROOF " + JSON.stringify(proof))
	get_tree().quit()
