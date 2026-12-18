extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_particle_weather_update_state(2.0, 0.5, 1.0, 3.0, -1.0, ["u1", "u2"])
	proof["impulse_all_units"] = r0.get("ops") == [["impulse", "u1", 3.0, -1.0], ["impulse", "u2", 3.0, -1.0]]
	var r1 := state.source_particle_weather_update_state(0.001, 1.0, 1.0, 1.0, 1.0, ["u"])
	proof["threshold_strict_equal"] = r1.get("ops").is_empty() and r1.get("windx") == null
	var r2 := state.source_particle_weather_update_state(0.0005, 1.0, 1.0, 1.0, 1.0, ["u"])
	proof["below_threshold_noop"] = r2.get("ops").is_empty()
	var r3 := state.source_particle_weather_update_state(-1.0, 1.0, 1.0, 1.0, 1.0, ["u"])
	proof["negative_speed_noop"] = r3.get("ops").is_empty() and r3.get("speed") == -1.0
	var r4 := state.source_particle_weather_update_state(NAN, 1.0, 1.0, 1.0, 1.0, ["u"])
	proof["nan_speed_noop"] = r4.get("ops").is_empty() and is_nan(r4.get("speed"))
	proof["wind_components"] = r0.get("windx") == 3.0 and r0.get("windy") == -1.0
	var r5 := state.source_particle_weather_update_state(2.0, 1.0, 1.0, 1.0, 2.0, [])
	proof["zero_units"] = r5.get("ops").is_empty() and r5.get("windx") == 2.0
	proof["speed_product"] = r0.get("speed") == 1.0
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_PARTICLE_WEATHER_UPDATE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
