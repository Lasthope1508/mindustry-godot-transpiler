extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_blocks_load_state(-1, null, 16)
	proof["count_425"] = r0.get("assignments").size() == 425 and r0.get("completed") == 425 and r0.get("throws") == false and r0.get("error") == null
	proof["first_air_last_world_switch"] = r0.get("assignments")[0] == "air" and r0.get("assignments")[424] == "worldSwitch" and r0.get("content_names")[424] == "world-switch" and r0.get("assignments")[404] == "launchPad"
	proof["construct_1_to_16"] = r0.get("construct_blocks") == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
	proof["legacy_five"] = r0.get("legacy") == ["legacy-mech-pad", "legacy-unit-factory", "legacy-unit-factory-air", "legacy-unit-factory-ground", "command-center"]
	var r1 := state.source_blocks_load_state(0, "boom", 16)
	proof["throw_at_0"] = r1.get("assignments") == ["air"] and r1.get("completed") == 0 and r1.get("throws") == true and r1.get("error") == "boom" and r1.get("construct_blocks") == [] and r1.get("legacy") == []
	var r2 := state.source_blocks_load_state(4, "boom", 16)
	proof["throw_before_construct"] = r2.get("assignments").size() == 5 and r2.get("assignments")[4] == "cliff" and r2.get("construct_blocks") == []
	var r3 := state.source_blocks_load_state(403, "boom", 16)
	proof["throw_before_legacy"] = r3.get("assignments").size() == 404 and r3.get("legacy") == [] and r3.get("construct_blocks").size() == 16
	var seen: Array = []
	for region in r0.get("regions"):
		if not seen.has(region):
			seen.append(region)
	proof["regions_order"] = seen.size() == 16 and r0.get("regions")[0] == "environment" and r0.get("regions")[424] == "logic"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_BLOCKS_LOAD_PROOF " + JSON.stringify(proof))
	get_tree().quit()
