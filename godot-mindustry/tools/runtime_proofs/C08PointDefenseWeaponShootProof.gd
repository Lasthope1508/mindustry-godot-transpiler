extends Node

const state := preload("res://src/game/SourceWeaponsCoreState.gd")

func _target(over: Dictionary) -> Dictionary:
	var t := {"token": "enemy_bullet", "is_bullet": true, "damage": 50.0, "damage_second": null, "x": 30.0, "y": 40.0}
	t.merge(over, true)
	return t


func _run(over: Dictionary) -> Dictionary:
	var d := {"mount_null": false, "mount_target": _target({}), "bullet_null": false, "bullet_damage": 10.0, "unit_null": false, "unit_damage_multiplier": 2.0, "unit_team": "sharded", "unit_damage_result": 1.5, "color": "white", "shoot_x": 12.0, "shoot_y": 14.0, "rotation": 45.0, "random_result": 1.0, "beam_effect_null": false, "shoot_effect_null": false, "hit_effect_null": false, "shoot_sound_null": false, "beam_effect_throws": false, "shoot_effect_throws": false, "hit_effect_throws": false, "shoot_sound_throws": false, "mount_recoil": 0.25, "mount_heat": 0.5}
	d.merge(over, true)
	return state.source_point_defense_weapon_shoot_state(d["mount_null"], d["mount_target"], d["bullet_null"], d["bullet_damage"], d["unit_null"], d["unit_damage_multiplier"], d["unit_team"], d["unit_damage_result"], d["color"], d["shoot_x"], d["shoot_y"], d["rotation"], d["random_result"], d["beam_effect_null"], d["shoot_effect_null"], d["hit_effect_null"], d["shoot_sound_null"], d["beam_effect_throws"], d["shoot_effect_throws"], d["hit_effect_throws"], d["shoot_sound_throws"], d["mount_recoil"], d["mount_heat"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["damage_above_bullet_damage_setter"] = r1.get("bullet_damage") == 30.0 and r1.get("target_damage_after") == 20.0 and r1.get("target_removed") == false and r1.get("damage_reads") == 2
	var r2 := _run({"mount_target": _target({"damage": 30.0})})
	proof["damage_equal_removes"] = r2.get("target_removed") == true and r2.get("target_damage_after") == null and r2.get("damage_reads") == 1 and r2.get("ops")[0] == ["target_remove", "enemy_bullet"]
	var r3 := _run({"mount_target": _target({"is_bullet": false})})
	var r3b := _run({"mount_target": null})
	proof["non_bullet_target_noop"] = r3.get("ops") == [] and r3.get("mount_recoil") == 0.25 and r3.get("mount_heat") == 0.5 and r3b.get("ops") == [] and r3b.get("thrown_error") == null
	var r4 := _run({"mount_null": true})
	proof["mount_null_target_throws"] = r4.get("thrown_error") == "NullPointerException" and r4.get("thrown_stage") == "mount_target" and r4.get("ops") == []
	proof["bullet_damage_left_to_right"] = r1.get("bullet_damage") == 30.0 and _run({"unit_null": true}).get("thrown_stage") == "unit_damage_multiplier" and _run({"bullet_null": true}).get("thrown_stage") == "bullet_damage"
	var r6 := _run({"beam_effect_throws": true})
	proof["effect_throw_cuts_recoil_heat"] = r6.get("thrown_stage") == "beam_effect_at" and r6.get("target_damage_after") == 20.0 and r6.get("mount_recoil") == 0.25 and r6.get("mount_heat") == 0.5 and r6.get("ops").size() == 2
	proof["effects_order_and_random"] = r1.get("ops") == [["target_damage", "enemy_bullet", 20.0], ["beam_effect_at", 12.0, 14.0, 45.0, "white", "enemy_bullet", 30.0, 40.0], ["shoot_effect_at", 12.0, 14.0, 45.0, "white"], ["hit_effect_at", 30.0, 40.0, "white"], ["shoot_sound_at", 12.0, 14.0, 1.0]]
	proof["recoil_heat_hard_assign"] = r1.get("mount_recoil") == 1.0 and r1.get("mount_heat") == 1.0 and r1.get("thrown_error") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_POINT_DEFENSE_WEAPON_SHOOT_PROOF " + JSON.stringify(proof))
	get_tree().quit()
