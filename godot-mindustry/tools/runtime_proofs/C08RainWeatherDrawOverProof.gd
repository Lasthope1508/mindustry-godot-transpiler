extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")

func _run(over: Dictionary) -> Dictionary:
	var d := {"size_min": 8.0, "size_max": 40.0, "xspeed": 1.5, "yspeed": 5.0, "density": 1200.0, "state_null": false, "intensity": 0.75, "stroke": 0.75, "color": "7a95eaff", "draw_rain_throws": false}
	d.merge(over, true)
	return state.source_rain_weather_draw_over_state(d["size_min"], d["size_max"], d["xspeed"], d["yspeed"], d["density"], d["state_null"], d["intensity"], d["stroke"], d["color"], d["draw_rain_throws"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({"size_min": 1.0, "size_max": 2.0, "xspeed": 3.0, "yspeed": 4.0, "density": 5.0, "intensity": 6.0, "stroke": 7.0, "color": "color_token"})
	proof["draw_rain_args_order_xspeed_before_yspeed"] = r1.get("ops") == [["draw_rain", 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, "color_token"]]
	var r2 := _run({})
	proof["defaults_forwarded_exact"] = r2.get("ops") == [["draw_rain", 8.0, 40.0, 1.5, 5.0, 1200.0, 0.75, 0.75, "7a95eaff"]] and r2.get("draw_rain_called") == true
	var r3 := _run({"state_null": true})
	proof["state_null_throws_at_intensity"] = r3.get("thrown_error") == "NullPointerException" and r3.get("thrown_stage") == "state_intensity"
	proof["state_null_stroke_color_not_read"] = r3.get("fields_read") == ["size_min", "size_max", "xspeed", "yspeed", "density"]
	proof["state_null_no_draw_rain_call"] = r3.get("ops") == [] and r3.get("draw_rain_called") == false
	var r4 := _run({"intensity": 2.5})
	proof["intensity_forwarded_verbatim"] = r4.get("ops")[0][6] == 2.5
	var r5 := _run({"draw_rain_throws": true})
	proof["draw_rain_throws_after_forward"] = r5.get("ops").size() == 1 and r5.get("thrown_error") == "DrawRainThrow" and r5.get("thrown_stage") == "draw_rain" and r5.get("draw_rain_called") == true
	proof["fields_read_order_exact"] = r2.get("fields_read") == ["size_min", "size_max", "xspeed", "yspeed", "density", "state_intensity", "stroke", "color"]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_RAIN_WEATHER_DRAW_OVER_PROOF " + JSON.stringify(proof))
	get_tree().quit()
