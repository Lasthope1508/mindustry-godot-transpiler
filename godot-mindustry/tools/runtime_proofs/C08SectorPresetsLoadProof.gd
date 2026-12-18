extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_sector_presets_load_state(-1, null)
	proof["full_count_order"] = r0.get("assignments").size() == 46 and r0.get("assignments")[0] == "groundZero" and r0.get("assignments")[28] == "planetaryTerminal" and r0.get("assignments")[29] == "onset" and r0.get("assignments")[45] == "origin" and r0.get("completed") == 46 and r0.get("register_sectors_after") == 28 and r0.get("register_sectors_called") == true
	proof["salt_flats_second"] = r0.get("assignments")[1] == "saltFlats" and r0.get("assignments")[2] == "testingGrounds"
	proof["caldera_name"] = r0.get("assignments")[39] == "caldera" and r0.get("content_names")[39] == "caldera-erekir"
	proof["sector_ids_difficulty"] = r0.get("sector_ids")[0] == 15 and r0.get("sector_ids")[20] == -1 and r0.get("sector_ids")[45] == 12 and r0.get("difficulties")[0] == 1 and r0.get("difficulties")[28] == 10 and r0.get("planets")[28] == "serpulo" and r0.get("planets")[29] == "erekir"
	proof["capture_waves_special"] = r0.get("capture_waves")[0] == 10 and r0.get("capture_waves")[1] == 0 and r0.get("capture_waves")[32] == 9 and r0.get("special_fields").has(["groundZero", "startWaveTimeMultiplier", 3.0]) and r0.get("special_fields").has(["intersect", "attackAfterWaves", true]) and r0.get("special_fields").has(["origin", "isLastSector", true])
	var r1 := state.source_sector_presets_load_state(0, "boom")
	proof["throw_first_leg"] = r1.get("throws") == true and r1.get("error") == "boom" and r1.get("completed") == 0 and r1.get("assignments").size() == 1 and r1.get("register_sectors_called") == false
	var r2 := state.source_sector_presets_load_state(45, "late")
	proof["throw_last_leg"] = r2.get("throws") == true and r2.get("completed") == 45 and r2.get("assignments").size() == 46 and r2.get("register_sectors_called") == true
	var r3 := state.source_sector_presets_load_state(99, null)
	proof["no_throw_past_end"] = r3.get("throws") == false and r3.get("error") == null and r3.get("completed") == 46
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_SECTOR_PRESETS_LOAD_PROOF " + JSON.stringify(proof))
	get_tree().quit()
