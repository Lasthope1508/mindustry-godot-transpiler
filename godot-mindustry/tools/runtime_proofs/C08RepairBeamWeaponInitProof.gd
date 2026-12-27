extends Node

const state := preload("res://src/game/SourceWeaponsCoreState.gd")

func _run(over: Dictionary) -> Dictionary:
	var d := {"always_continuous": true, "continuous": false, "bullet_null": false, "current_heal_percent": 5.0, "fraction_repair_speed": 2.5}
	d.merge(over, true)
	return state.source_repair_beam_weapon_init_state(d["always_continuous"], d["continuous"], d["bullet_null"], d["current_heal_percent"], d["fraction_repair_speed"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["super_first_op"] = r1.get("ops") == [["super_init"]]
	proof["heal_percent_overwritten"] = r1.get("heal_percent") == 2.5 and r1.get("thrown_error") == null
	var r3 := _run({"fraction_repair_speed": 0.0})
	proof["zero_fraction_overwrites"] = r3.get("heal_percent") == 0.0
	var r4 := _run({"bullet_null": true})
	proof["bullet_null_after_super"] = r4.get("thrown_error") == "NullPointerException" and r4.get("thrown_stage") == "bullet_heal_percent" and r4.get("ops") == [["super_init"]] and r4.get("heal_percent") == 5.0
	proof["always_continuous_sets_continuous"] = r1.get("continuous") == true
	var r6 := _run({"always_continuous": false, "continuous": true})
	proof["continuous_kept_when_not_always"] = r6.get("continuous") == true
	var r7 := _run({"fraction_repair_speed": -1.25})
	proof["fraction_verbatim_float"] = r7.get("heal_percent") == -1.25
	proof["continuous_updated_before_bullet_throw"] = r4.get("continuous") == true
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_REPAIR_BEAM_WEAPON_INIT_PROOF " + JSON.stringify(proof))
	get_tree().quit()
