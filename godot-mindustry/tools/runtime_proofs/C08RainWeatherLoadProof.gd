extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_rain_weather_load_state(12)
	proof["super_first"] = r0.get("ops")[0] == ["super_load"]
	proof["twelve_splashes"] = r0.get("splashes").size() == 12
	proof["splash_names"] = r0.get("splashes")[3] == "splash-3"
	proof["order_ascending"] = r0.get("splashes") == ["splash-0", "splash-1", "splash-2", "splash-3", "splash-4", "splash-5", "splash-6", "splash-7", "splash-8", "splash-9", "splash-10", "splash-11"]
	var r1 := state.source_rain_weather_load_state(0)
	proof["zero_length"] = r1.get("splashes").is_empty() and r1.get("ops") == [["super_load"]]
	var r2 := state.source_rain_weather_load_state(-3)
	proof["negative_length"] = r2.get("splashes").is_empty()
	proof["ops_match_splashes"] = r0.get("ops").size() == 13 and r0.get("ops")[1] == ["atlas_find", "splash-0"]
	proof["first_last"] = r0.get("splashes")[0] == "splash-0" and r0.get("splashes")[11] == "splash-11"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_RAIN_WEATHER_LOAD_PROOF " + JSON.stringify(proof))
	get_tree().quit()
