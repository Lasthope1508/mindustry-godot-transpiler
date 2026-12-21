extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var costs: Array = ["ControlPathfinder.costGround", "ControlPathfinder.costHover", "ControlPathfinder.costLegs", "ControlPathfinder.costNaval"]
	var r0 := state.source_unit_type_init_path_type_state(-1, null, false, false, false, false, costs)
	proof["ground_default"] = r0.get("flowfield_path_type") == 0 and r0.get("path_cost") == "ControlPathfinder.costGround" and r0.get("path_cost_id") == 0
	var r1 := state.source_unit_type_init_path_type_state(-1, null, true, true, true, true, costs)
	proof["naval_beats_legs"] = r1.get("flowfield_path_type") == 2 and r1.get("path_cost_id") == 3
	var r2 := state.source_unit_type_init_path_type_state(-1, null, false, true, true, true, costs)
	proof["legs_flowfield"] = r2.get("flowfield_path_type") == 1 and r2.get("path_cost_id") == 2
	var r3 := state.source_unit_type_init_path_type_state(-1, null, false, false, true, false, costs)
	proof["flying_none_ground_cost"] = r3.get("flowfield_path_type") == 4 and r3.get("path_cost") == "ControlPathfinder.costGround" and r3.get("path_cost_id") == 0
	var r4 := state.source_unit_type_init_path_type_state(-1, null, false, false, false, true, costs)
	proof["hovering_costs"] = r4.get("flowfield_path_type") == 5 and r4.get("path_cost_id") == 1
	var r5 := state.source_unit_type_init_path_type_state(7, null, true, false, false, false, costs)
	proof["preset_flowfield_kept"] = r5.get("flowfield_path_type") == 7 and r5.get("flowfield_evaluated") == false and r5.get("path_cost_id") == 3
	var r6 := state.source_unit_type_init_path_type_state(-1, "ControlPathfinder.costLegs", true, false, false, false, costs)
	proof["preset_path_cost_kept"] = r6.get("path_cost") == "ControlPathfinder.costLegs" and r6.get("path_cost_evaluated") == false and r6.get("path_cost_id") == 2 and r6.get("flowfield_path_type") == 2
	var r7 := state.source_unit_type_init_path_type_state(0, "ControlPathfinder.costUnknown", false, false, false, false, costs)
	proof["unknown_cost_id_clamped"] = r7.get("path_cost_id") == 0
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_UNIT_TYPE_INIT_PATH_TYPE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
