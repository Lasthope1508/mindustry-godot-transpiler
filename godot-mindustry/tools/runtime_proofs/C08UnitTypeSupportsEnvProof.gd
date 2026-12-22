extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r0 := state.source_unit_type_supports_env_state(1, 0, 0, 0)
	proof["env_zero_false"] = r0.get("supports_env") == false and r0.get("checks") == ["enabled"]
	proof["enabled_match"] = state.source_unit_type_supports_env_state(1, 0, 0, 1).get("supports_env") == true
	var r2 := state.source_unit_type_supports_env_state(2, 0, 0, 1)
	proof["enabled_miss_short_circuits"] = r2.get("supports_env") == false and r2.get("checks") == ["enabled"]
	var r3 := state.source_unit_type_supports_env_state(1, 1, 0, 1)
	proof["disabled_blocks"] = r3.get("supports_env") == false and r3.get("checks") == ["enabled", "disabled"]
	proof["required_satisfied"] = state.source_unit_type_supports_env_state(3, 0, 2, 3).get("supports_env") == true
	proof["required_missing"] = state.source_unit_type_supports_env_state(3, 0, 2, 1).get("supports_env") == false
	proof["required_zero_passes"] = state.source_unit_type_supports_env_state(1, 0, 0, 1).get("checks") == ["enabled", "disabled", "required"]
	proof["multi_bit_env"] = state.source_unit_type_supports_env_state(7, 4, 0, 3).get("supports_env") == true
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_UNIT_TYPE_SUPPORTS_ENV_PROOF " + JSON.stringify(proof))
	get_tree().quit()
