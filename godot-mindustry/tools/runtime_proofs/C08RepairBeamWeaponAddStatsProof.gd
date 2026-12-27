extends Node

const state := preload("res://src/game/SourceWeaponsCoreState.gd")

func _run(over: Dictionary) -> Dictionary:
	var d := {"unit_type": "type_token", "table_null": false, "mirror": false, "repair_speed": 0.3, "stat_repair_speed_localized": "Repair speed", "stat_per_second_localized": "/sec", "add_throws": false}
	d.merge(over, true)
	return state.source_repair_beam_weapon_add_stats_state(d["unit_type"], d["table_null"], d["mirror"], d["repair_speed"], d["stat_repair_speed_localized"], d["stat_per_second_localized"], d["add_throws"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["row_then_add_no_super"] = r1.get("ops") == [["row"], ["add", "[lightgray]Repair speed: [white]18 /sec"]] and r1.get("super_called") == false
	proof["default_repair_speed_18"] = r1.get("repair_speed_int") == 18 and r1.get("added_text") == "[lightgray]Repair speed: [white]18 /sec"
	var r3 := _run({"mirror": true})
	proof["mirror_2x_prefix"] = r3.get("added_text") == "[lightgray]Repair speed: 2x [white]18 /sec"
	var r4 := _run({"repair_speed": -0.31})
	proof["negative_truncates_toward_zero"] = r4.get("repair_speed_int") == -18 and r4.get("added_text") == "[lightgray]Repair speed: [white]-18 /sec"
	var r5 := _run({"unit_type": null})
	proof["unit_type_ignored_null"] = r5.get("ops") == r1.get("ops") and r5.get("thrown_error") == null
	var r6 := _run({"table_null": true})
	proof["table_null_row_throws"] = r6.get("thrown_error") == "NullPointerException" and r6.get("thrown_stage") == "table_row" and r6.get("ops") == [] and r6.get("added_text") == null
	var r7 := _run({"add_throws": true})
	proof["add_throw_after_row"] = r7.get("thrown_stage") == "table_add" and r7.get("ops") == [["row"], ["add", "[lightgray]Repair speed: [white]18 /sec"]] and r7.get("super_called") == false
	var r8 := _run({"stat_repair_speed_localized": null, "stat_per_second_localized": null})
	proof["localized_null_stringifies"] = r8.get("added_text") == "[lightgray]null: [white]18 null"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_REPAIR_BEAM_WEAPON_ADD_STATS_PROOF " + JSON.stringify(proof))
	get_tree().quit()
