extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_planet_get_rotation_state(true, 30.0, 100.0, 50.0, 360.0)
	proof["tidal_lock_formula"] = r0.get("rotation") == 60.0
	var r1 := state.source_planet_get_rotation_state(true, -300.0, 0.0, 0.0, 360.0)
	proof["tidal_no_wrap"] = r1.get("rotation") == 390.0
	proof["tidal_offset_not_evaluated"] = r0.get("offset_evaluated") == false and r0.get("orbit_angle_evaluated") == true
	var r2 := state.source_planet_get_rotation_state(false, 30.0, 100.0, 360.0, 720.0)
	proof["offset_plus_time"] = r2.get("rotation") == 280.0
	var r3 := state.source_planet_get_rotation_state(false, 0.0, 350.0, 360.0, 360.0)
	proof["remainder_wraps"] = r3.get("rotation") == 350.0
	var r4 := state.source_planet_get_rotation_state(false, 0.0, -10.0, 0.0, 360.0)
	proof["negative_remainder_sign"] = r4.get("rotation") == -10.0
	var r5 := state.source_planet_get_rotation_state(false, 0.0, 123.5, 0.0, 360.0)
	proof["zero_seconds_offset"] = r5.get("rotation") == 123.5
	proof["orbit_not_evaluated_free"] = r2.get("orbit_angle_evaluated") == false and r2.get("offset_evaluated") == true
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_PLANET_GET_ROTATION_PROOF " + JSON.stringify(proof))
	get_tree().quit()
