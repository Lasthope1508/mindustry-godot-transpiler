extends Node

const state := preload("res://src/game/SourceTeamsRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	proof["plain_name"] = state.source_team_to_string_state("sharded").get("to_string") == "sharded"
	proof["empty_name"] = state.source_team_to_string_state("").get("to_string") == ""
	proof["whitespace"] = state.source_team_to_string_state(" a ").get("to_string") == " a "
	proof["unicode"] = state.source_team_to_string_state("đội").get("to_string") == "đội"
	proof["null_value"] = state.source_team_to_string_state(null).get("to_string") == null
	proof["numeric_text"] = state.source_team_to_string_state("007").get("to_string") == "007"
	proof["case_preserved"] = state.source_team_to_string_state("Crux").get("to_string") == "Crux"
	proof["long_name"] = state.source_team_to_string_state("aaaaaaaaaaaaaaaaaaaa").get("to_string").length() == 20
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_TEAM_TO_STRING_PROOF " + JSON.stringify(proof))
	get_tree().quit()
