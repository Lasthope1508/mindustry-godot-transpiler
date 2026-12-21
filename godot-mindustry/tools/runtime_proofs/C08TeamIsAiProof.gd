extends Node

const state := preload("res://src/game/SourceTeamsRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	proof["waves_ai"] = state.source_team_is_ai_state(true, false, false, false, false).get("is_ai") == true
	proof["attack_ai"] = state.source_team_is_ai_state(false, true, false, false, false).get("is_ai") == true
	proof["campaign_ai"] = state.source_team_is_ai_state(false, false, true, false, false).get("is_ai") == true
	proof["no_mode_not_ai"] = state.source_team_is_ai_state(false, false, false, false, false).get("is_ai") == false
	proof["default_team_not_ai"] = state.source_team_is_ai_state(true, false, false, true, false).get("is_ai") == false
	proof["pvp_not_ai"] = state.source_team_is_ai_state(true, false, false, false, true).get("is_ai") == false
	var r6 := state.source_team_is_ai_state(true, true, true, false, false)
	proof["waves_short_circuits"] = r6.get("attack_mode_evaluated") == false and r6.get("is_campaign_evaluated") == false
	var r7 := state.source_team_is_ai_state(false, false, false, true, true)
	proof["no_mode_skips_rest"] = r7.get("default_team_checked") == false and r7.get("pvp_checked") == false
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_TEAM_IS_AI_PROOF " + JSON.stringify(proof))
	get_tree().quit()
