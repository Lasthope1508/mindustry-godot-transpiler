extends Node

const state := preload("res://src/game/SourceWavesState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	proof["key_1"] = state.source_waves_generate_state(1.0, ["g"]).get("spawns") == ["g"]
	proof["key_2"] = state.source_waves_generate_state(1.0, []).get("scaled_difficulty") == 1.0
	proof["key_3"] = state.source_waves_generate_state(0.0, []).get("scaled_difficulty") == 0.0
	proof["key_4"] = state.source_waves_generate_state(2.0, []).get("scaled_difficulty") > 2.0
	proof["key_5"] = state.source_waves_generate_state(0.5, []).get("scaled_difficulty") < 0.5
	proof["key_6"] = state.source_waves_generate_state(1.0, []).get("rand_new") == true
	proof["key_7"] = state.source_waves_generate_state(1.0, []).get("attack") == false
	proof["key_8"] = state.source_waves_generate_state(1.0, null).get("spawns") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_WAVES_GENERATE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
