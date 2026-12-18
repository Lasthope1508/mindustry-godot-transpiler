extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_items_load_state(-1, null)
	proof["full_count_order"] = r0.get("assignments").size() == 22 and r0.get("assignments")[0] == "copper" and r0.get("assignments")[21] == "dormantCyst" and r0.get("completed") == 22
	proof["kebab_names"] = r0.get("content_names")[11] == "phase-fabric" and r0.get("content_names")[20] == "fissile-matter"
	proof["serpulo_list"] = r0.get("serpulo_items").size() == 16 and r0.get("serpulo_items")[0] == "scrap" and r0.get("serpulo_items")[15] == "metaglass"
	proof["scrap_assigned_ninth"] = r0.get("assignments").find("scrap") == 8
	proof["hidden_last_two"] = r0.get("assignments")[20] == "fissileMatter" and r0.get("assignments")[21] == "dormantCyst"
	var r1 := state.source_items_load_state(0, "boom")
	proof["throw_first_leg"] = r1.get("throws") == true and r1.get("error") == "boom" and r1.get("completed") == 0 and r1.get("assignments").size() == 1
	var r2 := state.source_items_load_state(21, "late")
	proof["throw_last_leg"] = r2.get("throws") == true and r2.get("completed") == 21 and r2.get("assignments").size() == 22
	var r3 := state.source_items_load_state(27, null)
	proof["no_throw_past_end"] = r3.get("throws") == false and r3.get("error") == null and r3.get("completed") == 22
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_ITEMS_LOAD_PROOF " + JSON.stringify(proof))
	get_tree().quit()
