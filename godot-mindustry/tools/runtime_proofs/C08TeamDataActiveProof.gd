extends Node

const state := preload("res://src/game/SourceTeamsRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var empty := {"cores": [], "buildings": [], "units": []}
	proof["wave_team_waves_true"] = state.source_team_data_active_state(empty, 2, {"wave_team": 2, "waves": true}).get("active") == true
	proof["wave_team_no_waves_false"] = state.source_team_data_active_state(empty, 2, {"wave_team": 2, "waves": false}).get("active") == false
	proof["cores_true"] = state.source_team_data_active_state({"cores": ["c"], "buildings": [], "units": []}, 1, {"wave_team": 2, "waves": true}).get("active") == true
	proof["buildings_true"] = state.source_team_data_active_state({"cores": [], "buildings": ["b"], "units": []}, 1, {"wave_team": 2, "waves": false}).get("active") == true
	proof["neoplastic_units_true"] = state.source_team_data_active_state({"cores": [], "buildings": [], "units": ["u"]}, 6, {"wave_team": 2, "waves": false}).get("active") == true
	proof["non_neoplastic_units_false"] = state.source_team_data_active_state({"cores": [], "buildings": [], "units": ["u"]}, 1, {"wave_team": 2, "waves": false}).get("active") == false
	proof["empty_false"] = state.source_team_data_active_state(empty, 1, {"wave_team": 2, "waves": true}).get("active") == false
	proof["bool_not_int"] = typeof(state.source_team_data_active_state(empty, 1, {"wave_team": 2, "waves": true}).get("active")) == TYPE_BOOL
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_TEAM_DATA_ACTIVE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
