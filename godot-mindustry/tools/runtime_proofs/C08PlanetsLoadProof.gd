extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_planets_load_state(-1, null)
	proof["full_count_order"] = r0.get("assignments").size() == 7 and r0.get("assignments")[0] == "sun" and r0.get("assignments")[6] == "verilus" and r0.get("completed") == 7
	proof["tantros_fifth"] = r0.get("assignments").find("tantros") == 4
	proof["parents"] = r0.get("parents") == [null, "sun", "erekir", "sun", "sun", "sun", "sun"]
	proof["asteroid_legs"] = r0.get("assignments")[2] == "gier" and r0.get("assignments")[3] == "notva" and r0.get("assignments")[6] == "verilus"
	proof["serpulo_sixth"] = r0.get("assignments")[5] == "serpulo" and r0.get("content_names")[5] == "serpulo"
	var r1 := state.source_planets_load_state(0, "boom")
	proof["throw_first_leg"] = r1.get("throws") == true and r1.get("error") == "boom" and r1.get("completed") == 0 and r1.get("assignments").size() == 1
	var r2 := state.source_planets_load_state(6, "late")
	proof["throw_last_leg"] = r2.get("throws") == true and r2.get("completed") == 6 and r2.get("assignments").size() == 7
	var r3 := state.source_planets_load_state(12, null)
	proof["no_throw_past_end"] = r3.get("throws") == false and r3.get("error") == null and r3.get("completed") == 7
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_PLANETS_LOAD_PROOF " + JSON.stringify(proof))
	get_tree().quit()
