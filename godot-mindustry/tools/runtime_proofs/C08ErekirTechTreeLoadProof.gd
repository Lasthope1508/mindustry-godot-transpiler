extends Node

const state := preload("res://src/game/SourceTechTreeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_erekir_tech_tree_load_state(-1, null)
	proof["full_count_order"] = r0.get("assignments").size() == 152 and r0.get("completed") == 152 and r0.get("assignments")[0] == "coreBastion" and r0.get("assignments")[1] == "duct" and r0.get("assignments")[151] == "Items.phaseFabric" and r0.get("tech_tree_assigned") == true
	proof["root_and_children"] = r0.get("root_name") == "erekir" and r0.get("root_content") == "coreBastion" and r0.get("root_flag") == true and r0.get("kinds")[0] == "nodeRoot" and r0.get("assignments")[117] == "onset" and r0.get("parents")[117] == 0
	proof["objectives_pinned"] = r0.get("objectives")[1] == [["OnPlanet", "Planets.erekir"]] and r0.get("objectives")[87].size() == 4 and r0.get("objectives")[132].size() == 8 and r0.get("objectives")[132][7] == ["Research", "neoplasiaReactor"]
	proof["parents_pinned"] = r0.get("parents")[0] == -1 and r0.get("assignments")[132] == "origin" and r0.get("assignments")[r0.get("parents")[132]] == "karst" and r0.get("assignments")[133] == "peaks" and r0.get("assignments")[r0.get("parents")[133]] == "marsh"
	proof["cost_multipliers"] = r0.get("rebalance_called") == true and r0.get("cost_default") == 0.9 and r0.get("cost_overrides") == [["oxide", 0.5], ["surgeAlloy", 0.7], ["carbide", 0.3], ["phaseFabric", 0.2]] and r0.get("context_cost_assigned") == true
	proof["produce_tail"] = r0.get("kinds")[134] == "nodeProduce" and r0.get("assignments")[134] == "Items.beryllium" and r0.get("parents")[134] == 0 and r0.get("kinds").count("nodeProduce") == 18 and r0.get("kinds").count("node") == 133
	var r1 := state.source_erekir_tech_tree_load_state(0, "boom")
	proof["throw_first_leg"] = r1.get("throws") == true and r1.get("error") == "boom" and r1.get("completed") == 0 and r1.get("assignments").size() == 1 and r1.get("tech_tree_assigned") == false and r1.get("context_cost_assigned") == false and r1.get("rebalance_called") == true
	var r2 := state.source_erekir_tech_tree_load_state(151, "late")
	proof["throw_last_leg"] = r2.get("throws") == true and r2.get("completed") == 151 and r2.get("assignments").size() == 152 and r2.get("tech_tree_assigned") == false and r2.get("context_cost_assigned") == true
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_EREKIR_TECH_TREE_LOAD_PROOF " + JSON.stringify(proof))
	get_tree().quit()
