extends Node

const state := preload("res://src/game/SourceWeaponsCoreState.gd")

func _run(over: Dictionary) -> Dictionary:
	var d := {"unit_null": false, "mount_null": false, "mount_shoot": true, "mount_rotate": false, "mining": true, "mine_tile_first": {"drawx": 24.0}, "mine_tile_second": {"drawy": 32.0}, "unit_x": 100.0, "unit_y": 200.0, "unit_rotation": 90.0, "weapon_x": 5.0, "weapon_y": 0.0, "shoot_x": 2.0, "shoot_y": 3.0, "base_rotation": 0.0, "mount_aim_x": -1.0, "mount_aim_y": -2.0, "super_throws": false}
	d.merge(over, true)
	return state.source_mine_weapon_update_state(d["unit_null"], d["mount_null"], d["mount_shoot"], d["mount_rotate"], d["mining"], d["mine_tile_first"], d["mine_tile_second"], d["unit_x"], d["unit_y"], d["unit_rotation"], d["weapon_x"], d["weapon_y"], d["shoot_x"], d["shoot_y"], d["base_rotation"], d["mount_aim_x"], d["mount_aim_y"], d["super_throws"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["mining_aims_at_tile"] = r1.get("aim_x") == 24.0 and r1.get("aim_y") == 32.0 and r1.get("mount_shoot") == false and r1.get("mount_rotate") == true and r1.get("weapon_rotation") == null
	var r2 := _run({"mining": false})
	proof["front_aim_trns_axis"] = r2.get("aim_x") == 107.0 and r2.get("aim_y") == 203.0 and r2.get("weapon_rotation") == 0.0
	var r3 := _run({"mining": false, "unit_rotation": 0.0, "base_rotation": 90.0})
	proof["front_aim_rotation_minus_90"] = absf(float(r3.get("aim_x")) - 102.0) < 0.0001 and absf(float(r3.get("aim_y")) - 198.0) < 0.0001 and r3.get("weapon_rotation") == 0.0
	var r4 := _run({"mount_null": true})
	proof["mount_null_shoot_assign_throws"] = r4.get("thrown_error") == "NullPointerException" and r4.get("thrown_stage") == "mount_shoot" and r4.get("mount_shoot") == true and r4.get("mount_rotate") == false and r4.get("super_called") == false
	var r5 := _run({"unit_null": true})
	proof["unit_null_after_mount_assigns"] = r5.get("thrown_stage") == "unit_mining" and r5.get("mount_shoot") == false and r5.get("mount_rotate") == true and r5.get("aim_x") == -1.0 and r5.get("super_called") == false
	var r6 := _run({"mine_tile_second": null})
	proof["tile_null_second_call_aim_x_kept"] = r6.get("thrown_stage") == "mine_tile_drawy" and r6.get("aim_x") == 24.0 and r6.get("aim_y") == -2.0 and r6.get("super_called") == false
	var r7 := _run({"super_throws": true})
	proof["super_throws_aim_kept"] = r7.get("thrown_stage") == "super_update" and r7.get("aim_x") == 24.0 and r7.get("aim_y") == 32.0 and r7.get("super_called") == true
	proof["super_update_last"] = r1.get("ops") == [["super_update"]] and r1.get("super_called") == true and r1.get("thrown_error") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_MINE_WEAPON_UPDATE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
