extends Node

const state := preload("res://src/game/SourceWeaponsCoreState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var base := {"super_throws": false, "unit_null": false, "mount_null": false, "mount_is_heal": true, "can_shoot": true, "unit_rotation": 90.0, "unit_x": 10.0, "unit_y": 20.0, "weapon_x": 5.0, "weapon_y": 0.0, "mount_rotation": 30.0, "shoot_y": 3.0, "unit_id": 7, "mount_target": "target", "mount_target_sized": true, "controllable": false, "unit_team": "team", "heal_strength": 0.5, "pulse_stroke": 2.0, "pulse_radius": 6.0, "beam_width": 1.0, "width_sin_scl": 4.0, "width_sin_mag": 2.0, "time": 0.0, "heal_last_end": "last_end", "heal_offset": "offset", "laser_color": "lc", "laser_top_color": "ltc", "laser": "laser", "laser_end": "laser_end", "laser_top": "laser_top", "laser_top_end": "laser_top_end", "prior_z": 42.0, "beam_throws": false}
	var run := func(over: Dictionary) -> Dictionary:
		var d := base.duplicate()
		d.merge(over, true)
		return state.source_repair_beam_weapon_draw_state(d["super_throws"], d["unit_null"], d["mount_null"], d["mount_is_heal"], d["can_shoot"], d["unit_rotation"], d["unit_x"], d["unit_y"], d["weapon_x"], d["weapon_y"], d["mount_rotation"], d["shoot_y"], d["unit_id"], d["mount_target"], d["mount_target_sized"], d["controllable"], d["unit_team"], d["heal_strength"], d["pulse_stroke"], d["pulse_radius"], d["beam_width"], d["width_sin_scl"], d["width_sin_mag"], d["time"], d["heal_last_end"], d["heal_offset"], d["laser_color"], d["laser_top_color"], d["laser"], d["laser_end"], d["laser_top"], d["laser_top_end"], d["prior_z"], d["beam_throws"])
	var r1: Dictionary = run.call({"mount_is_heal": false, "unit_null": true})
	proof["super_first_cast_before_can_shoot"] = r1.get("thrown_stage") == "mount_cast" and r1.get("ops") == [["super_draw"]] and r1.get("can_shoot") == null
	var r2: Dictionary = run.call({"can_shoot": false})
	proof["gate_closed_no_beam"] = r2.get("ops") == [["super_draw"]] and r2.get("can_shoot") == false and r2.get("wx") == null and r2.get("thrown_error") == null
	var r3: Dictionary = run.call({})
	# weaponRotation=0, wx=15, wy=20, angle=90+30=120, absin(4,2) at time 0 = 1 so width=2
	proof["beam_args_and_width"] = absf(r3.get("wx") - 15.0) < 0.000001 and absf(r3.get("wy") - 20.0) < 0.000001 and absf(r3.get("beam_angle") - 120.0) < 0.000001 and absf(r3.get("beam_width_value") - 2.0) < 0.001 and r3.get("beam_target") == "target" and r3.get("ops").size() == 3 and r3.get("z_restored") == true
	var r4: Dictionary = run.call({"controllable": true})
	proof["controllable_nulls_target"] = r4.get("beam_target") == null and r4.get("ops").size() == 3 and r4.get("thrown_error") == null
	var r5: Dictionary = run.call({"mount_null": true, "mount_is_heal": false})
	proof["mount_null_explodes_at_rotation"] = r5.get("thrown_stage") == "mount_rotation" and absf(r5.get("wx") - 15.0) < 0.000001 and absf(r5.get("z_saved") - 42.0) < 0.000001 and r5.get("ops") == [["super_draw"]]
	var r6: Dictionary = run.call({"mount_is_heal": false, "can_shoot": false})
	proof["wrong_mount_cast"] = r6.get("thrown_error") == "ClassCastException" and r6.get("thrown_stage") == "mount_cast" and r6.get("can_shoot") == null
	var r7: Dictionary = run.call({"unit_null": true})
	proof["unit_null_after_cast"] = r7.get("thrown_stage") == "unit_can_shoot" and r7.get("ops") == [["super_draw"]] and r7.get("can_shoot") == null
	var r8: Dictionary = run.call({"beam_throws": true})
	proof["beam_throw_no_z_restore"] = r8.get("thrown_stage") == "draw_beam" and r8.get("z_restored") == false and r8.get("ops").size() == 2
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_REPAIR_BEAM_WEAPON_DRAW_PROOF " + JSON.stringify(proof))
	get_tree().quit()
