extends Node

const state := preload("res://src/game/SourceWeaponsCoreState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var base := {"super_throws": false, "unit_null": false, "mining": true, "rotate": true, "mount_null": false, "mount_rotation": 0.0, "mount_recoil": 2.0, "unit_rotation": 90.0, "unit_x": 10.0, "unit_y": 20.0, "weapon_x": 5.0, "weapon_y": 0.0, "shoot_x": 1.0, "shoot_y": 3.0, "time": 0.0, "unit_type_null": false, "prior_z": 42.0, "beam_throws": false}
	var run := func(over: Dictionary) -> Dictionary:
		var d := base.duplicate()
		d.merge(over, true)
		return state.source_mine_weapon_draw_state(d["super_throws"], d["unit_null"], d["mining"], d["rotate"], d["mount_null"], d["mount_rotation"], d["mount_recoil"], d["unit_rotation"], d["unit_x"], d["unit_y"], d["weapon_x"], d["weapon_y"], d["shoot_x"], d["shoot_y"], d["time"], d["unit_type_null"], d["prior_z"], d["beam_throws"])
	var r1: Dictionary = run.call({"mining": false, "mount_null": true})
	proof["super_first_gate_closed"] = r1.get("ops") == [["super_draw"]] and r1.get("gate") == false and r1.get("thrown_error") == null and r1.get("z_saved") == null
	var r2: Dictionary = run.call({})
	# absin(0,1.1,0.5)=0.25 so sY=3.25; wx=15, wy=18, px=16, py=21.25
	proof["beam_geometry_sy_absin"] = absf(r2.get("s_y") - 3.25) < 0.001 and absf(r2.get("px") - 16.0) < 0.000001 and absf(r2.get("py") - 21.25) < 0.001 and r2.get("ops").size() == 3 and r2.get("z_restored") == true
	var r3: Dictionary = run.call({"rotate": false, "mount_rotation": 77.0})
	proof["rotate_false_ignores_mount_rotation"] = absf(r3.get("weapon_rotation") - 0.0) < 0.000001 and absf(r3.get("py") - 21.25) < 0.001
	var r4: Dictionary = run.call({"mount_null": true})
	proof["mount_null_rotate_explodes"] = r4.get("thrown_stage") == "mount_rotation" and r4.get("ops") == [["super_draw"]] and r4.get("wx") == null
	var r5: Dictionary = run.call({"mount_null": true, "rotate": false})
	proof["mount_null_no_rotate_recoil"] = r5.get("thrown_stage") == "mount_recoil" and absf(r5.get("weapon_rotation") - 0.0) < 0.000001 and r5.get("wx") == null
	var r6: Dictionary = run.call({"unit_null": true})
	proof["unit_null_after_super"] = r6.get("thrown_stage") == "unit_mining" and r6.get("ops") == [["super_draw"]] and r6.get("gate") == null
	var r7: Dictionary = run.call({"unit_type_null": true})
	proof["type_null_after_geometry"] = r7.get("thrown_stage") == "unit_type" and absf(r7.get("px") - 16.0) < 0.001 and r7.get("ops") == [["super_draw"]] and r7.get("z_restored") == false
	var r8: Dictionary = run.call({"beam_throws": true})
	proof["beam_throw_no_z_restore"] = r8.get("thrown_stage") == "draw_mining_beam" and r8.get("z_restored") == false and r8.get("ops").size() == 2
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_MINE_WEAPON_DRAW_PROOF " + JSON.stringify(proof))
	get_tree().quit()
