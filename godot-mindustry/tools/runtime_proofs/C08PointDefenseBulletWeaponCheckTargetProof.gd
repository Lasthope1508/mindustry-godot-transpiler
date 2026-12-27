extends Node

const state := preload("res://src/game/SourceWeaponsCoreState.gd")


func _t(over: Dictionary) -> Dictionary:
	var d := {"token": "t", "within": true, "team": "enemy", "is_bullet": true, "type_null": false, "hittable": true}
	d.merge(over, true)
	return d


func _run(over: Dictionary) -> Dictionary:
	var d := {"unit_null": false, "unit_team": "ally", "target": _t({}), "x": 10.0, "y": 20.0, "target_range": 100.0}
	d.merge(over, true)
	return state.source_point_defense_bullet_weapon_check_target_state(d["unit_null"], d["unit_team"], d["target"], d["x"], d["y"], d["target_range"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["valid_enemy_bullet_returns_false"] = r1.get("result") == false and r1.get("valid") == true and r1.get("ops") == [["within", "t", 100.0]]
	var r2 := _run({"target": _t({"within": false})})
	proof["within_false_short_circuits"] = r2.get("result") == true and r2.get("team_read") == false and r2.get("type_read") == false and r2.get("hittable_read") == false
	var r3 := _run({"target": _t({"team": "ally"})})
	proof["same_team_invalid"] = r3.get("result") == true and r3.get("team_read") == true and r3.get("type_read") == false
	var r4 := _run({"target": _t({"is_bullet": false})})
	proof["non_bullet_short_circuits_type"] = r4.get("result") == true and r4.get("type_read") == false and r4.get("hittable_read") == false
	var r5 := _run({"target": _t({"type_null": true, "hittable": null})})
	proof["null_type_invalid_no_throw"] = r5.get("result") == true and r5.get("type_read") == true and r5.get("hittable_read") == false and r5.get("thrown_error") == null
	var r6 := _run({"target": _t({"hittable": false})})
	proof["non_hittable_invalid"] = r6.get("result") == true and r6.get("hittable_read") == true
	var r7 := _run({"target": null})
	proof["null_target_throws_at_within"] = r7.get("thrown_error") == "NullPointerException" and r7.get("thrown_stage") == "target_within" and r7.get("ops") == [] and r7.get("result") == null
	var r8 := _run({"unit_null": true})
	proof["null_unit_throws_inside_within"] = r8.get("thrown_stage") == "within_unit" and r8.get("ops") == [["within", "t", 100.0]] and r8.get("result") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_POINT_DEFENSE_BULLET_WEAPON_CHECK_TARGET_PROOF " + JSON.stringify(proof))
	get_tree().quit()
