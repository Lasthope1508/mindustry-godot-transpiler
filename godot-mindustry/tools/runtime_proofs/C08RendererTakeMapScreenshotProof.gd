extends Node

const state := preload("res://src/game/SourceRendererState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"world_width": 100, "world_height": 50, "tilesize": 8, "check_screenshot_memory": true, "mobile": false, "show_info_throws": false, "prior_lod_disable": false, "prior_draw_weather": true, "prior_disable_ui": false, "camera_width": 640.0, "camera_height": 480.0, "camera_position_x": 10.0, "camera_position_y": 20.0, "frame_buffer_throws": false, "buffer_begin_throws": false, "draw_throws": false, "draw_flush_throws": false, "pixels_throws": false, "lines": PackedByteArray([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]), "buffer_end_throws": false, "buffer_dispose_throws": false, "submit_throws": false, "invoke_submit": true, "pixmap_throws": false, "buffers_copy_throws": false, "screenshot_directory": "shots/", "time_millis": 123456, "write_png_throws": false, "pixmap_dispose_throws": false, "post_throws": false, "invoke_post": true, "bundle_screenshot_format": "Saved {0}", "show_info_fade_throws": false, "log_err_throws": false, "show_exception_throws": false}
	d.merge(over, true)
	return state.source_renderer_take_map_screenshot_state(d["world_width"], d["world_height"], d["tilesize"], d["check_screenshot_memory"], d["mobile"], d["show_info_throws"], d["prior_lod_disable"], d["prior_draw_weather"], d["prior_disable_ui"], d["camera_width"], d["camera_height"], d["camera_position_x"], d["camera_position_y"], d["frame_buffer_throws"], d["buffer_begin_throws"], d["draw_throws"], d["draw_flush_throws"], d["pixels_throws"], d["lines"], d["buffer_end_throws"], d["buffer_dispose_throws"], d["submit_throws"], d["invoke_submit"], d["pixmap_throws"], d["buffers_copy_throws"], d["screenshot_directory"], d["time_millis"], d["write_png_throws"], d["pixmap_dispose_throws"], d["post_throws"], d["invoke_post"], d["bundle_screenshot_format"], d["show_info_fade_throws"], d["log_err_throws"], d["show_exception_throws"])


func _op_names(r: Dictionary) -> Array:
	var names: Array = []
	for op in r.get("ops"):
		names.append(op[0])
	return names


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["full_success_order"] = r1.get("w") == 800 and r1.get("h") == 400 and r1.get("memory") == 1 and r1.get("returned_early") == false and r1.get("lod_disable") == false and r1.get("draw_weather") == true and r1.get("disable_ui") == false and r1.get("camera_width") == 640.0 and r1.get("camera_height") == 480.0 and r1.get("camera_position_x") == 10.0 and r1.get("camera_position_y") == 20.0 and r1.get("buffer_disposed") == true and r1.get("submitted") == true and r1.get("caught_stage") == null and r1.get("thrown_stage") == null and _op_names(r1) == ["lod_disable", "frame_buffer_create", "buffer_begin", "draw", "draw_flush", "get_frame_buffer_pixels", "buffer_end", "buffer_dispose", "submit"]
	var r2a := _run({"world_width": 512, "world_height": 520, "mobile": true})
	var r2b := _run({"world_width": 512, "world_height": 520})
	var r2c := _run({"world_width": 2000, "world_height": 2000, "check_screenshot_memory": false})
	proof["memory_guard_desktop_mobile"] = r2a.get("memory") == 65 and r2a.get("returned_early") == true and _op_names(r2a) == ["show_info"] and r2a.get("lod_disable") == false and r2b.get("returned_early") == false and r2b.get("submitted") == true and r2c.get("memory") == 976 and r2c.get("returned_early") == false
	var r3 := _run({"world_width": 2000, "world_height": 2000, "show_info_throws": true, "prior_lod_disable": true})
	proof["guard_show_info_throw_no_catch"] = r3.get("thrown_stage") == "show_info" and r3.get("caught_stage") == null and r3.get("lod_disable") == true and r3.get("returned_early") == false and _op_names(r3) == ["show_info"]
	var r4a := _run({"frame_buffer_throws": true})
	var r4b := _run({"buffer_begin_throws": true})
	var r4c := _run({"draw_throws": true})
	proof["frame_buffer_begin_draw_throws_stuck"] = r4a.get("caught_stage") == "frame_buffer" and r4a.get("draw_weather") == true and r4a.get("disable_ui") == false and r4a.get("camera_width") == 640.0 and r4b.get("caught_stage") == "buffer_begin" and r4b.get("draw_weather") == false and r4b.get("disable_ui") == true and r4b.get("camera_width") == 800.0 and r4b.get("camera_position_x") == 404.0 and r4b.get("camera_position_y") == 204.0 and r4c.get("caught_stage") == "draw" and r4c.get("submitted") == false and r4c.get("lod_disable") == false and _op_names(r4c).slice(-2) == ["log_err", "show_exception"]
	var r5a := _run({"draw_flush_throws": true})
	var r5b := _run({"pixels_throws": true})
	var r5c := _run({"buffer_end_throws": true})
	var r5d := _run({"buffer_dispose_throws": true})
	var r5e := _run({"submit_throws": true})
	proof["flush_pixels_end_dispose_throws"] = r5a.get("caught_stage") == "draw_flush" and r5a.get("disable_ui") == true and r5b.get("caught_stage") == "get_frame_buffer_pixels" and r5b.get("camera_width") == 800.0 and r5c.get("caught_stage") == "buffer_end" and r5c.get("draw_weather") == false and r5d.get("caught_stage") == "buffer_dispose" and r5d.get("disable_ui") == false and r5d.get("camera_width") == 640.0 and r5d.get("buffer_disposed") == false and r5d.get("submitted") == false and r5e.get("caught_stage") == "submit" and r5e.get("buffer_disposed") == true and r5e.get("submitted") == false and r5e.get("lambda_result") == null
	var r6a := _run({"draw_throws": true, "log_err_throws": true})
	var r6b := _run({"draw_throws": true, "show_exception_throws": true})
	proof["catch_log_show_exception_finally"] = r6a.get("thrown_stage") == "log_err" and r6a.get("lod_disable") == false and _op_names(r6a).slice(-1) == ["log_err"] and r6b.get("thrown_stage") == "show_exception" and r6b.get("lod_disable") == false and _op_names(r6b).slice(-2) == ["log_err", "show_exception"]
	var lam: Dictionary = r1.get("lambda_result")
	var post: Dictionary = r1.get("post_result")
	proof["lambda_alpha_pixmap_file_post"] = lam.get("lines") == PackedByteArray([1, 2, 3, 255, 5, 6, 7, 255, 9, 10, 11, 255, 13, 14, 15, 255]) and lam.get("file") == "shots/screenshot-123456.png" and lam.get("pixmap_disposed") == true and lam.get("posted") == true and lam.get("thrown_stage") == null and post.get("text") == "Saved shots/screenshot-123456.png" and post.get("thrown_stage") == null
	var r8a := _run({"lines": PackedByteArray([1, 2, 3, 4, 5, 6])})
	var r8b := _run({"write_png_throws": true})
	var r8c := _run({"invoke_submit": false})
	var r8d := _run({"show_info_fade_throws": true})
	var r8e := _run({"pixmap_dispose_throws": true})
	proof["lambda_throws_partial_and_uninvoked"] = r8a.get("lambda_result").get("thrown_stage") == "alpha_loop" and r8a.get("lambda_result").get("lines") == PackedByteArray([1, 2, 3, 255, 5, 6]) and r8a.get("caught_stage") == null and r8b.get("lambda_result").get("thrown_stage") == "write_png" and r8b.get("lambda_result").get("pixmap_disposed") == false and r8b.get("post_result") == null and r8c.get("submitted") == true and r8c.get("lambda_result") == null and r8d.get("post_result").get("thrown_stage") == "show_info_fade" and r8e.get("lambda_result").get("thrown_stage") == "pixmap_dispose" and r8e.get("lambda_result").get("posted") == false
	var matches := true
	for key in proof:
		if proof[key] != true:
			matches = false
	proof["matches"] = matches
	print("C_08RENDERER_TAKE_MAP_SCREENSHOT_PROOF " + JSON.stringify(proof))
	get_tree().quit()
