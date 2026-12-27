extends Node

const state := preload("res://src/game/SourceWeaponsCoreState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"unit": "unit_token", "mount": "mount_token", "mount_null": false, "mount_target": {"token": "target_bullet", "is_bullet": true}, "bullet": "bullet_token", "bullet_null": false, "bullet_data": "old_data", "super_throws": false}
	d.merge(over, true)
	return state.source_point_defense_bullet_weapon_handle_bullet_state(d["unit"], d["mount"], d["mount_null"], d["mount_target"], d["bullet"], d["bullet_null"], d["bullet_data"], d["super_throws"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["super_runs_first_then_assigns"] = r1.get("ops") == [["super_handle_bullet", "unit_token", "mount_token", "bullet_token"]] and r1.get("assigned") == true and r1.get("data_result") == "target_bullet"
	var r2 := _run({"mount_target": null})
	proof["null_target_keeps_old_data"] = r2.get("assigned") == false and r2.get("data_result") == "old_data" and r2.get("thrown_error") == null
	var r3 := _run({"mount_target": {"token": "unit_target", "is_bullet": false}})
	proof["non_bullet_target_keeps_old_data"] = r3.get("assigned") == false and r3.get("data_result") == "old_data"
	var r4 := _run({"super_throws": true})
	proof["super_throw_skips_assignment"] = r4.get("thrown_stage") == "super_handle_bullet" and r4.get("assigned") == false and r4.get("data_result") == "old_data"
	var r5 := _run({"mount_null": true})
	proof["mount_null_throws_after_super"] = r5.get("thrown_error") == "NullPointerException" and r5.get("thrown_stage") == "mount_target" and r5.get("ops") == [["super_handle_bullet", "unit_token", "mount_token", "bullet_token"]]
	var r6 := _run({"bullet_null": true})
	proof["bullet_null_throws_only_on_assign_leg"] = r6.get("thrown_stage") == "bullet_data" and r6.get("assigned") == false and r6.get("data_result") == "old_data"
	var r7 := _run({"bullet_null": true, "mount_target": null})
	proof["bullet_null_safe_when_no_assign"] = r7.get("thrown_error") == null and r7.get("data_result") == "old_data"
	var r8 := _run({"mount_target": {"token": {"kind": "bullet", "id": 7}, "is_bullet": true}})
	proof["assigned_token_verbatim"] = r8.get("data_result") == {"kind": "bullet", "id": 7}
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_POINT_DEFENSE_BULLET_WEAPON_HANDLE_BULLET_PROOF " + JSON.stringify(proof))
	get_tree().quit()
