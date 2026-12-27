extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")

func _run(over: Dictionary) -> Dictionary:
	var splashes: Array = []
	splashes.resize(12)
	var d := {"splashes": splashes, "size_max": 40.0, "density": 1200.0, "state_null": false, "intensity": 0.75, "opacity": 0.5, "splash_time_scale": 22.0, "stroke": 0.75, "color": "7a95eaff", "liquid": "water", "draw_splashes_throws": false}
	d.merge(over, true)
	return state.source_rain_weather_draw_under_state(d["splashes"], d["size_max"], d["density"], d["state_null"], d["intensity"], d["opacity"], d["splash_time_scale"], d["stroke"], d["color"], d["liquid"], d["draw_splashes_throws"])


func _ready() -> void:
	var proof: Dictionary = {}
	var splashes: Array = ["s0", null, "s2", null, null, null, null, null, null, null, null, "s11"]
	var r1 := _run({"splashes": splashes, "size_max": 2.0, "density": 3.0, "intensity": 4.0, "opacity": 5.0, "splash_time_scale": 6.0, "stroke": 7.0, "color": "color_token", "liquid": "liquid_token"})
	proof["draw_splashes_args_order_exact"] = r1.get("ops") == [["draw_splashes", splashes, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, "color_token", "liquid_token"]]
	proof["splashes_forwarded_with_null_elements"] = r1.get("ops")[0][1].size() == 12 and r1.get("ops")[0][1][1] == null and r1.get("ops")[0][1][11] == "s11"
	var r2 := _run({})
	proof["defaults_forwarded_exact"] = r2.get("ops")[0][2] == 40.0 and r2.get("ops")[0][3] == 1200.0 and r2.get("ops")[0][6] == 22.0 and r2.get("ops")[0][7] == 0.75 and r2.get("ops")[0][8] == "7a95eaff" and r2.get("ops")[0][9] == "water" and r2.get("draw_splashes_called") == true
	var r3 := _run({"state_null": true})
	proof["state_null_throws_at_intensity"] = r3.get("thrown_error") == "NullPointerException" and r3.get("thrown_stage") == "state_intensity"
	proof["state_null_opacity_not_read"] = r3.get("fields_read") == ["splashes", "size_max", "density"] and r3.get("ops") == [] and r3.get("draw_splashes_called") == false
	var r4 := _run({"intensity": 2.5, "opacity": 1.25})
	proof["intensity_opacity_forwarded_verbatim"] = r4.get("ops")[0][4] == 2.5 and r4.get("ops")[0][5] == 1.25
	var r5 := _run({"draw_splashes_throws": true})
	proof["draw_splashes_throws_after_forward"] = r5.get("ops").size() == 1 and r5.get("thrown_error") == "DrawSplashesThrow" and r5.get("thrown_stage") == "draw_splashes" and r5.get("draw_splashes_called") == true
	proof["fields_read_order_exact"] = r2.get("fields_read") == ["splashes", "size_max", "density", "state_intensity", "state_opacity", "splash_time_scale", "stroke", "color", "liquid"]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_RAIN_WEATHER_DRAW_UNDER_PROOF " + JSON.stringify(proof))
	get_tree().quit()
