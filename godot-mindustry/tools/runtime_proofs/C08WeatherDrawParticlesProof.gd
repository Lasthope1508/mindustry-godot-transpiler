extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var base := {"region_null": false, "color_null": false, "color": Color(0.2, 0.4, 0.6, 0.9), "size_min": 2.0, "size_max": 4.0, "density": 400.0, "intensity": 1.0, "opacity": 0.5, "windx": 0.1, "windy": -0.2, "min_alpha": 0.2, "max_alpha": 0.8, "sin_scl_min": 10.0, "sin_scl_max": 20.0, "sin_mag_min": 1.0, "sin_mag_max": 3.0, "random_particle_rotation": false, "time": 10.0, "camera_null": false, "camera_x": 100.0, "camera_y": 50.0, "camera_width": 80.0, "camera_height": 60.0, "graphics_width": 160, "graphics_height": 120, "min_scale": 2.0, "rect_throws": false, "prior_r1": [1.0, 2.0, 3.0, 4.0], "prior_r2": [5.0, 6.0, 7.0, 8.0]}
	var run := func(over: Dictionary) -> Dictionary:
		var d := base.duplicate()
		d.merge(over, true)
		return state.source_weather_draw_particles_state(d["region_null"], d["color_null"], d["color"], d["size_min"], d["size_max"], d["density"], d["intensity"], d["opacity"], d["windx"], d["windy"], d["min_alpha"], d["max_alpha"], d["sin_scl_min"], d["sin_scl_max"], d["sin_mag_min"], d["sin_mag_max"], d["random_particle_rotation"], d["time"], d["camera_null"], d["camera_x"], d["camera_y"], d["camera_width"], d["camera_height"], d["graphics_width"], d["graphics_height"], d["min_scale"], d["rect_throws"], d["prior_r1"], d["prior_r2"])
	var r1: Dictionary = run.call({})
	# r1 centered (100,50) size 80x60 grown by 6 -> (57,17,86,66); area 5676/400 = 14.19 -> total 14
	# ops: color first, reset last; r2 = camera bounds (60,20,80,60)
	proof["seed_total_color_order"] = r1.get("seed_applied") == true and r1.get("total") == 14 and r1.get("r1") == [57.0, 17.0, 86.0, 66.0] and r1.get("r2") == [60.0, 20.0, 80.0, 60.0] and r1.get("ops")[0][0] == "color" and r1.get("ops")[r1.get("ops").size() - 1][0] == "reset" and r1.get("thrown_error") == null
	var r1b: Dictionary = run.call({})
	proof["deterministic_particle_sequence"] = r1.get("particles").size() == 14 and str(r1.get("particles")) == str(r1b.get("particles")) and r1.get("particles")[0][0] >= 0.5 and r1.get("particles")[0][0] < 1.0 and r1.get("particles")[0][2] >= 2.0 and r1.get("particles")[0][2] < 4.0 and r1.get("rand_draws") == 14 * 8
	var r3: Dictionary = run.call({"random_particle_rotation": true})
	proof["rotation_consumes_rand"] = r1.get("particles")[0][6] == 0.0 and r3.get("particles")[0][6] >= 0.0 and r3.get("particles")[0][6] < 360.0 and r3.get("rand_draws") == 14 * 9 and r3.get("particles")[1][0] != r1.get("particles")[1][0] and r3.get("particles")[0][0] == r1.get("particles")[0][0]
	var wrapped := true
	for p in r1.get("particles"):
		if p[3] < 57.0 or p[3] >= 143.0 or p[4] < 17.0 or p[4] >= 83.0:
			wrapped = false
	proof["mod_wraps_into_bounds"] = wrapped
	var alpha_ops := 0
	var rect_ops := 0
	var pairs_ok := true
	var ops: Array = r1.get("ops")
	for i in ops.size():
		if ops[i][0] == "alpha":
			alpha_ops += 1
			if i + 1 >= ops.size() or ops[i + 1][0] != "rect":
				pairs_ok = false
		if ops[i][0] == "rect":
			rect_ops += 1
	proof["overlap_alpha_rect_pairs"] = pairs_ok and alpha_ops == rect_ops and rect_ops == r1.get("drawn_count") and rect_ops > 0 and rect_ops < 14
	var r6: Dictionary = run.call({"intensity": 0.0})
	var r6b: Dictionary = run.call({"density": -400.0})
	proof["nonpositive_total_still_resets"] = r6.get("total") == 0 and r6.get("particles").size() == 0 and r6.get("ops").size() == 2 and r6.get("ops")[1][0] == "reset" and r6b.get("total") == -14 and r6b.get("ops").size() == 2 and r6b.get("rand_draws") == 0
	var r7: Dictionary = run.call({"density": 0.0})
	proof["density_zero_total_saturates"] = r7.get("total") == 2147483647 and r7.get("loop_truncated") == true and r7.get("particles").size() == 10000
	var r8a: Dictionary = run.call({"color_null": true})
	var r8b: Dictionary = run.call({"camera_null": true})
	var r8c: Dictionary = run.call({"region_null": true})
	proof["explosion_stages"] = r8a.get("thrown_stage") == "draw_color" and r8a.get("total") == 14 and r8a.get("ops").size() == 0 and r8b.get("thrown_stage") == "camera_position" and r8b.get("seed_applied") == true and r8b.get("r1") == [1.0, 2.0, 3.0, 4.0] and r8b.get("total") == null and r8c.get("thrown_stage") == "rect" and r8c.get("ops")[r8c.get("ops").size() - 1][0] == "alpha"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_WEATHER_DRAW_PARTICLES_PROOF " + JSON.stringify(proof))
	get_tree().quit()
