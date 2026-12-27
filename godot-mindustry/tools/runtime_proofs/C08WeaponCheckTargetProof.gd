extends Node

const state := preload("res://src/game/SourceWeaponsCoreState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"unit_null": false, "unit_team": "team_token", "target": "target_token", "x": 10.0, "y": 20.0, "target_range": 100.0, "shoot_y": -12.5, "invalidate_target_result": true}
	d.merge(over, true)
	return state.source_weapon_check_target_state(d["unit_null"], d["unit_team"], d["target"], d["x"], d["y"], d["target_range"], d["shoot_y"], d["invalidate_target_result"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["effective_range_adds_abs_shoot_y"] = r1.get("effective_range") == 112.5 and r1.get("ops") == [["invalidate_target", "target_token", "team_token", 10.0, 20.0, 112.5]]
	proof["invalid_true_verdict_passthrough"] = r1.get("result") == true
	proof["valid_false_verdict_passthrough"] = _run({"invalidate_target_result": false}).get("result") == false
	var r4 := _run({"target": null, "invalidate_target_result": true})
	proof["null_target_forwarded_callee_decides"] = r4.get("target_forwarded") == null and r4.get("result") == true and r4.get("thrown_error") == null
	var r5 := _run({"unit_null": true})
	proof["unit_null_npe_before_callee"] = r5.get("thrown_error") == "NullPointerException" and r5.get("thrown_stage") == "unit_team" and r5.get("ops") == [] and r5.get("result") == null
	proof["zero_shoot_y_range_unchanged"] = _run({"shoot_y": 0.0}).get("effective_range") == 100.0
	proof["target_token_verbatim_in_ops"] = _run({"target": {"kind": "bullet"}}).get("target_forwarded") == {"kind": "bullet"}
	proof["negative_range_kept"] = _run({"target_range": -50.0, "shoot_y": 10.0}).get("effective_range") == -40.0
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_WEAPON_CHECK_TARGET_PROOF " + JSON.stringify(proof))
	get_tree().quit()
