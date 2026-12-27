extends Node

const state := preload("res://src/game/SourceWeaponsCoreState.gd")


func _b(over: Dictionary) -> Dictionary:
	var d := {"token": "b", "team": "enemy", "hittable": true, "collides_air": false, "collides_tiles": true, "x": 13.0, "y": 24.0, "damage": 2.0}
	d.merge(over, true)
	return d


func _run(over: Dictionary) -> Dictionary:
	var d := {"unit_null": false, "unit_team": "ally", "x": 10.0, "y": 20.0, "target_range": 100.0, "air": true, "ground": false, "damage_target_weight": 10.0, "bullets": [_b({})]}
	d.merge(over, true)
	return state.source_point_defense_bullet_weapon_find_target_state(d["unit_null"], d["unit_team"], d["x"], d["y"], d["target_range"], d["air"], d["ground"], d["damage_target_weight"], d["bullets"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["intersect_box_uses_raw_range"] = r1.get("intersect_box") == [-90.0, -80.0, 200.0, 200.0] and r1.get("ops") == [["intersect", -90.0, -80.0, 200.0, 200.0]] and r1.get("result") == "b" and r1.get("result_score") == 5.0
	var r2 := _run({"air": false, "ground": true})
	proof["air_ground_shooty_ignored"] = r2.get("result") == "b" and r2.get("intersect_box") == r1.get("intersect_box")
	var r3 := _run({"bullets": [_b({"token": "same", "team": "ally"}), _b({"token": "nohit", "hittable": false}), _b({"token": "aironly", "collides_air": true, "collides_tiles": false}), _b({"token": "both", "collides_air": true, "collides_tiles": true})]})
	proof["filter_excludes_team_hittable_air_only"] = r3.get("passed_tokens") == ["both"] and r3.get("result") == "both" and r3.get("evaluated") == 4
	var r4 := _run({"bullets": [_b({"token": "near", "x": 11.0, "y": 20.0, "damage": 0.0}), _b({"token": "heavy", "x": 30.0, "y": 20.0, "damage": 50.0})]})
	proof["damage_weight_can_go_negative"] = r4.get("result") == "heavy" and r4.get("scores") == [1.0, -100.0] and r4.get("result_score") == -100.0
	var r5 := _run({"bullets": [_b({"token": "first"}), _b({"token": "second"})]})
	proof["tie_later_bullet_wins"] = r5.get("result") == "second" and r5.get("scores") == [5.0, 5.0]
	var r6 := _run({"bullets": [_b({"team": "ally"})]})
	proof["no_candidate_returns_null"] = r6.get("result") == null and r6.get("result_score") == null and r6.get("passed_tokens") == []
	var r7 := _run({"unit_null": true, "bullets": []})
	proof["null_unit_empty_list_no_throw"] = r7.get("result") == null and r7.get("thrown_error") == null and r7.get("evaluated") == 0
	var r8 := _run({"bullets": [_b({"hittable": null})]})
	var r9 := _run({"bullets": [null]})
	var r10 := _run({"unit_null": true})
	proof["null_type_and_null_bullet_throw_in_filter"] = r8.get("thrown_stage") == "filter_hittable" and r8.get("thrown_index") == 0 and r9.get("thrown_stage") == "filter_bullet_team" and r10.get("thrown_stage") == "filter_unit_team"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_POINT_DEFENSE_BULLET_WEAPON_FIND_TARGET_PROOF " + JSON.stringify(proof))
	get_tree().quit()
