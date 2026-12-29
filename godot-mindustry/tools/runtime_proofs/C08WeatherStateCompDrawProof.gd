extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var run := func(alpha: float, draw_weather: bool, settings: bool, opacity: float, weather_null: bool, mult: float, execute: bool, over_throws: bool, under_throws: bool) -> Dictionary:
		return state.source_weather_state_comp_draw_state(alpha, draw_weather, settings, opacity, weather_null, mult, execute, over_throws, under_throws)
	# alpha at/below 0.0001f strict: later legs never read
	var g1: Dictionary = run.call(0.0001, true, true, 0.5, false, 0.8, true, false, false)
	var g1b: Dictionary = run.call(0.0, true, true, 0.5, false, 0.8, true, false, false)
	proof["guard_short_circuit_alpha"] = g1.get("registered") == [] and g1.get("draw_weather_read") == false and g1.get("settings_read") == false and g1b.get("registered") == []
	var g2: Dictionary = run.call(0.5, false, true, 0.5, false, 0.8, true, false, false)
	var g3: Dictionary = run.call(0.5, true, false, 0.5, false, 0.8, true, false, false)
	proof["guard_short_circuit_flags"] = g2.get("draw_weather_read") == true and g2.get("settings_read") == false and g2.get("registered") == [] and g3.get("settings_read") == true and g3.get("registered") == []
	var r1: Dictionary = run.call(0.5, true, true, 0.5, false, 0.8, false, false, false)
	proof["registration_order_layers"] = r1.get("registered") == [[130.0, "weather"], [20.0, "debris"]] and r1.get("lambda_ops") == [] and r1.get("alpha") == null
	var r2: Dictionary = run.call(0.5, true, true, 0.5, false, 0.8, true, false, false)
	var ops: Array = r2.get("lambda_ops")
	proof["lambda_execution_layer_order"] = ops.size() == 6 and ops[0][0] == "alpha" and ops[1] == ["draw_under", "self"] and ops[2] == ["reset"] and ops[4] == ["draw_over", "self"] and ops[5] == ["reset"]
	proof["alpha_product_float32"] = absf(r2.get("alpha") - 0.2) < 0.00001 and absf(ops[0][1] - 0.2) < 0.00001
	var n1: Dictionary = run.call(0.5, true, true, 0.5, true, 0.8, false, false, false)
	proof["null_weather_registration_ok"] = n1.get("registered").size() == 2 and n1.get("thrown_error") == null
	var n2: Dictionary = run.call(0.5, true, true, 0.5, true, 0.8, true, false, false)
	proof["null_weather_lambda_explodes"] = n2.get("thrown_stage") == "weather_opacity_multiplier" and n2.get("lambda_ops") == [] and n2.get("registered").size() == 2
	var t1: Dictionary = run.call(0.5, true, true, 0.5, false, 0.8, true, false, true)
	var t2: Dictionary = run.call(0.5, true, true, 0.5, false, 0.8, true, true, false)
	proof["throw_skips_reset"] = t1.get("thrown_stage") == "draw_under" and t1.get("lambda_ops").size() == 2 and t2.get("thrown_stage") == "draw_over" and t2.get("lambda_ops").size() == 5
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_WEATHER_STATE_COMP_DRAW_PROOF " + JSON.stringify(proof))
	get_tree().quit()
