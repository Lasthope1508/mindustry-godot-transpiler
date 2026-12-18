extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_weathers_load_state(-1, null)
	proof["full_count_order"] = r0.get("assignments").size() == 6 and r0.get("assignments")[0] == "snow" and r0.get("assignments")[5] == "suspendParticles" and r0.get("completed") == 6
	proof["snow_name_snowing"] = r0.get("content_names")[0] == "snowing" and r0.get("content_names")[5] == "suspend-particles"
	proof["rain_second"] = r0.get("assignments")[1] == "rain"
	proof["fog_overwrite"] = r0.get("overwrites") == [["fog", "noiseLayerSclM", 0.8, 0.6]]
	proof["storm_order"] = r0.get("assignments").find("sandstorm") < r0.get("assignments").find("sporestorm") and r0.get("assignments").find("sporestorm") < r0.get("assignments").find("fog")
	var r1 := state.source_weathers_load_state(0, "boom")
	proof["throw_first_leg"] = r1.get("throws") == true and r1.get("error") == "boom" and r1.get("completed") == 0 and r1.get("assignments").size() == 1
	var r2 := state.source_weathers_load_state(5, "late")
	proof["throw_last_leg"] = r2.get("throws") == true and r2.get("completed") == 5 and r2.get("assignments").size() == 6
	var r3 := state.source_weathers_load_state(11, null)
	proof["no_throw_past_end"] = r3.get("throws") == false and r3.get("error") == null and r3.get("completed") == 6
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_WEATHERS_LOAD_PROOF " + JSON.stringify(proof))
	get_tree().quit()
