extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var base := {"noise_null": false, "noise_width": 256, "noise_height": 256, "color_null": false, "color": Color(0.8, 0.4, 0.2, 0.7), "noisescl": 2.0, "opacity": 0.5, "base_speed": 3.0, "intensity": 2.0, "vwindx": 0.1, "vwindy": -0.2, "layers": 3, "layer_speed_m": 2.0, "layer_alpha_m": 0.5, "layer_scl_m": 2.0, "layer_color_m": 0.5, "time": 10.0, "camera_null": false, "camera_x": 100.0, "camera_y": 50.0, "camera_width": 80.0, "camera_height": 60.0, "prior_color": Color(9, 9, 9, 9), "prior_u": 9.0, "prior_v": 9.0, "prior_u2": 9.0, "prior_v2": 9.0, "prior_width": 7, "prior_height": 7, "prior_texture_null": true}
	var run := func(over: Dictionary) -> Dictionary:
		var d := base.duplicate()
		d.merge(over, true)
		return state.source_weather_draw_noise_layers_state(d["noise_null"], d["noise_width"], d["noise_height"], d["color_null"], d["color"], d["noisescl"], d["opacity"], d["base_speed"], d["intensity"], d["vwindx"], d["vwindy"], d["layers"], d["layer_speed_m"], d["layer_alpha_m"], d["layer_scl_m"], d["layer_color_m"], d["time"], d["camera_null"], d["camera_x"], d["camera_y"], d["camera_width"], d["camera_height"], d["prior_color"], d["prior_u"], d["prior_v"], d["prior_u2"], d["prior_v2"], d["prior_width"], d["prior_height"], d["prior_texture_null"])
	var r1: Dictionary = run.call({})
	# draw_noise markers: (scl 2, op 0.5, speed 3, off 0), (4, 0.25, 6, 0.29), (8, 0.125, 12, 0.58)
	var markers: Array = []
	for op in r1.get("ops"):
		if op[0] == "draw_noise":
			markers.append(op)
	proof["layer_args_accumulate"] = markers.size() == 3 and absf(markers[0][2] - 2.0) < 0.000001 and absf(markers[1][2] - 4.0) < 0.000001 and absf(markers[2][2] - 8.0) < 0.000001 and absf(markers[1][3] - 0.25) < 0.000001 and absf(markers[2][4] - 12.0) < 0.000001 and absf(markers[2][5] - 0.58) < 0.00001 and r1.get("layers_done") == 3 and r1.get("thrown_error") == null
	# col mul 0.5 thrice: (0.1, 0.05, 0.025), alpha untouched 0.7
	var col: Color = r1.get("col")
	proof["color_mul_accumulates_alpha_kept"] = absf(col.r - 0.1) < 0.00001 and absf(col.g - 0.05) < 0.00001 and absf(col.b - 0.025) < 0.00001 and absf(col.a - 0.7) < 0.000001
	proof["multipliers_final"] = absf(r1.get("sspeed") - 8.0) < 0.000001 and absf(r1.get("sscl") - 8.0) < 0.000001 and absf(r1.get("salpha") - 0.125) < 0.000001 and absf(r1.get("offset") - 0.87) < 0.00001
	var r4: Dictionary = run.call({"layers": 0})
	proof["layers_zero_col_set_no_ops"] = r4.get("ops") == [] and r4.get("layers_done") == 0 and absf(r4.get("col").r - 0.8) < 0.000001 and r4.get("alpha_byte") == null and r4.get("thrown_error") == null
	var r5: Dictionary = run.call({"color_null": true})
	proof["color_null_prior_kept"] = r5.get("thrown_stage") == "color_set" and r5.get("col") == Color(9, 9, 9, 9) and r5.get("ops") == [] and absf(r5.get("sspeed") - 1.0) < 0.000001
	var r6: Dictionary = run.call({"noise_null": true})
	proof["noise_null_first_layer_stops"] = r6.get("thrown_stage") == "region_set" and r6.get("layers_done") == 0 and absf(r6.get("sspeed") - 1.0) < 0.000001 and absf(r6.get("col").r - 0.8) < 0.000001 and r6.get("ops").size() == 3
	var r7: Dictionary = run.call({"camera_null": true})
	proof["camera_null_stops_before_mul"] = r7.get("thrown_stage") == "camera_bounds" and r7.get("layers_done") == 0 and absf(r7.get("offset")) < 0.000001 and absf(r7.get("col").r - 0.8) < 0.000001
	var r8: Dictionary = run.call({"layers": -2})
	proof["negative_layers_noop"] = r8.get("ops") == [] and r8.get("layers_done") == 0 and r8.get("thrown_error") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_WEATHER_DRAW_NOISE_LAYERS_PROOF " + JSON.stringify(proof))
	get_tree().quit()
