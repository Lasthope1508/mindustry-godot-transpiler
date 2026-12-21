extends Node

const state := preload("res://src/game/SourceMapsState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	proof["key_1"] = state.source_maps_read_waves_state(false, "", ["x"]).get("waves") == null
	proof["key_2"] = state.source_maps_read_waves_state(false, "[]", ["x"]).get("equals_checked") == false
	proof["key_3"] = state.source_maps_read_waves_state(true, "[]", ["x"]).get("waves") == []
	proof["key_4"] = state.source_maps_read_waves_state(true, "[]", ["x"]).get("json_checked") == false
	proof["key_5"] = state.source_maps_read_waves_state(true, "[{}]", ["x"]).get("waves") == ["x"]
	proof["key_6"] = state.source_maps_read_waves_state(true, " []", ["x"]).get("json_checked") == true
	proof["key_7"] = state.source_maps_read_waves_state(true, "", null).get("waves") == null
	proof["key_8"] = state.source_maps_read_waves_state(true, "[] ", ["y"]).get("waves") == ["y"]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_MAPS_READ_WAVES_PROOF " + JSON.stringify(proof))
	get_tree().quit()
