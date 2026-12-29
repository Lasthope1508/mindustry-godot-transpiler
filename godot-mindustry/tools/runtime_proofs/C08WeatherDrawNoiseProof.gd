extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var base := {"noise_null": false, "noise_width": 256, "noise_height": 256, "color_null": false, "color": Color(0.2, 0.4, 0.6, 0.9), "noisescl": 2.0, "opacity": 0.5, "base_speed": 3.0, "intensity": 2.0, "vwindx": 0.1, "vwindy": -0.2, "offset": 0.25, "time": 10.0, "camera_null": false, "camera_x": 100.0, "camera_y": 50.0, "camera_width": 80.0, "camera_height": 60.0, "prior_u": 9.0, "prior_v": 9.0, "prior_u2": 9.0, "prior_v2": 9.0, "prior_width": 7, "prior_height": 7, "prior_texture_null": true}
	var run := func(over: Dictionary) -> Dictionary:
		var d := base.duplicate()
		d.merge(over, true)
		return state.source_weather_draw_noise_state(d["noise_null"], d["noise_width"], d["noise_height"], d["color_null"], d["color"], d["noisescl"], d["opacity"], d["base_speed"], d["intensity"], d["vwindx"], d["vwindy"], d["offset"], d["time"], d["camera_null"], d["camera_x"], d["camera_y"], d["camera_width"], d["camera_height"], d["prior_u"], d["prior_v"], d["prior_u2"], d["prior_v2"], d["prior_width"], d["prior_height"], d["prior_texture_null"])
	var r1: Dictionary = run.call({})
	# alpha byte int(0.5*255)=127; tint rgb from color, alpha 127/255; ops alpha -> tint -> rect, no reset
	proof["alpha_tint_rect_order"] = r1.get("ops").size() == 3 and r1.get("ops")[0][0] == "alpha" and r1.get("ops")[1][0] == "tint" and r1.get("ops")[2][0] == "rect" and r1.get("alpha_byte") == 127 and absf(r1.get("tint_color").a - 127.0 / 255.0) < 0.000001 and absf(r1.get("tint_color").r - 0.2) < 0.000001 and r1.get("thrown_error") == null
	# scale 0.5, scroll 5.25, bounds (60,20,80,60), set (30,10,70,40), scroll(-3.15, 6.3) wraps u 0.85 v 0.3
	proof["region_scroll_wrap"] = absf(r1.get("scale") - 0.5) < 0.000001 and absf(r1.get("scroll") - 5.25) < 0.000001 and absf(r1.get("region_u") - 0.85) < 0.00001 and absf(r1.get("region_u2") - 40.85) < 0.0001 and absf(r1.get("region_v") - 0.3) < 0.00001 and absf(r1.get("region_v2") - 30.3) < 0.0001 and r1.get("region_width") == 10240 and r1.get("region_height") == 7680
	proof["negative_height_rect"] = r1.get("ops")[2][2] == 100.0 and r1.get("ops")[2][3] == 50.0 and r1.get("ops")[2][4] == 80.0 and r1.get("ops")[2][5] == -60.0
	var r4: Dictionary = run.call({"color_null": true})
	proof["color_null_after_alpha"] = r4.get("thrown_stage") == "tint" and r4.get("ops").size() == 1 and r4.get("alpha_byte") == 127 and r4.get("tint_color") == null and r4.get("speed") == null and r4.get("texture_null") == true
	var r5: Dictionary = run.call({"noise_null": true})
	proof["noise_null_at_region_set"] = r5.get("thrown_stage") == "region_set" and r5.get("ops").size() == 2 and r5.get("region_u") == 9.0 and r5.get("region_width") == 7 and r5.get("texture_null") == true and absf(r5.get("scroll") - 5.25) < 0.000001
	var r6: Dictionary = run.call({"camera_null": true})
	proof["camera_null_at_bounds"] = r6.get("thrown_stage") == "camera_bounds" and r6.get("ops").size() == 2 and r6.get("bounds") == null and r6.get("texture_null") == false and r6.get("region_u") == 9.0
	var r7: Dictionary = run.call({"noisescl": 0.0})
	proof["zero_noisescl_inf_scale"] = is_inf(r7.get("scale")) and is_nan(r7.get("region_u")) and r7.get("region_width") == 0 and r7.get("thrown_error") == null
	var r8a: Dictionary = run.call({"opacity": 2.0})
	var r8b: Dictionary = run.call({"opacity": -1.0})
	proof["opacity_clamped_byte"] = r8a.get("alpha_byte") == 255 and r8b.get("alpha_byte") == 0
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_WEATHER_DRAW_NOISE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
