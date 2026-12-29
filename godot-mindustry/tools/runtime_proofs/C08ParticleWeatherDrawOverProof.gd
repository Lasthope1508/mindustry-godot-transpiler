extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var base := {"use_wind_vector": false, "base_speed": 6.1, "state_null": false, "state_intensity": 0.5, "wind_vector_x": 2.0, "wind_vector_y": -1.0, "xspeed": 0.25, "yspeed": -2.0, "draw_noise": false, "noise_null": true, "assets_null": false, "noise_path": "noiseAlpha", "noise_token": "noise-tex", "assets_get_throws": false, "set_wrap_throws": false, "set_filter_throws": false, "noise_color_null": false, "noise_color": Color(0.8, 0.4, 0.2, 0.9), "prior_c1": Color(0.1, 0.1, 0.1, 0.1), "noise_layers": 3, "noise_scale": 2000.0, "state_opacity": 0.6, "opacity_multiplier": 0.5, "noise_layer_speed_m": 1.1, "noise_layer_alpha_m": 0.8, "noise_layer_scl_m": 0.99, "noise_layer_color_m": 0.5, "draw_noise_throws": false, "draw_particles": true, "region": "circle-shadow", "color": "white", "size_min": 2.4, "size_max": 12.0, "density": 1200.0, "min_alpha": 1.0, "max_alpha": 1.0, "sin_scl_min": 30.0, "sin_scl_max": 80.0, "sin_mag_min": 1.0, "sin_mag_max": 7.0, "random_particle_rotation": false, "draw_particles_throws": false}
	var run := func(over: Dictionary) -> Dictionary:
		var d := base.duplicate()
		d.merge(over, true)
		return state.source_particle_weather_draw_over_state(d["use_wind_vector"], d["base_speed"], d["state_null"], d["state_intensity"], d["wind_vector_x"], d["wind_vector_y"], d["xspeed"], d["yspeed"], d["draw_noise"], d["noise_null"], d["assets_null"], d["noise_path"], d["noise_token"], d["assets_get_throws"], d["set_wrap_throws"], d["set_filter_throws"], d["noise_color_null"], d["noise_color"], d["prior_c1"], d["noise_layers"], d["noise_scale"], d["state_opacity"], d["opacity_multiplier"], d["noise_layer_speed_m"], d["noise_layer_alpha_m"], d["noise_layer_scl_m"], d["noise_layer_color_m"], d["draw_noise_throws"], d["draw_particles"], d["region"], d["color"], d["size_min"], d["size_max"], d["density"], d["min_alpha"], d["max_alpha"], d["sin_scl_min"], d["sin_scl_max"], d["sin_mag_min"], d["sin_mag_max"], d["random_particle_rotation"], d["draw_particles_throws"])
	# wind vector: speed = 6.1*0.5 = 3.05; wind = (2,-1)*3.05
	var r1: Dictionary = run.call({"use_wind_vector": true, "draw_particles": false})
	proof["wind_vector_leg"] = absf(r1.get("windx") - 6.1) < 0.0001 and absf(r1.get("windy") + 3.05) < 0.0001 and r1.get("ops") == [] and r1.get("thrown_error") == null
	# field wind + 16-arg forward verbatim
	var r2: Dictionary = run.call({})
	var args: Array = r2.get("draw_particles_args")
	proof["field_wind_and_particles_forward"] = r2.get("windx") == 0.25 and r2.get("windy") == -2.0 and args.size() == 16 and args[0] == "circle-shadow" and args[5] == 0.5 and args[6] == 0.6 and args[7] == 0.25 and args[15] == false and r2.get("ops").size() == 1 and r2.get("ops")[0][0] == "draw_particles"
	# null state, no wind vector, both legs off: absolute no-op
	var r3: Dictionary = run.call({"state_null": true, "draw_particles": false})
	proof["null_state_noop_when_legs_off"] = r3.get("thrown_error") == null and r3.get("ops") == [] and r3.get("windx") == 0.25
	# lazy load order: assets_get -> set_wrap -> set_filter -> layers
	var r4: Dictionary = run.call({"draw_noise": true, "draw_particles": false})
	proof["lazy_noise_load_order"] = r4.get("ops")[0] == ["assets_get", "sprites/noiseAlpha.png", "Texture"] and r4.get("ops")[1] == ["set_wrap", "repeat"] and r4.get("ops")[2] == ["set_filter", "linear"] and r4.get("noise") == "noise-tex" and r4.get("noise_assigned") == true and r4.get("layers").size() == 3
	# dead col: layers pass original noiseColor; c1 accumulates mul 0.5 thrice (rgb only)
	var c1: Color = r4.get("c1")
	proof["dead_col_accumulation"] = r4.get("layers")[0][2] == Color(0.8, 0.4, 0.2, 0.9) and r4.get("layers")[2][2] == Color(0.8, 0.4, 0.2, 0.9) and absf(c1.r - 0.1) < 0.001 and absf(c1.a - 0.9) < 0.001
	# progression: scale 2000,1980,1960.2; alpha 0.6*1*0.5=0.3 then *0.8; speed 6.1 then *1.1; offset 0,0.29,0.58
	var l0: Array = r4.get("layers")[0]
	var l1: Array = r4.get("layers")[1]
	var l2: Array = r4.get("layers")[2]
	proof["layer_progression_args"] = absf(l0[3] - 2000.0) < 0.01 and absf(l1[3] - 1980.0) < 0.01 and absf(l0[4] - 0.3) < 0.0001 and absf(l1[4] - 0.24) < 0.0001 and absf(l0[5] - 6.1) < 0.0001 and absf(l1[5] - 6.71) < 0.001 and absf(l2[9] - 0.58) < 0.0001
	# wrap throw: noise already assigned, filter/layers never run
	var r5: Dictionary = run.call({"draw_noise": true, "set_wrap_throws": true})
	proof["wrap_throw_keeps_noise"] = r5.get("noise") == "noise-tex" and r5.get("noise_assigned") == true and r5.get("thrown_stage") == "set_wrap" and r5.get("layers").size() == 0 and r5.get("ops").size() == 2
	var e1: Dictionary = run.call({"use_wind_vector": true, "state_null": true})
	var e2: Dictionary = run.call({"draw_noise": true, "assets_null": true})
	var e3: Dictionary = run.call({"draw_noise": true, "noise_color_null": true})
	var e4: Dictionary = run.call({"draw_noise": true, "state_null": true})
	var e5: Dictionary = run.call({"state_null": true})
	var e6: Dictionary = run.call({"draw_particles_throws": true})
	proof["explosion_stages"] = e1.get("thrown_stage") == "state_intensity_wind" and e1.get("windx") == null and e2.get("thrown_stage") == "assets_get" and e2.get("noise") == null and e3.get("thrown_stage") == "noise_color_set" and e3.get("noise") == "noise-tex" and e4.get("thrown_stage") == "state_opacity" and e4.get("layers").size() == 0 and e5.get("thrown_stage") == "state_intensity_particles" and e6.get("thrown_stage") == "draw_particles"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_PARTICLE_WEATHER_DRAW_OVER_PROOF " + JSON.stringify(proof))
	get_tree().quit()
