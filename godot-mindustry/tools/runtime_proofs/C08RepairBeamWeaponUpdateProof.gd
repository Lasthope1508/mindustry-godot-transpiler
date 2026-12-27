extends Node

const state := preload("res://src/game/SourceWeaponsCoreState.gd")

func _target(over: Dictionary) -> Dictionary:
	var t := {"token": "b1", "is_building": true, "is_healthc": true, "damaged": true, "x": 40.0, "y": 0.0, "block": "block1", "max_health": 200.0, "was_recently_damaged": false}
	t.merge(over, true)
	return t

func _run(over: Dictionary) -> Dictionary:
	var d := {"super_throws": false, "unit_null": false, "unit_x": 0.0, "unit_y": 0.0, "unit_rotation": 90.0, "unit_team": "ally", "weapon_x": 8.0, "weapon_y": 0.0, "mount_null": false, "mount_is_heal": true, "mount_shoot": true, "mount_target": _target({}), "auto_target": true, "rotate": true, "shoot_cone": 10.0, "heal_target": "old", "heal_aim_x": 88.0, "heal_aim_y": 0.0, "heal_last_end_x": 0.0, "heal_last_end_y": 0.0, "bullet_null": false, "bullet_range": 40.0, "target_buildings": false, "target_units": true, "raycast_builds": {}, "heal_strength": 0.0, "heal_effect_timer": 0.5, "time_delta": 1.0, "reload": 1.0, "heal_effect_null": false, "heal_color": "heal_color", "heal_effect_throws": false, "heal_throws": false, "repair_speed": 0.3, "fraction_repair_speed": 0.0, "recent_damage_multiplier": 0.1}
	d.merge(over, true)
	return state.source_repair_beam_weapon_update_state(d["super_throws"], d["unit_null"], d["unit_x"], d["unit_y"], d["unit_rotation"], d["unit_team"], d["weapon_x"], d["weapon_y"], d["mount_null"], d["mount_is_heal"], d["mount_shoot"], d["mount_target"], d["auto_target"], d["rotate"], d["shoot_cone"], d["heal_target"], d["heal_aim_x"], d["heal_aim_y"], d["heal_last_end_x"], d["heal_last_end_y"], d["bullet_null"], d["bullet_range"], d["target_buildings"], d["target_units"], d["raycast_builds"], d["heal_strength"], d["heal_effect_timer"], d["time_delta"], d["reload"], d["heal_effect_null"], d["heal_color"], d["heal_effect_throws"], d["heal_throws"], d["repair_speed"], d["fraction_repair_speed"], d["recent_damage_multiplier"])


func _ready() -> void:
	var proof: Dictionary = {}
	# auto: strength lerps toward 1, effect fires and timer resets, heal runs
	var r1 := _run({})
	proof["auto_strength_effect_heal"] = r1.get("weapon_rotation") == 0.0 and r1.get("wx") == 8.0 and r1.get("wy") == 0.0 and is_equal_approx(float(r1.get("strength")), 0.2) and r1.get("effect_fired") == true and r1.get("effect_timer") == 0.0 and is_equal_approx(float(r1.get("heal_amount")), 0.06) and r1.get("heal_target") == "old" and r1.get("thrown_error") == null
	# manual: aim limited to range, raycast snaps to first ally damaged building
	var builds := {"3,0": {"token": "enemy", "team": "foe", "damaged": true}, "4,0": {"token": "ally_ok", "team": "ally", "damaged": false}, "5,0": {"token": "ally_hurt", "team": "ally", "damaged": true}}
	var r2 := _run({"auto_target": false, "target_buildings": true, "raycast_builds": builds, "mount_target": null})
	proof["manual_limit_raycast_snap"] = r2.get("raycast_cells") == [[1, 0], [2, 0], [3, 0], [4, 0], [5, 0]] and r2.get("heal_target") == "ally_hurt" and r2.get("last_end_x") == 40.0 and r2.get("last_end_y") == 0.0 and is_equal_approx(float(r2.get("strength")), 0.2) and r2.get("effect_fired") == false
	# manual cone: aim outside cone with rotate off turns canShoot off
	var r3 := _run({"auto_target": false, "rotate": false, "heal_aim_x": 8.0, "heal_aim_y": -80.0, "bullet_range": 200.0, "heal_strength": 1.0})
	proof["cone_turns_off_can_shoot"] = r3.get("can_shoot") == false and is_equal_approx(float(r3.get("aim_angle")), 270.0) and r3.get("within_result") == false and is_equal_approx(float(r3.get("strength")), 0.8) and r3.get("effect_timer") == 0.5 and r3.get("heal_amount") == null
	# super throw first; wrong cast; null mount; null unit
	var r4a := _run({"super_throws": true})
	var r4b := _run({"mount_is_heal": false})
	var r4c := _run({"mount_null": true})
	var r4d := _run({"unit_null": true})
	proof["super_cast_null_order"] = r4a.get("thrown_stage") == "super_update" and r4a.get("weapon_rotation") == null and r4b.get("thrown_error") == "ClassCastException" and r4b.get("wx") == 8.0 and r4c.get("thrown_stage") == "mount_shoot" and r4d.get("thrown_stage") == "unit_rotation"
	# bullet null explodes in range() after sub, before limit/add
	var r5 := _run({"auto_target": false, "mount_shoot": false, "bullet_null": true, "heal_last_end_x": 88.0, "heal_last_end_y": 0.0, "mount_target": null})
	proof["bullet_null_after_sub"] = r5.get("thrown_stage") == "bullet_range" and r5.get("last_end_x") == 80.0 and r5.get("last_end_y") == 0.0 and r5.get("heal_target") == null
	# effect timer only increments past the damaged leg; heal still runs
	var r6a := _run({"mount_target": _target({"damaged": false})})
	var r6b := _run({"heal_effect_timer": 0.0, "time_delta": 0.5})
	proof["effect_timer_gating"] = r6a.get("effect_timer") == 0.5 and r6a.get("effect_fired") == false and r6a.get("heal_amount") != null and r6b.get("effect_timer") == 0.5 and r6b.get("effect_fired") == false
	# heal effect throw keeps incremented timer and cuts the heal leg
	var r7 := _run({"heal_effect_throws": true})
	proof["effect_throw_keeps_timer"] = r7.get("thrown_stage") == "heal_effect_at" and r7.get("effect_timer") == 1.5 and r7.get("heal_amount") == null
	# fraction + recent-damage multiplier formula, left to right
	var r8 := _run({"heal_strength": 1.0, "time_delta": 0.5, "fraction_repair_speed": 2.0, "mount_target": _target({"was_recently_damaged": true})})
	proof["fraction_recent_formula"] = is_equal_approx(float(r8.get("base_amount")), 2.15) and is_equal_approx(float(r8.get("heal_amount")), 0.215) and r8.get("strength") == 1.0
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_REPAIR_BEAM_WEAPON_UPDATE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
