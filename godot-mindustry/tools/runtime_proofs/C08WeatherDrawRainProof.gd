extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var base := {"size_min": 2.0, "size_max": 4.0, "xspeed": 1.5, "yspeed": 5.0, "density": 400.0, "intensity": 1.0, "stroke": 0.75, "color_null": false, "color": Color(0.2, 0.4, 0.6, 0.9), "prior_alpha_byte": 128, "time": 10.0, "camera_null": false, "camera_x": 100.0, "camera_y": 50.0, "camera_width": 40.0, "camera_height": 30.0, "graphics_width": 160, "graphics_height": 120, "min_scale": 2.0, "line_throws": false, "prior_r1": [1.0, 2.0, 3.0, 4.0], "prior_r2": [5.0, 6.0, 7.0, 8.0]}
	var run := func(over: Dictionary) -> Dictionary:
		var d := base.duplicate()
		d.merge(over, true)
		return state.source_weather_draw_rain_state(d["size_min"], d["size_max"], d["xspeed"], d["yspeed"], d["density"], d["intensity"], d["stroke"], d["color_null"], d["color"], d["prior_alpha_byte"], d["time"], d["camera_null"], d["camera_x"], d["camera_y"], d["camera_width"], d["camera_height"], d["graphics_width"], d["graphics_height"], d["min_scale"], d["line_throws"], d["prior_r1"], d["prior_r2"])
	var r1: Dictionary = run.call({})
	# r1 centered (100,50) size 80x60 grown by padding 3.6; area/400 -> total 13
	# ops: stroke, color, then alpha/line pairs; alpha read = 128/255
	proof["seed_total_stroke_color_order"] = r1.get("seed_applied") == true and r1.get("total") == 13 and absf(r1.get("r1")[0] - 58.2) < 0.001 and absf(r1.get("r1")[2] - 83.6) < 0.001 and r1.get("r2") == [80.0, 35.0, 40.0, 30.0] and r1.get("ops")[0] == ["stroke", 0.75] and r1.get("ops")[1][0] == "color" and absf(r1.get("alpha") - 128.0 / 255.0) < 0.0001 and r1.get("thrown_error") == null
	var r1b: Dictionary = run.call({})
	proof["deterministic_rain_sequence"] = r1.get("particles").size() == 13 and str(r1.get("particles")) == str(r1b.get("particles")) and r1.get("particles")[0][0] >= 0.5 and r1.get("particles")[0][0] < 1.0 and r1.get("particles")[0][5] >= 0.0 and r1.get("particles")[0][5] < 128.0 / 255.0 and r1.get("particles")[0][6] > 180.0 and r1.get("particles")[0][6] < 360.0 and r1.get("rand_draws") == 13 * 6
	var has_reset := false
	for op in r1.get("ops"):
		if op[0] == "reset":
			has_reset = true
	proof["no_reset_asymmetry"] = not has_reset and r1.get("ops")[r1.get("ops").size() - 1][0] != "reset"
	var wrapped := true
	for p in r1.get("particles"):
		if p[3] < r1.get("r1")[0] or p[3] >= r1.get("r1")[0] + r1.get("r1")[2] or p[4] < r1.get("r1")[1] or p[4] >= r1.get("r1")[1] + r1.get("r1")[3]:
			wrapped = false
	proof["mod_wraps_into_bounds"] = wrapped
	var alpha_ops := 0
	var line_ops := 0
	var pairs_ok := true
	var ops: Array = r1.get("ops")
	for i in ops.size():
		if ops[i][0] == "alpha":
			alpha_ops += 1
			if i + 1 >= ops.size() or ops[i + 1][0] != "line_angle":
				pairs_ok = false
		if ops[i][0] == "line_angle":
			line_ops += 1
	proof["overlap_alpha_line_pairs"] = pairs_ok and alpha_ops == line_ops and line_ops == r1.get("drawn_count") and line_ops > 0 and line_ops < 13
	var r6: Dictionary = run.call({"intensity": 0.0})
	var r6b: Dictionary = run.call({"density": -400.0})
	proof["nonpositive_total_still_strokes"] = r6.get("total") == 0 and r6.get("particles").size() == 0 and r6.get("ops").size() == 2 and r6.get("ops")[0][0] == "stroke" and r6.get("ops")[1][0] == "color" and r6b.get("total") == -13 and r6b.get("rand_draws") == 0
	var r7: Dictionary = run.call({"density": 0.0})
	proof["density_zero_total_saturates"] = r7.get("total") == 2147483647 and r7.get("loop_truncated") == true and r7.get("particles").size() == 10000
	var r8a: Dictionary = run.call({"color_null": true})
	var r8b: Dictionary = run.call({"camera_null": true})
	var r8c: Dictionary = run.call({"line_throws": true})
	proof["explosion_stages"] = r8a.get("thrown_stage") == "draw_color" and r8a.get("total") == 13 and r8a.get("ops").size() == 1 and r8a.get("ops")[0][0] == "stroke" and r8b.get("thrown_stage") == "camera_position" and r8b.get("seed_applied") == true and r8b.get("r1") == [1.0, 2.0, 3.0, 4.0] and r8b.get("total") == null and r8b.get("alpha") == null and r8c.get("thrown_stage") == "line_angle" and r8c.get("ops")[r8c.get("ops").size() - 1][0] == "alpha"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_WEATHER_DRAW_RAIN_PROOF " + JSON.stringify(proof))
	get_tree().quit()
