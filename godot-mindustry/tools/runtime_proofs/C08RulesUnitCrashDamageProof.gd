extends Node

const state := preload("res://src/game/SourceRulesRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	proof["defaults_one"] = state.source_rules_unit_crash_damage_state({}, 1).get("unit_crash_damage") == 1.0
	proof["global_crash_multiplier"] = state.source_rules_unit_crash_damage_state({"unitCrashDamageMultiplier": 2.0}, 1).get("unit_crash_damage") == 2.0
	proof["team_crash_multiplier"] = state.source_rules_unit_crash_damage_state({"teams": {1: {"unitCrashDamageMultiplier": 3.0}}}, 1).get("unit_crash_damage") == 3.0
	var r3 := state.source_rules_unit_crash_damage_state({"unitDamageMultiplier": 2.0, "teams": {1: {"unitDamageMultiplier": 4.0}}}, 1)
	proof["unit_damage_leg"] = r3.get("unit_damage") == 8.0 and r3.get("unit_crash_damage") == 8.0
	var leg: float = PackedFloat32Array([0.1 * 0.3])[0]
	var step: float = PackedFloat32Array([leg * 0.7])[0]
	var expect: float = PackedFloat32Array([step * 1.1])[0]
	var r4 := state.source_rules_unit_crash_damage_state({"unitDamageMultiplier": 0.1, "unitCrashDamageMultiplier": 0.7, "teams": {1: {"unitDamageMultiplier": 0.3, "unitCrashDamageMultiplier": 1.1}}}, 1)
	proof["float32_left_to_right"] = r4.get("unit_damage") == leg and r4.get("unit_crash_damage") == expect
	proof["zero_multiplier"] = state.source_rules_unit_crash_damage_state({"unitCrashDamageMultiplier": 0.0}, 1).get("unit_crash_damage") == 0.0
	proof["negative_multiplier"] = state.source_rules_unit_crash_damage_state({"unitCrashDamageMultiplier": -2.0}, 1).get("unit_crash_damage") == -2.0
	proof["missing_team_defaults"] = state.source_rules_unit_crash_damage_state({"teams": {2: {"unitCrashDamageMultiplier": 5.0}}}, 1).get("unit_crash_damage") == 1.0
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_RULES_UNIT_CRASH_DAMAGE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
