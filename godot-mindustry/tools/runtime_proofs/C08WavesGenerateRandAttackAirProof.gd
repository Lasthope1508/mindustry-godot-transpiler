extends Node

const state := preload("res://src/game/SourceWavesState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	proof["key_1"] = state.source_waves_generate_rand_attack_air_state(1.5, "r", true, true, ["g"]).get("spawns") == ["g"]
	proof["key_2"] = state.source_waves_generate_rand_attack_air_state(1.5, "r", true, true, []).get("naval") == false
	proof["key_3"] = state.source_waves_generate_rand_attack_air_state(1.5, "r", true, true, []).get("air_only") == true
	proof["key_4"] = state.source_waves_generate_rand_attack_air_state(1.5, "r", false, false, []).get("attack") == false
	proof["key_5"] = state.source_waves_generate_rand_attack_air_state(0.25, "r", false, false, []).get("difficulty") == 0.25
	proof["key_6"] = state.source_waves_generate_rand_attack_air_state(1.0, null, false, false, []).get("rand") == null
	proof["key_7"] = state.source_waves_generate_rand_attack_air_state(1.0, "r2", false, true, []).get("rand") == "r2"
	proof["key_8"] = state.source_waves_generate_rand_attack_air_state(1.0, "r", false, false, null).get("spawns") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_WAVES_GENERATE_RAND_ATTACK_AIR_PROOF " + JSON.stringify(proof))
	get_tree().quit()
