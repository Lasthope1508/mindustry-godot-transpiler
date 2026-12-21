extends Node

const state := preload("res://src/game/SourceTeamsRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var sentinel := {"no_sensed": true}
	proof["name_sensor"] = state.source_team_sense_object_state("name", "crux", sentinel).get("sense_object") == "crux"
	proof["other_sensor_sentinel"] = is_same(state.source_team_sense_object_state("color", "crux", sentinel).get("sense_object"), sentinel)
	proof["id_sensor_sentinel"] = is_same(state.source_team_sense_object_state("id", "crux", sentinel).get("sense_object"), sentinel)
	proof["empty_sensor_sentinel"] = is_same(state.source_team_sense_object_state("", "crux", sentinel).get("sense_object"), sentinel)
	proof["case_sensitive"] = is_same(state.source_team_sense_object_state("Name", "crux", sentinel).get("sense_object"), sentinel)
	proof["null_name"] = state.source_team_sense_object_state("name", null, sentinel).get("sense_object") == null
	proof["empty_name"] = state.source_team_sense_object_state("name", "", sentinel).get("sense_object") == ""
	proof["null_sentinel"] = state.source_team_sense_object_state("health", "crux", null).get("sense_object") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_TEAM_SENSE_OBJECT_PROOF " + JSON.stringify(proof))
	get_tree().quit()
