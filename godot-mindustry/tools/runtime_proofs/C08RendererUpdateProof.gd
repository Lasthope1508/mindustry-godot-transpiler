extends Node

const state := preload("res://src/game/SourceRendererState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"targetscale": 4.0, "camerascale": 4.0, "logic_cutscene": false, "logic_cutscene_zoom": 0.5, "min_zoom": 1.5, "max_zoom": 6.0, "min_zoom_in_game": 0.5, "max_zoom_in_game": 6.0, "scl": 1.0, "debug_scale": 1.0, "delta": 1.0, "settings": {"unitlaseropacity": 50, "lasersopacity": 25, "bridgeopacity": 75, "animatedshields": true, "animatedwater": false, "blockstatus": true, "effects": true, "hidedisplays": true, "maxzoomingamemultiplier": 2.0, "minzoomingamemultiplier": 0.5, "drawlight": false, "showpings": true, "showotherbuildplans": false, "pixelate": false, "screenshake": 8}, "settings_throw_key": "", "prior_fields": {"unit_laser_opacity": 1.0, "laser_opacity": 0.5, "bridge_opacity": 0.75, "animate_shields": false, "animate_water": true, "draw_status": false, "enable_effects": false, "draw_displays": true, "max_zoom_in_game": 6.0, "min_zoom_in_game": 0.5, "draw_light": true, "show_pings": true, "show_other_build_plans": true, "pixelate": true}, "launch_animator_present": false, "land_time": 0.0, "weather_alpha": 0.0, "paused": false, "zoom_launch": 2.0, "update_launch_throws": false, "zoom_launch_throws": false, "end_launch_throws": false, "graphics_width": 800, "graphics_height": 600, "prior_camera_width": 200.0, "prior_camera_height": 150.0, "lod_throws": false, "is_menu": true, "clear_throws": false, "minimap_throws": false, "shake_time": 0.0, "shake_intensity": 0.0, "shake_reduction": 1.0, "random_direction_x": 0.6, "random_direction_y": 0.8, "random_intensity": 2.0, "camera_position_x": 10.0, "camera_position_y": 20.0, "cam_shake_offset_x": 9.0, "cam_shake_offset_y": 9.0, "pixelate_draw_throws": false, "draw_throws": false, "gl_errors": 0, "frame_id": 10, "gl_error": 0, "gl_get_error_throws": false, "log_err_throws": false, "perf_begin_throws": false}
	d.merge(over, true)
	return state.source_renderer_update_state(d["targetscale"], d["camerascale"], d["logic_cutscene"], d["logic_cutscene_zoom"], d["min_zoom"], d["max_zoom"], d["min_zoom_in_game"], d["max_zoom_in_game"], d["scl"], d["debug_scale"], d["delta"], d["settings"], d["settings_throw_key"], d["prior_fields"], d["launch_animator_present"], d["land_time"], d["weather_alpha"], d["paused"], d["zoom_launch"], d["update_launch_throws"], d["zoom_launch_throws"], d["end_launch_throws"], d["graphics_width"], d["graphics_height"], d["prior_camera_width"], d["prior_camera_height"], d["lod_throws"], d["is_menu"], d["clear_throws"], d["minimap_throws"], d["shake_time"], d["shake_intensity"], d["shake_reduction"], d["random_direction_x"], d["random_direction_y"], d["random_intensity"], d["camera_position_x"], d["camera_position_y"], d["cam_shake_offset_x"], d["cam_shake_offset_y"], d["pixelate_draw_throws"], d["draw_throws"], d["gl_errors"], d["frame_id"], d["gl_error"], d["gl_get_error_throws"], d["log_err_throws"], d["perf_begin_throws"])


func _op_names(r: Dictionary) -> Array:
	var names: Array = []
	for op in r.get("ops"):
		names.append(op[0])
	return names


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	var f1: Dictionary = r1.get("fields")
	proof["menu_success_order_settings"] = r1.get("base_target") == 4.0 and r1.get("dest") == 4.0 and r1.get("camerascale") == 4.0 and f1.get("unit_laser_opacity") == 0.5 and f1.get("laser_opacity") == 0.25 and f1.get("bridge_opacity") == 0.75 and f1.get("animate_shields") == true and f1.get("animate_water") == false and f1.get("draw_displays") == false and f1.get("max_zoom_in_game") == 12.0 and f1.get("min_zoom_in_game") == 3.0 and f1.get("draw_light") == false and f1.get("show_other_build_plans") == false and f1.get("pixelate") == false and r1.get("weather_alpha") > 0.07 and r1.get("weather_alpha") < 0.09 and r1.get("camera_width") == 200.0 and r1.get("camera_height") == 150.0 and r1.get("land_time") == 0.0 and r1.get("perf_ended") == true and r1.get("thrown_stage") == null and _op_names(r1).slice(0, 2) == ["perf_begin", "color_white_set"] and _op_names(r1).slice(-4) == ["lod_update", "clear_black", "gl_get_error", "perf_end"] and not _op_names(r1).has("minimap_update") and not _op_names(r1).has("draw")
	var r2a := _run({"logic_cutscene": true, "logic_cutscene_zoom": 0.5, "camerascale": 3.75})
	var r2b := _run({"targetscale": 3.9, "camerascale": 3.5005})
	var r2c := _run({"targetscale": -3.9, "camerascale": 0.5})
	proof["cutscene_lerp_dest_snap"] = r2a.get("base_target") == 3.75 and r2a.get("dest") == 3.5 and r2a.get("camerascale") > 3.72 and r2a.get("camerascale") < 3.73 and r2b.get("dest") == 3.5 and r2b.get("camerascale") == 3.5 and r2c.get("dest") == 0.5
	var r3a := _run({"settings": {}})
	var f3a: Dictionary = r3a.get("fields")
	var r3b := _run({"settings_throw_key": "effects"})
	var f3b: Dictionary = r3b.get("fields")
	proof["settings_defaults_and_throw_partial"] = f3a.get("unit_laser_opacity") == 0.0 and f3a.get("animate_shields") == false and f3a.get("draw_displays") == true and f3a.get("max_zoom_in_game") == 6.0 and f3a.get("min_zoom_in_game") == 1.5 and f3a.get("draw_light") == true and f3a.get("show_pings") == true and f3a.get("show_other_build_plans") == true and r3b.get("thrown_stage") == "settings_effects" and r3b.get("perf_ended") == false and f3b.get("unit_laser_opacity") == 0.5 and f3b.get("draw_status") == true and f3b.get("enable_effects") == false and f3b.get("pixelate") == true and r3b.get("camera_width") == 200.0 and not _op_names(r3b).has("lod_update")
	var r4a := _run({"launch_animator_present": true, "land_time": 0.5, "weather_alpha": 0.9, "delta": 0.5})
	var r4b := _run({"is_menu": false, "launch_animator_present": true, "land_time": 2.0, "paused": true, "weather_alpha": 0.9})
	var r4c := _run({"launch_animator_present": true, "land_time": -1.0})
	var r4d := _run({"launch_animator_present": false, "land_time": 5.0})
	proof["launch_land_paused_end"] = r4a.get("weather_alpha") == 0.0 and r4a.get("camerascale") == 2.0 and r4a.get("land_time") == 0.0 and r4a.get("launch_animator_present") == false and _op_names(r4a).has("update_launch") and _op_names(r4a).has("end_launch") and r4b.get("weather_alpha") == 0.0 and r4b.get("camerascale") == 2.0 and r4b.get("land_time") == 2.0 and r4b.get("launch_animator_present") == true and not _op_names(r4b).has("update_launch") and not _op_names(r4b).has("end_launch") and r4c.get("launch_animator_present") == false and r4c.get("weather_alpha") > 0.07 and r4d.get("land_time") == 0.0 and not _op_names(r4d).has("end_launch") and not _op_names(r4d).has("update_launch")
	var r5a := _run({"is_menu": false, "shake_time": 2.0, "shake_intensity": 10.0, "shake_reduction": 3.0, "delta": 0.5})
	var r5b := _run({"is_menu": false, "shake_time": -1.0, "shake_intensity": 10.0})
	proof["shake_draw_sub_and_else_zero"] = absf(r5a.get("cam_shake_offset_x") - 1.2) < 0.001 and absf(r5a.get("cam_shake_offset_y") - 1.6) < 0.001 and r5a.get("camera_position_x") == 10.0 and r5a.get("camera_position_y") == 20.0 and r5a.get("shake_intensity") == 8.5 and r5a.get("shake_time") == 1.5 and _op_names(r5a).slice(-5) == ["settings_get", "shake_offset", "draw", "gl_get_error", "perf_end"] and r5b.get("cam_shake_offset_x") == 0.0 and r5b.get("shake_intensity") == 0.0 and r5b.get("shake_time") == -1.0 and r5b.get("camera_position_x") == 10.0
	var r6a := _run({"is_menu": false, "shake_time": 2.0, "shake_intensity": 10.0, "draw_throws": true})
	var r6b := _run({"is_menu": false, "settings": {"pixelate": true}, "pixelate_draw_throws": true})
	proof["draw_pixelate_throws_stuck_offset"] = r6a.get("thrown_stage") == "draw" and r6a.get("perf_ended") == false and absf(r6a.get("camera_position_x") - 11.2) < 0.001 and absf(r6a.get("camera_position_y") - 21.6) < 0.001 and not _op_names(r6a).has("gl_get_error") and r6b.get("thrown_stage") == "draw_pixelate" and _op_names(r6b).has("draw_pixelate") and not _op_names(r6b).has("draw") and r6b.get("camera_position_x") == 10.0
	var r7a := _run({"gl_error": 1281})
	var r7b := _run({"gl_error": 999, "frame_id": 11})
	var r7c := _run({"gl_error": 1285, "gl_errors": 100})
	var r7d := _run({"gl_error": 1280, "log_err_throws": true})
	var r7e := _run({"gl_error": 1286, "frame_id": -10})
	proof["gl_error_switch_and_gate"] = r7a.get("gl_message") == "invalid value" and r7a.get("gl_errors") == 1 and r7b.get("gl_message") == null and r7b.get("gl_errors") == 0 and not _op_names(r7b).has("gl_get_error") and r7c.get("gl_message") == null and r7c.get("gl_errors") == 100 and r7d.get("thrown_stage") == "log_err" and r7d.get("gl_message") == "invalid enum" and r7d.get("gl_errors") == 0 and r7d.get("perf_ended") == false and r7e.get("gl_message") == "invalid framebuffer operation" and r7e.get("gl_errors") == 1
	var r8a := _run({"perf_begin_throws": true})
	var r8b := _run({"launch_animator_present": true, "land_time": 2.0, "update_launch_throws": true, "weather_alpha": 0.9})
	var r8c := _run({"launch_animator_present": true, "land_time": 2.0, "zoom_launch_throws": true, "weather_alpha": 0.9})
	var r8d := _run({"launch_animator_present": true, "land_time": -1.0, "end_launch_throws": true})
	var r8e := _run({"lod_throws": true})
	var r8f := _run({"clear_throws": true})
	var r8g := _run({"is_menu": false, "minimap_throws": true, "shake_time": 2.0, "shake_intensity": 10.0})
	proof["stage_throws_perf_not_ended"] = r8a.get("thrown_stage") == "perf_begin" and _op_names(r8a) == ["perf_begin"] and r8a.get("perf_ended") == false and r8b.get("thrown_stage") == "update_launch" and r8b.get("weather_alpha") == 0.9 and r8b.get("land_time") == 2.0 and r8c.get("thrown_stage") == "zoom_launch" and r8c.get("weather_alpha") == 0.0 and r8c.get("camerascale") == 4.0 and r8c.get("land_time") == 2.0 and r8d.get("thrown_stage") == "end_launch" and r8d.get("launch_animator_present") == true and r8d.get("camera_width") == 200.0 and r8e.get("thrown_stage") == "lod_update" and r8e.get("camera_width") == 200.0 and not _op_names(r8e).has("clear_black") and r8f.get("thrown_stage") == "clear" and r8f.get("perf_ended") == false and r8g.get("thrown_stage") == "minimap_update" and r8g.get("shake_intensity") == 10.0 and not _op_names(r8g).has("draw")
	var matches := true
	for key in proof:
		if proof[key] != true:
			matches = false
	proof["matches"] = matches
	print("C_08RENDERER_UPDATE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
