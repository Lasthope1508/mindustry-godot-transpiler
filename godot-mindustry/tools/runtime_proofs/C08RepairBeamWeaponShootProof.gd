extends Node

const state := preload("res://src/game/SourceWeaponsCoreState.gd")

func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := state.source_repair_beam_weapon_shoot_state(null, null, 0.0, 0.0, 0.0)
	proof["all_null_noop"] = r1.get("ops") == [] and r1.get("result") == null and r1.get("thrown_error") == null
	var r2 := state.source_repair_beam_weapon_shoot_state("unit", "mount", 10.0, 20.0, 90.0)
	proof["values_ignored"] = r2 == r1
	proof["ops_always_empty"] = r2.get("ops") == [] and r1.get("ops") == []
	proof["no_thrown_ever"] = r2.get("thrown_error") == null and r2.get("thrown_stage") == null
	var r5 := state.source_repair_beam_weapon_shoot_state("unit", "mount", 10.0, 20.0, 90.0)
	proof["repeated_calls_identical"] = r5 == r2
	var r6 := state.source_repair_beam_weapon_shoot_state(null, null, -1.0e30, 1.0e30, -720.0)
	proof["extreme_floats_noop"] = r6 == r1
	var mount := {"target": "ally", "recoil": 0.5, "heat": 0.25}
	var r7 := state.source_repair_beam_weapon_shoot_state("unit", mount, 1.0, 2.0, 3.0)
	proof["mount_target_untouched"] = r7.get("ops") == [] and mount == {"target": "ally", "recoil": 0.5, "heat": 0.25}
	var r8 := state.source_repair_beam_weapon_shoot_state("unit", "mount", 10.0, 20.0, -90.0)
	proof["rotation_ignored"] = r8 == r2
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_REPAIR_BEAM_WEAPON_SHOOT_PROOF " + JSON.stringify(proof))
	get_tree().quit()
