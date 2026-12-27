extends Node

const state := preload("res://src/game/SourceWeaponsCoreState.gd")

func _target(over: Dictionary) -> Dictionary:
	var t := {"token": "ally", "within": true, "team": "sharded", "is_healthc": true, "damaged": true, "is_valid": true}
	t.merge(over, true)
	return t


func _run(over: Dictionary) -> Dictionary:
	var d := {"unit_null": false, "unit_team": "sharded", "unit_hit_size": 16.0, "target": _target({}), "x": 1.0, "y": 2.0, "target_range": 80.0}
	d.merge(over, true)
	return state.source_repair_beam_weapon_check_target_state(d["unit_null"], d["unit_team"], d["unit_hit_size"], d["target"], d["x"], d["y"], d["target_range"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["valid_same_team_damaged"] = r1.get("valid") == true and r1.get("result") == false and r1.get("is_valid_read") == true
	proof["range_widened_half_hit_size"] = r1.get("eff_range") == 88.0 and r1.get("ops") == [["within", "ally", 88.0]]
	var r3 := _run({"target": _target({"team": "crux"})})
	proof["enemy_team_invalid"] = r3.get("result") == true and r3.get("team_read") == true and r3.get("healthc_read") == false
	var r4 := _run({"target": _target({"damaged": false})})
	proof["undamaged_invalid"] = r4.get("result") == true and r4.get("damaged_read") == true and r4.get("is_valid_read") == false
	var r5 := _run({"target": _target({"is_healthc": false})})
	proof["not_healthc_short_circuits"] = r5.get("result") == true and r5.get("healthc_read") == true and r5.get("damaged_read") == false
	var r6 := _run({"target": _target({"within": false})})
	proof["within_false_short_circuits"] = r6.get("result") == true and r6.get("within_result") == false and r6.get("team_read") == false
	var r7 := _run({"unit_null": true, "target": null})
	proof["unit_null_hit_size_before_within"] = r7.get("thrown_stage") == "unit_hit_size" and r7.get("ops") == [] and r7.get("eff_range") == null
	var r8 := _run({"target": null})
	proof["target_null_within_throws"] = r8.get("thrown_error") == "NullPointerException" and r8.get("thrown_stage") == "target_within" and r8.get("eff_range") == 88.0
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_REPAIR_BEAM_WEAPON_CHECK_TARGET_PROOF " + JSON.stringify(proof))
	get_tree().quit()
