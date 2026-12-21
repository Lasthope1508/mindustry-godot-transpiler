extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var pos := Vector3(0.1, 0.2, 0.3)
	var r0 := state.source_serpulo_planet_generator_get_color_state(pos, "salt", Color(0.2, 0.3, 0.4, 0.9), 0.25, Color(0.8, 0.7, 0.6, 0.1), 0.5)
	proof["salt_swap"] = r0.get("block") == "sand" and r0.get("swapped") == true
	var r1 := state.source_serpulo_planet_generator_get_color_state(pos, "stone", Color(0.2, 0.3, 0.4, 0.9), 0.25, Color(0.8, 0.7, 0.6, 0.1), 0.5)
	proof["non_salt_passthrough"] = r1.get("block") == "stone" and r1.get("swapped") == false
	proof["alpha_from_albedo"] = r1.get("color") == Color(0.2, 0.3, 0.4, 0.75)
	proof["rgb_from_map_color"] = r1.get("color").r == Color(0.2, 0.3, 0.4, 0.9).r and r1.get("color").g == Color(0.2, 0.3, 0.4, 0.9).g and r1.get("color").b == Color(0.2, 0.3, 0.4, 0.9).b
	proof["sand_color_used"] = r0.get("color").r == Color(0.8, 0.7, 0.6, 0.1).r and r0.get("color").g == Color(0.8, 0.7, 0.6, 0.1).g
	proof["sand_albedo_used"] = r0.get("color") == Color(0.8, 0.7, 0.6, 0.5)
	proof["visual_only_true"] = r0.get("ops")[0][0] == "get_block" and r0.get("ops")[0][2] == true
	proof["position_echo"] = r0.get("ops")[0][1] == pos
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_SERPULO_PLANET_GENERATOR_GET_COLOR_PROOF " + JSON.stringify(proof))
	get_tree().quit()
