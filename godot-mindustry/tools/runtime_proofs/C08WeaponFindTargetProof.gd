extends Node

const state := preload("res://src/game/SourceWeaponsCoreState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"unit_null": false, "unit_team": "team_token", "x": 10.0, "y": 20.0, "target_range": 100.0, "shoot_y": -12.5, "air": true, "ground": true, "target_under_blocks": false, "candidate_block_under_bullets": false, "candidate_unit_check_target": true, "closest_target_result": "target_token"}
	d.merge(over, true)
	return state.source_weapon_find_target_state(d["unit_null"], d["unit_team"], d["x"], d["y"], d["target_range"], d["shoot_y"], d["air"], d["ground"], d["target_under_blocks"], d["candidate_block_under_bullets"], d["candidate_unit_check_target"], d["closest_target_result"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["effective_range_adds_abs_negative_shoot_y"] = r1.get("effective_range") == 112.5 and r1.get("ops") == [["closest_target", "team_token", 10.0, 20.0, 112.5]]
	proof["shoot_y_positive_same_effective_range"] = _run({"shoot_y": 12.5}).get("effective_range") == 112.5 and _run({"shoot_y": 0.0}).get("effective_range") == 100.0
	var r3 := _run({"unit_null": true})
	proof["unit_null_npe_before_callee"] = r3.get("thrown_error") == "NullPointerException" and r3.get("thrown_stage") == "unit_team" and r3.get("ops") == [] and r3.get("result") == null
	var r4 := _run({"ground": false, "target_under_blocks": null, "candidate_block_under_bullets": null})
	proof["ground_false_tile_predicate_no_reads"] = r4.get("tile_predicate_result") == false and r4.get("tile_type_read") == false and r4.get("tile_block_read") == false and r4.get("thrown_error") == null
	var r5 := _run({"target_under_blocks": true, "candidate_block_under_bullets": null})
	proof["target_under_blocks_short_circuits_block"] = r5.get("tile_predicate_result") == true and r5.get("tile_type_read") == true and r5.get("tile_block_read") == false and r5.get("thrown_error") == null
	proof["under_bullets_blocks_tile_predicate"] = _run({"candidate_block_under_bullets": true}).get("tile_predicate_result") == false and r1.get("tile_predicate_result") == true and r1.get("tile_block_read") == true
	proof["predicates_forward_and_result_verbatim"] = r1.get("unit_predicate_air") == true and r1.get("unit_predicate_ground") == true and r1.get("candidate_unit_predicate_result") == true and r1.get("result") == "target_token" and _run({"closest_target_result": null}).get("result") == null and _run({"air": false}).get("unit_predicate_air") == false
	var r8 := _run({"target_under_blocks": null})
	var r8b := _run({"candidate_block_under_bullets": null})
	proof["tile_predicate_null_reads_throw"] = r8.get("thrown_stage") == "tile_predicate_target_under_blocks" and r8.get("result") == null and r8b.get("thrown_stage") == "tile_predicate_block" and r8b.get("tile_predicate_result") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_WEAPON_FIND_TARGET_PROOF " + JSON.stringify(proof))
	get_tree().quit()
