extends Node

const state := preload("res://src/game/SourceWavesState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	proof["key_1"] = state.source_waves_generate_rand_attack_state(1.5, "r", true, ["g"]).get("spawns") == ["g"]
	proof["key_2"] = state.source_waves_generate_rand_attack_state(1.5, "r", true, []).get("air_only") == false
	proof["key_3"] = state.source_waves_generate_rand_attack_state(1.5, "r", true, []).get("attack") == true
	proof["key_4"] = state.source_waves_generate_rand_attack_state(1.5, "r", false, []).get("attack") == false
	proof["key_5"] = state.source_waves_generate_rand_attack_state(0.25, "r", false, []).get("difficulty") == 0.25
	proof["key_6"] = state.source_waves_generate_rand_attack_state(1.0, null, false, []).get("rand") == null
	proof["key_7"] = state.source_waves_generate_rand_attack_state(1.0, "r2", false, []).get("rand") == "r2"
	proof["key_8"] = state.source_waves_generate_rand_attack_state(1.0, "r", false, null).get("spawns") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_WAVES_GENERATE_RAND_ATTACK_PROOF " + JSON.stringify(proof))
	get_tree().quit()
