extends Node

const state := preload("res://src/game/SourceWeaponsCoreState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"rotate": true, "unit_null": false, "unit_rotation": 30.0, "unit_x": 0.0, "unit_y": 0.0, "mount_null": false, "mount_rotation": 15.0, "mount_aim_x": 10.0, "mount_aim_y": 0.0, "bullet_x": 0.0, "bullet_y": 0.0, "base_rotation": 90.0}
	d.merge(over, true)
	return state.source_weapon_bullet_rotation_state(d["rotate"], d["unit_null"], d["unit_rotation"], d["unit_x"], d["unit_y"], d["mount_null"], d["mount_rotation"], d["mount_aim_x"], d["mount_aim_y"], d["bullet_x"], d["bullet_y"], d["base_rotation"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["rotate_adds_unit_and_mount_no_base"] = r1.get("bullet_rotation") == 45.0 and r1.get("base_rotation_added") == false and r1.get("bullet_position_read") == false and r1.get("aim_read") == false
	proof["rotate_negative_angles_no_normalize"] = _run({"unit_rotation": -170.0, "mount_rotation": -30.0}).get("bullet_rotation") == -200.0
	var r3 := _run({"mount_null": true})
	proof["rotate_mount_null_npe_mount_rotation"] = r3.get("thrown_error") == "NullPointerException" and r3.get("thrown_stage") == "mount_rotation" and r3.get("bullet_rotation") == null
	var r4 := _run({"unit_null": true, "mount_null": true})
	proof["rotate_unit_null_npe_unit_rotation"] = r4.get("thrown_stage") == "unit_rotation" and r4.get("bullet_rotation") == null
	var r5 := _run({"rotate": false, "base_rotation": 5.0})
	proof["fixed_leg_formula_straight_aim"] = r5.get("bullet_rotation") == 35.0 and r5.get("angle_bullet_to_aim") == 0.0 and r5.get("angle_unit_to_aim") == 0.0 and r5.get("base_rotation_added") == true
	var r6 := _run({"rotate": false, "base_rotation": 5.0, "unit_x": 10.0, "mount_aim_x": 0.0, "mount_aim_y": 10.0})
	proof["fixed_leg_angle_offsets_no_normalize"] = abs(r6.get("bullet_rotation") - -10.0) < 0.0001 and abs(r6.get("angle_bullet_to_aim") - 90.0) < 0.0001 and abs(r6.get("angle_unit_to_aim") - 135.0) < 0.0001
	var r7 := _run({"rotate": false, "mount_null": true, "unit_null": true})
	proof["fixed_mount_null_npe_aim_before_unit"] = r7.get("thrown_stage") == "mount_aim_x" and r7.get("bullet_rotation") == null and r7.get("angle_bullet_to_aim") == null
	var r8 := _run({"rotate": false, "unit_null": true})
	proof["fixed_unit_null_after_angle_computed"] = r8.get("thrown_stage") == "unit_rotation" and r8.get("angle_bullet_to_aim") == 0.0 and r8.get("bullet_rotation") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_WEAPON_BULLET_ROTATION_PROOF " + JSON.stringify(proof))
	get_tree().quit()
