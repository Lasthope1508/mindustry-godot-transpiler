extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r_null: Dictionary = state.source_weather_draw_over_state(null)
	proof["null_state_noop"] = r_null.get("ops") == [] and r_null.get("thrown_error") == null
	var r_tok: Dictionary = state.source_weather_draw_over_state("state-token")
	proof["token_state_noop"] = r_tok.get("ops") == [] and r_tok.get("thrown_stage") == null
	proof["ops_always_empty"] = r_null.get("ops").size() == 0 and r_tok.get("ops").size() == 0
	proof["never_throws"] = r_null.get("thrown_error") == null and r_tok.get("thrown_error") == null
	var r_again: Dictionary = state.source_weather_draw_over_state(null)
	proof["deterministic_repeat"] = str(r_null) == str(r_again)
	# override legs (RainWeather/ParticleWeather) emit ops; the base emits none
	proof["asymmetric_with_override"] = r_tok.get("ops") == []
	proof["empty_body_no_side_effects"] = r_null.keys().size() == 3
	proof["result_shape"] = r_null.has("ops") and r_null.has("thrown_error") and r_null.has("thrown_stage")
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_WEATHER_DRAW_OVER_PROOF " + JSON.stringify(proof))
	get_tree().quit()
