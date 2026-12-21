extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	proof["key_1"] = state.source_map_objectives_clear_state(["a", "b"]).get("all") == []
	proof["key_2"] = state.source_map_objectives_clear_state(["a", "b"]).get("cleared_count") == 2
	proof["key_3"] = state.source_map_objectives_clear_state([]).get("cleared_count") == 0
	proof["key_4"] = state.source_map_objectives_clear_state(["a"]).get("ops") == [["all_clear"]]
	proof["key_5"] = state.source_map_objectives_clear_state([null]).get("cleared_count") == 1
	proof["key_6"] = state.source_map_objectives_clear_state(["a", "a", "a"]).get("cleared_count") == 3
	proof["key_7"] = state.source_map_objectives_clear_state([]).get("all") == []
	proof["key_8"] = state.source_map_objectives_clear_state([{"name": "x"}]).get("all").size() == 0
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_MAP_OBJECTIVES_CLEAR_PROOF " + JSON.stringify(proof))
	get_tree().quit()
