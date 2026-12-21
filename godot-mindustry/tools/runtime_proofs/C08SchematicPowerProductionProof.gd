extends Node

const state := preload("res://src/game/SourceSchematicState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	proof["empty_zero"] = state.source_schematic_power_production_state([]).get("power_production") == 0.0
	proof["single"] = state.source_schematic_power_production_state([3.5]).get("power_production") == 3.5
	proof["sum"] = state.source_schematic_power_production_state([1.5, 2.25, 0.75]).get("power_production") == 4.5
	proof["non_generator_zeros"] = state.source_schematic_power_production_state([0.0, 2.0, 0.0]).get("power_production") == 2.0
	proof["order_sum"] = state.source_schematic_power_production_state([0.75, 2.25, 1.5]).get("power_production") == 4.5
	proof["negative_value"] = state.source_schematic_power_production_state([2.0, -0.5]).get("power_production") == 1.5
	proof["fractional"] = state.source_schematic_power_production_state([0.125, 0.0625]).get("power_production") == 0.1875
	proof["many_tiles"] = state.source_schematic_power_production_state([1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]).get("power_production") == 8.0
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_SCHEMATIC_POWER_PRODUCTION_PROOF " + JSON.stringify(proof))
	get_tree().quit()
