extends Node

const state := preload("res://src/game/SourceTechTreeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_serpulo_tech_tree_load_state(-1, null)
	proof["full_count_order"] = r0.get("assignments").size() == 223 and r0.get("completed") == 223 and r0.get("assignments")[0] == "coreShard" and r0.get("assignments")[1] == "conveyor" and r0.get("assignments")[222] == "Items.plastanium" and r0.get("tech_tree_assigned") == true
	proof["root_and_children"] = r0.get("root_name") == "serpulo" and r0.get("root_content") == "coreShard" and r0.get("kinds")[0] == "nodeRoot" and r0.get("assignments")[23] == "coreFoundation" and r0.get("parents")[23] == 0 and r0.get("assignments")[174] == "groundZero" and r0.get("parents")[174] == 0
	proof["objectives_pinned"] = r0.get("objectives")[4] == [["SectorComplete", "extractionOutpost"]] and r0.get("objectives")[6] == [["SectorComplete", "planetaryTerminal"]] and r0.get("objectives")[184].size() == 9 and r0.get("objectives")[184][8] == ["Research", "tetrativeReconstructor"]
	proof["parents_pinned"] = r0.get("parents")[0] == -1 and r0.get("assignments")[184] == "planetaryTerminal" and r0.get("assignments")[r0.get("parents")[184]] == "littoralShipyard" and r0.get("assignments")[7] == "distributor" and r0.get("assignments")[r0.get("parents")[7]] == "router"
	proof["kind_counts"] = r0.get("kinds").count("node") == 202 and r0.get("kinds").count("nodeProduce") == 20 and r0.get("kinds").count("nodeRoot") == 1
	proof["produce_tail"] = r0.get("kinds")[203] == "nodeProduce" and r0.get("assignments")[203] == "Items.copper" and r0.get("parents")[203] == 0 and r0.get("assignments")[222] == "Items.plastanium" and r0.get("assignments")[r0.get("parents")[222]] == "Liquids.oil"
	var r1 := state.source_serpulo_tech_tree_load_state(0, "boom")
	proof["throw_first_leg"] = r1.get("throws") == true and r1.get("error") == "boom" and r1.get("completed") == 0 and r1.get("assignments").size() == 1 and r1.get("tech_tree_assigned") == false
	var r2 := state.source_serpulo_tech_tree_load_state(222, "late")
	proof["throw_last_leg"] = r2.get("throws") == true and r2.get("completed") == 222 and r2.get("assignments").size() == 223 and r2.get("tech_tree_assigned") == false
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_SERPULO_TECH_TREE_LOAD_PROOF " + JSON.stringify(proof))
	get_tree().quit()
