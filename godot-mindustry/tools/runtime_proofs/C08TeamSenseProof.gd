extends Node

const state := preload("res://src/game/SourceTeamsRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	proof["id_sensor"] = state.source_team_sense_state("id", 7, 1.5).get("sense") == 7.0
	proof["color_sensor"] = state.source_team_sense_state("color", 7, 1.5).get("sense") == 1.5
	proof["other_sensor_nan"] = is_nan(state.source_team_sense_state("health", 7, 1.5).get("sense"))
	proof["empty_sensor_nan"] = is_nan(state.source_team_sense_state("", 7, 1.5).get("sense"))
	proof["case_sensitive"] = is_nan(state.source_team_sense_state("ID", 7, 1.5).get("sense"))
	proof["negative_id"] = state.source_team_sense_state("id", -3, 1.5).get("sense") == -3.0
	proof["zero_id"] = state.source_team_sense_state("id", 0, 1.5).get("sense") == 0.0
	proof["name_sensor_nan"] = is_nan(state.source_team_sense_state("name", 7, 1.5).get("sense"))
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_TEAM_SENSE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
