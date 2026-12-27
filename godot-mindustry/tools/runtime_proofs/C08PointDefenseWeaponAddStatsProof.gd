extends Node

const state := preload("res://src/game/SourceWeaponsCoreState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"unit_type": "type_token", "table_null": false, "bundle_format_result": "Point defense", "add_throws": false, "super_throws": false}
	d.merge(over, true)
	return state.source_point_defense_weapon_add_stats_state(d["unit_type"], d["table_null"], d["bundle_format_result"], d["add_throws"], d["super_throws"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["add_then_super_order"] = r1.get("ops") == [["add", "Point defense"], ["super_add_stats", "type_token"]] and r1.get("super_called") == true
	proof["no_row_before_add"] = r1.get("ops")[0] == ["add", "Point defense"]
	var r3 := _run({"bundle_format_result": "[lightgray]raw {0} text"})
	proof["bundle_text_verbatim"] = r3.get("added_text") == "[lightgray]raw {0} text" and r3.get("ops")[0] == ["add", "[lightgray]raw {0} text"]
	var r4 := _run({"bundle_format_result": null})
	proof["null_bundle_text_added"] = r4.get("added_text") == null and r4.get("ops") == [["add", null], ["super_add_stats", "type_token"]] and r4.get("thrown_error") == null
	var r5 := _run({"table_null": true})
	proof["table_null_throws_before_super"] = r5.get("thrown_error") == "NullPointerException" and r5.get("thrown_stage") == "table_add" and r5.get("ops") == [] and r5.get("super_called") == false
	var r6 := _run({"add_throws": true})
	proof["add_throw_skips_super"] = r6.get("thrown_stage") == "table_add" and r6.get("ops") == [["add", "Point defense"]] and r6.get("super_called") == false
	var r7 := _run({"super_throws": true})
	proof["super_throw_after_add"] = r7.get("thrown_stage") == "super_add_stats" and r7.get("ops") == [["add", "Point defense"], ["super_add_stats", "type_token"]] and r7.get("super_called") == true
	var r8 := _run({"unit_type": null})
	proof["unit_type_forwarded_to_super"] = r8.get("ops")[1] == ["super_add_stats", null] and r8.get("thrown_error") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_POINT_DEFENSE_WEAPON_ADD_STATS_PROOF " + JSON.stringify(proof))
	get_tree().quit()
