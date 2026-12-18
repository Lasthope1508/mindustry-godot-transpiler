extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_unit_types_load_state(-1, null)
	proof["full_count_order"] = r0.get("assignments").size() == 61 and r0.get("completed") == 61 and r0.get("assignments")[0] == "dagger" and r0.get("assignments")[1] == "mace" and r0.get("assignments")[60] == "assemblyDrone" and r0.get("throws") == false
	proof["region_counts"] = r0.get("regions").count("ground attack") == 5 and r0.get("regions").count("erekir - neoplasm") == 2 and r0.get("regions").count("core") == 3 and r0.get("regions").count("internal + special") == 3 and r0.get("regions")[38] == "erekir - tank" and r0.get("regions")[53] == "erekir - neoplasm"
	proof["type_counts"] = r0.get("types").count("UnitType") == 39 and r0.get("types").count("ErekirUnitType") == 15 and r0.get("types").count("TankUnitType") == 5 and r0.get("types").count("NeoplasmUnitType") == 2
	proof["name_mismatch"] = r0.get("content_names")[60] == "assembly-drone" and r0.get("assignments")[60] == "assemblyDrone" and r0.get("content_names")[0] == "dagger"
	proof["mid_pins"] = r0.get("assignments")[9] == "corvus" and r0.get("assignments")[35] == "alpha" and r0.get("assignments")[38] == "stell" and r0.get("types")[38] == "TankUnitType" and r0.get("assignments")[43] == "merui" and r0.get("types")[43] == "ErekirUnitType" and r0.get("assignments")[53] == "renale" and r0.get("types")[53] == "NeoplasmUnitType"
	proof["last_pins"] = r0.get("assignments")[55] == "evoke" and r0.get("assignments")[58] == "block" and r0.get("assignments")[59] == "manifold" and r0.get("regions")[58] == "internal + special"
	var r1 := state.source_unit_types_load_state(0, "boom")
	proof["throw_first_leg"] = r1.get("throws") == true and r1.get("error") == "boom" and r1.get("completed") == 0 and r1.get("assignments").size() == 1
	var r2 := state.source_unit_types_load_state(60, "late")
	proof["throw_last_leg"] = r2.get("throws") == true and r2.get("completed") == 60 and r2.get("assignments").size() == 61 and r2.get("assignments")[60] == "assemblyDrone"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_UNIT_TYPES_LOAD_PROOF " + JSON.stringify(proof))
	get_tree().quit()
