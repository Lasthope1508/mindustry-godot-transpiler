extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_liquids_load_state(-1, null)
	proof["full_count_order"] = r0.get("assignments").size() == 11 and r0.get("assignments")[0] == "water" and r0.get("assignments")[10] == "cyanogen" and r0.get("completed") == 11
	proof["neoplasm_before_arkycite"] = r0.get("assignments").find("neoplasm") == 4 and r0.get("assignments").find("arkycite") == 5
	proof["can_stay_on_oil"] = r0.get("can_stay_on").get("oil") == ["water"]
	proof["can_stay_on_neoplasm"] = r0.get("can_stay_on").get("neoplasm") == ["water", "oil", "cryofluid", "arkycite"]
	proof["gases_last_four"] = r0.get("assignments").slice(7) == ["ozone", "hydrogen", "nitrogen", "cyanogen"]
	var r1 := state.source_liquids_load_state(0, "boom")
	proof["throw_first_leg"] = r1.get("throws") == true and r1.get("error") == "boom" and r1.get("completed") == 0 and r1.get("assignments").size() == 1
	var r2 := state.source_liquids_load_state(10, "late")
	proof["throw_last_leg"] = r2.get("throws") == true and r2.get("completed") == 10 and r2.get("assignments").size() == 11
	var r3 := state.source_liquids_load_state(16, null)
	proof["no_throw_past_end"] = r3.get("throws") == false and r3.get("error") == null and r3.get("completed") == 11
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_LIQUIDS_LOAD_PROOF " + JSON.stringify(proof))
	get_tree().quit()
