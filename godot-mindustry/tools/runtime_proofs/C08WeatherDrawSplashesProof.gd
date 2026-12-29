extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var base := {"splashes": ["s0", "s1", "s2", "s3"], "splashes_null": false, "padding": 2.0, "density": 40.0, "intensity": 1.0, "opacity": 0.75, "time_scale": 10.0, "stroke": 0.75, "color_null": false, "color": Color(0.2, 0.4, 0.6, 0.9), "splasher_null": false, "splasher": "water", "time": 25.0, "camera_null": false, "camera_x": 100.0, "camera_y": 50.0, "camera_width": 40.0, "camera_height": 30.0, "graphics_width": 160, "graphics_height": 120, "min_scale": 2.0, "tile_null": false, "floor_null": false, "liquid_drop_null": false, "liquid_drop": "water", "floor_solid": false, "map_color_null": false, "map_color": Color(0.4, 0.2, 0.8, 0.5), "rect_throws": false, "line_throws": false, "prior_r1": [1.0, 2.0, 3.0, 4.0], "prior_r2": [5.0, 6.0, 7.0, 8.0], "prior_c1": Color(0.1, 0.1, 0.1, 0.1)}
	var run := func(over: Dictionary) -> Dictionary:
		var d := base.duplicate()
		d.merge(over, true)
		return state.source_weather_draw_splashes_state(d["splashes"], d["splashes_null"], d["padding"], d["density"], d["intensity"], d["opacity"], d["time_scale"], d["stroke"], d["color_null"], d["color"], d["splasher_null"], d["splasher"], d["time"], d["camera_null"], d["camera_x"], d["camera_y"], d["camera_width"], d["camera_height"], d["graphics_width"], d["graphics_height"], d["min_scale"], d["tile_null"], d["floor_null"], d["liquid_drop_null"], d["liquid_drop"], d["floor_solid"], d["map_color_null"], d["map_color"], d["rect_throws"], d["line_throws"], d["prior_r1"], d["prior_r2"], d["prior_c1"])
	var r1: Dictionary = run.call({})
	# r1 view 80x60 grown by padding 2 -> 82x62, area 5084; (int)(5084/40)=127, /2 int division = 63
	# ops: stroke first, seed applied after stroke, then color/rect liquid pairs, no reset
	proof["order_total_stroke_seed"] = r1.get("total") == 63 and r1.get("seed_applied") == true and absf(r1.get("t") - 2.5) < 0.0001 and r1.get("ops")[0] == ["stroke", 0.75] and r1.get("r2") == [80.0, 35.0, 40.0, 30.0] and r1.get("thrown_error") == null
	var r1b: Dictionary = run.call({})
	var overlaps := 0
	for p in r1.get("particles"):
		if p[7]:
			overlaps += 1
	proof["deterministic_splash_sequence"] = r1.get("particles").size() == 63 and str(r1.get("particles")) == str(r1b.get("particles")) and r1.get("rand_draws") == 63 * 3 and overlaps > 0 and r1.get("rect_count") == overlaps and r1.get("line_count") == 0 and r1.get("particles")[0][3] >= 0.0 and r1.get("particles")[0][3] < 1.0
	# splasher null + liquidDrop null: identity equality holds, liquid leg runs
	var r3: Dictionary = run.call({"splasher_null": true, "liquid_drop_null": true})
	proof["liquid_leg_identity_null"] = r3.get("rect_count") == overlaps and r3.get("line_count") == 0 and r3.get("thrown_error") == null
	# dry leg: liquidDrop null, splasher non-null, floor not solid -> color, alpha slope, 2 sign lines
	var r4: Dictionary = run.call({"liquid_drop_null": true})
	var alpha_ops := 0
	for op in r4.get("ops"):
		if op[0] == "alpha":
			alpha_ops += 1
	proof["dry_leg_slope_lines"] = r4.get("rect_count") == 0 and r4.get("line_count") == overlaps * 2 and alpha_ops == overlaps and r4.get("thrown_error") == null
	# neither leg: liquidDrop oil != splasher water; and solid floor blocks dry leg
	var r5: Dictionary = run.call({"liquid_drop": "oil"})
	var r5b: Dictionary = run.call({"liquid_drop_null": true, "floor_solid": true})
	var r5c: Dictionary = run.call({"tile_null": true})
	proof["neither_leg_no_draw_ops"] = r5.get("ops").size() == 1 and r5.get("rect_count") == 0 and r5b.get("ops").size() == 1 and r5b.get("line_count") == 0 and r5c.get("ops").size() == 1
	var r6: Dictionary = run.call({"intensity": 0.0})
	var r6b: Dictionary = run.call({"density": 0.0})
	proof["nonpositive_and_saturating_total"] = r6.get("total") == 0 and r6.get("ops").size() == 1 and r6.get("seed_applied") == true and r6b.get("total") == 1073741823 and r6b.get("loop_truncated") == true and r6b.get("particles").size() == 10000
	# negative time: t=-2.5, time in [-2.5,-1.5), pos trunc toward zero, life negative remainder
	var r7: Dictionary = run.call({"time": -25.0, "liquid_drop_null": true})
	var neg_ok := true
	for p in r7.get("particles"):
		if p[3] > 0.0 or p[3] <= -1.0 or p[2] > -1 or p[2] < -2:
			neg_ok = false
	proof["negative_time_life_pos"] = absf(r7.get("t") + 2.5) < 0.0001 and neg_ok and r7.get("thrown_error") == null
	var r8a: Dictionary = run.call({"camera_null": true})
	var r8b: Dictionary = run.call({"splashes_null": true})
	var r8c: Dictionary = run.call({"splashes": []})
	var r8d: Dictionary = run.call({"liquid_drop_null": true, "color_null": true})
	var r8e: Dictionary = run.call({"rect_throws": true})
	var r8f: Dictionary = run.call({"liquid_drop_null": true, "line_throws": true})
	proof["explosion_stages"] = r8a.get("thrown_stage") == "camera_position" and r8a.get("seed_applied") == false and r8a.get("ops").size() == 0 and r8a.get("total") == null and r8a.get("r1") == [1.0, 2.0, 3.0, 4.0] and r8b.get("thrown_stage") == "splashes_length" and r8b.get("ops").size() == 2 and r8c.get("thrown_stage") == "splashes_index" and r8c.get("thrown_error") == "ArrayIndexOutOfBoundsException" and r8d.get("thrown_stage") == "draw_color" and r8e.get("thrown_stage") == "rect" and r8f.get("thrown_stage") == "line_angle"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_WEATHER_DRAW_SPLASHES_PROOF " + JSON.stringify(proof))
	get_tree().quit()
