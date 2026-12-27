extends Node

const state := preload("res://src/game/SourceWeaponsCoreState.gd")


func _b(over: Dictionary) -> Dictionary:
	var d := {"token": "b", "team": "enemy", "hittable": true, "collides_air": false, "collides_tiles": true, "x": 13.0, "y": 24.0, "damage": 2.0}
	d.merge(over, true)
	return d


func _run(over: Dictionary) -> Dictionary:
	var d := {"unit_null": false, "unit_team": "ally", "x": 10.0, "y": 20.0, "target_range": 100.0, "air": false, "ground": true, "bullets": [_b({})]}
	d.merge(over, true)
	return state.source_point_defense_weapon_find_target_state(d["unit_null"], d["unit_team"], d["x"], d["y"], d["target_range"], d["air"], d["ground"], d["bullets"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["intersect_box_uses_raw_range"] = r1.get("intersect_box") == [-90.0, -80.0, 200.0, 200.0] and r1.get("ops") == [["intersect", -90.0, -80.0, 200.0, 200.0]] and r1.get("result") == "b" and r1.get("result_score") == 25.0
	var r2 := _run({"air": true, "ground": false})
	proof["air_ground_ignored"] = r2.get("result") == "b" and r2.get("intersect_box") == r1.get("intersect_box")
	var r3 := _run({"bullets": [_b({"token": "same", "team": "ally"}), _b({"token": "nohit", "hittable": false}), _b({"token": "ok"})]})
	proof["filter_team_and_hittable_only"] = r3.get("passed_tokens") == ["ok"] and r3.get("evaluated") == 3
	var r4 := _run({"bullets": [_b({"token": "aironly", "collides_air": true, "collides_tiles": false})]})
	proof["air_only_bullet_passes_here"] = r4.get("result") == "aironly" and r4.get("passed_tokens") == ["aironly"]
	var r5 := _run({"bullets": [_b({"token": "far", "x": 30.0, "y": 20.0}), _b({"token": "near", "x": 11.0, "y": 20.0}), _b({"token": "near2", "x": 11.0, "y": 20.0})]})
	proof["nearest_dst2_wins_tie_later"] = r5.get("result") == "near2" and r5.get("scores") == [400.0, 1.0, 1.0]
	var r6 := _run({"bullets": []})
	proof["no_candidate_returns_null"] = r6.get("result") == null and r6.get("result_score") == null and r6.get("evaluated") == 0
	var r7 := _run({"unit_null": true, "bullets": []})
	proof["null_unit_empty_list_no_throw"] = r7.get("result") == null and r7.get("thrown_error") == null
	var r8 := _run({"bullets": [_b({"hittable": null})]})
	var r9 := _run({"bullets": [null]})
	proof["null_type_throws_in_filter"] = r8.get("thrown_stage") == "filter_hittable" and r8.get("thrown_index") == 0 and r9.get("thrown_stage") == "filter_bullet_team"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_POINT_DEFENSE_WEAPON_FIND_TARGET_PROOF " + JSON.stringify(proof))
	get_tree().quit()
