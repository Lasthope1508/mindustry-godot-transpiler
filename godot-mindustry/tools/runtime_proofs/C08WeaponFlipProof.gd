extends Node

const state := preload("res://src/game/SourceWeaponsCoreState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"x": 3.0, "shoot_x": -2.0, "base_rotation": 15.0, "flip_sprite": false, "shoot": "pattern", "shoot_copy_result": "pattern_copy", "shoot_copy_throws": false, "shoot_flip_throws": false}
	d.merge(over, true)
	return state.source_weapon_flip_state(d["x"], d["shoot_x"], d["base_rotation"], d["flip_sprite"], d["shoot"], d["shoot_copy_result"], d["shoot_copy_throws"], d["shoot_flip_throws"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r := _run({})
	proof["negates_all_three"] = r.get("x") == -3.0 and r.get("shoot_x") == 2.0 and r.get("base_rotation") == -15.0
	proof["flip_sprite_toggles_both_ways"] = r.get("flip_sprite") == true and _run({"flip_sprite": true}).get("flip_sprite") == false
	proof["copy_assigned_then_flipped_original_untouched"] = r.get("shoot") == "pattern_copy" and r.get("original_shoot_flipped") == false and r.get("ops") == [["shoot_copy", "pattern"], ["shoot_flip", "pattern_copy"]]
	var negzero := _run({"base_rotation": 0.0})
	var bytes := PackedFloat32Array([negzero.get("base_rotation")]).to_byte_array()
	proof["negative_zero_base_rotation"] = negzero.get("base_rotation") == 0.0 and (bytes[3] & 0x80) != 0
	var noshoot := _run({"shoot": null})
	proof["shoot_null_assignments_done_then_throw"] = noshoot.get("thrown_error") == "NullPointerException" and noshoot.get("thrown_stage") == "shoot_copy" and noshoot.get("x") == -3.0 and noshoot.get("flip_sprite") == true and noshoot.get("shoot") == null
	var copythrow := _run({"shoot_copy_throws": true})
	proof["copy_throws_keeps_original_pattern"] = copythrow.get("thrown_stage") == "shoot_copy" and copythrow.get("shoot") == "pattern" and copythrow.get("ops") == [["shoot_copy", "pattern"]]
	var flipthrow := _run({"shoot_flip_throws": true})
	proof["flip_throws_keeps_copy_assigned"] = flipthrow.get("thrown_stage") == "shoot_flip" and flipthrow.get("shoot") == "pattern_copy"
	var twice := _run({"x": r.get("x"), "shoot_x": r.get("shoot_x"), "base_rotation": r.get("base_rotation"), "flip_sprite": r.get("flip_sprite"), "shoot": r.get("shoot"), "shoot_copy_result": "pattern_copy2"})
	proof["double_flip_restores_values"] = twice.get("x") == 3.0 and twice.get("shoot_x") == -2.0 and twice.get("base_rotation") == 15.0 and twice.get("flip_sprite") == false
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_WEAPON_FLIP_PROOF " + JSON.stringify(proof))
	get_tree().quit()
