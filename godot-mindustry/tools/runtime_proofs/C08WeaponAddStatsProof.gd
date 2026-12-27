extends Node

const state := preload("res://src/game/SourceWeaponsCoreState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"unit_type": "unit", "table_null": false, "inaccuracy": 2.5, "stat_inaccuracy_localized": "Inaccuracy", "stat_degrees_localized": "degrees", "always_continuous": false, "reload": 30.0, "bullet": "bullet", "bullet_kill_shooter": false, "stat_reload_localized": "Reload", "mirror": false, "shoot": "shoot", "shoot_shots": 1, "stat_per_second_localized": "per second"}
	d.merge(over, true)
	return state.source_weapon_add_stats_state(d["unit_type"], d["table_null"], d["inaccuracy"], d["stat_inaccuracy_localized"], d["stat_degrees_localized"], d["always_continuous"], d["reload"], d["bullet"], d["bullet_kill_shooter"], d["stat_reload_localized"], d["mirror"], d["shoot"], d["shoot_shots"], d["stat_per_second_localized"])


func _ready() -> void:
	var proof: Dictionary = {}
	var both := _run({})
	proof["both_blocks_ops_order"] = both.get("ops") == [["row"], ["add", "[lightgray]Inaccuracy: [white]2 degrees"], ["row"], ["add", "[lightgray]Reload: [white]2 per second"], ["ammo_display", "unit", "bullet", false]] and both.get("thrown_error") == null
	var half := _run({"inaccuracy": 0.5})
	proof["inaccuracy_half_shows_zero"] = half.get("inaccuracy_int") == 0 and half.get("ops")[1] == ["add", "[lightgray]Inaccuracy: [white]0 degrees"]
	var zero := _run({"inaccuracy": 0.0})
	proof["inaccuracy_zero_skips_block"] = zero.get("inaccuracy_block") == false and zero.get("ops").size() == 3 and zero.get("ammo_displayed") == true
	var cont := _run({"inaccuracy": 0.0, "always_continuous": true, "bullet": null})
	proof["always_continuous_skips_reload_without_bullet_read"] = cont.get("thrown_error") == null and cont.get("reload_block") == false and cont.get("ops") == [["ammo_display", "unit", null, false]]
	var nobullet := _run({"bullet": null})
	proof["bullet_null_throws_after_inaccuracy_block"] = nobullet.get("thrown_error") == "NullPointerException" and nobullet.get("thrown_stage") == "bullet_kill_shooter" and nobullet.get("ops").size() == 2 and nobullet.get("ammo_displayed") == false
	var noshoot := _run({"inaccuracy": 0.0, "shoot": null})
	proof["shoot_null_throws_after_row"] = noshoot.get("thrown_stage") == "shoot_shots" and noshoot.get("ops") == [["row"]] and noshoot.get("ammo_displayed") == false
	var mir := _run({"inaccuracy": 0.0, "mirror": true, "reload": 7.0})
	var prec1 := _run({"inaccuracy": 0.0, "reload": 10000.0, "shoot_shots": 201})
	var prec2 := _run({"inaccuracy": 0.0, "reload": 24.0})
	proof["mirror_prefix_and_auto_fixed_truncate"] = mir.get("auto_fixed") == "8.57" and mir.get("ops")[1] == ["add", "[lightgray]Reload: 2x [white]8.57 per second"] and prec1.get("auto_fixed") == "1.2" and prec2.get("auto_fixed") == "2.5"
	var nullunit := _run({"unit_type": null, "inaccuracy": 0.0, "always_continuous": true})
	proof["ammo_always_with_null_unit"] = nullunit.get("ops") == [["ammo_display", null, "bullet", false]] and nullunit.get("ammo_displayed") == true
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_WEAPON_ADD_STATS_PROOF " + JSON.stringify(proof))
	get_tree().quit()
