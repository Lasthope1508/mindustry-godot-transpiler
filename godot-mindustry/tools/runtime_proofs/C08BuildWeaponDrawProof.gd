extends Node

const state := preload("res://src/game/SourceWeaponsCoreState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var base := {"super_throws": false, "unit_null": false, "actively_building": true, "rotate": true, "mount_null": false, "mount_rotation": 0.0, "mount_recoil": 2.0, "unit_rotation": 90.0, "unit_x": 10.0, "unit_y": 20.0, "weapon_x": 5.0, "weapon_y": 0.0, "shoot_x": 1.0, "shoot_y": 3.0, "prior_z": 42.0, "beam_throws": false}
	var run := func(over: Dictionary) -> Dictionary:
		var d := base.duplicate()
		d.merge(over, true)
		return state.source_build_weapon_draw_state(d["super_throws"], d["unit_null"], d["actively_building"], d["rotate"], d["mount_null"], d["mount_rotation"], d["mount_recoil"], d["unit_rotation"], d["unit_x"], d["unit_y"], d["weapon_x"], d["weapon_y"], d["shoot_x"], d["shoot_y"], d["prior_z"], d["beam_throws"])
	var r1: Dictionary = run.call({"actively_building": false, "mount_null": true})
	proof["super_first_gate_closed"] = r1.get("ops") == [["super_draw"]] and r1.get("gate") == false and r1.get("thrown_error") == null and r1.get("z_saved") == null
	var r2: Dictionary = run.call({})
	# rotation=0, weaponRotation=0; wx=10+5+0=15, wy=20+0-2=18, px=16, py=21
	proof["beam_geometry"] = r2.get("ops") == [["super_draw"], ["draw_building_beam", 16.0, 21.0], ["draw_z", 42.0]] and absf(r2.get("wx") - 15.0) < 0.000001 and absf(r2.get("wy") - 18.0) < 0.000001 and r2.get("z_restored") == true and r2.get("thrown_error") == null
	var r3: Dictionary = run.call({"rotate": false, "mount_rotation": 77.0})
	proof["rotate_false_ignores_mount_rotation"] = absf(r3.get("weapon_rotation") - 0.0) < 0.000001 and absf(r3.get("px") - 16.0) < 0.000001
	var r4: Dictionary = run.call({"mount_null": true})
	proof["mount_null_rotate_explodes"] = r4.get("thrown_stage") == "mount_rotation" and r4.get("ops") == [["super_draw"]] and absf(r4.get("z_saved") - 42.0) < 0.000001 and r4.get("wx") == null
	var r5: Dictionary = run.call({"mount_null": true, "rotate": false})
	proof["mount_null_no_rotate_recoil"] = r5.get("thrown_stage") == "mount_recoil" and absf(r5.get("weapon_rotation") - 0.0) < 0.000001 and r5.get("wx") == null
	var r6: Dictionary = run.call({"unit_null": true})
	proof["unit_null_after_super"] = r6.get("thrown_stage") == "unit_actively_building" and r6.get("ops") == [["super_draw"]] and r6.get("gate") == null
	var r7: Dictionary = run.call({"super_throws": true, "unit_null": true})
	proof["super_throw_cuts_gate"] = r7.get("thrown_stage") == "super_draw" and r7.get("gate") == null and r7.get("ops") == [["super_draw"]]
	var r8: Dictionary = run.call({"beam_throws": true})
	proof["beam_throw_no_z_restore"] = r8.get("thrown_stage") == "draw_building_beam" and r8.get("z_restored") == false and r8.get("ops").size() == 2
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_BUILD_WEAPON_DRAW_PROOF " + JSON.stringify(proof))
	get_tree().quit()
