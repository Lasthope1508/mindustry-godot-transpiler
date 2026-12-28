extends Node

const state := preload("res://src/game/SourceRendererState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"background_texture": "bg.png", "planet_background_present": true, "draw_skybox": false, "assets_loaded": true, "is_loaded_throws": false, "resolve_throws": false, "file_exists": true, "file_exists_throws": false, "file_ext": "png", "file_ext_throws": false, "assets_load_throws": false, "finish_loading_throws": false, "assets_get_throws": false, "texture_present": true, "texture_width": 256, "texture_height": 128, "prior_tr1": {"texture": "old", "u": 0.5, "v": 0.5, "u2": 0.75, "v2": 0.75, "width": 9, "height": 9}, "camera_width": 800.0, "camera_height": 400.0, "camera_position_x": 100.0, "camera_position_y": 50.0, "background_scl": 2.0, "background_speed": 100.0, "background_offset_x": 0.1, "background_offset_y": 0.2, "rect_texture_throws": false, "graphics_width": 1024, "graphics_height": 768, "background_buffer_present": true, "prior_buffer_width": 1024, "prior_buffer_height": 1024, "frame_buffer_throws": false, "resize_check_throws": false, "buffer_begin_throws": false, "prior_params": {"view_w": 10, "view_h": 20, "always_draw_atmosphere": false, "draw_ui": true}, "planets_render_throws": false, "buffer_end_throws": false, "buffer_texture_present": true, "rect_planet_throws": false, "custom_background_callback": "cb", "custom_backgrounds": {"cb": "token"}, "custom_run_throws": false}
	d.merge(over, true)
	return state.source_renderer_draw_background_state(d["background_texture"], d["planet_background_present"], d["draw_skybox"], d["assets_loaded"], d["is_loaded_throws"], d["resolve_throws"], d["file_exists"], d["file_exists_throws"], d["file_ext"], d["file_ext_throws"], d["assets_load_throws"], d["finish_loading_throws"], d["assets_get_throws"], d["texture_present"], d["texture_width"], d["texture_height"], d["prior_tr1"], d["camera_width"], d["camera_height"], d["camera_position_x"], d["camera_position_y"], d["background_scl"], d["background_speed"], d["background_offset_x"], d["background_offset_y"], d["rect_texture_throws"], d["graphics_width"], d["graphics_height"], d["background_buffer_present"], d["prior_buffer_width"], d["prior_buffer_height"], d["frame_buffer_throws"], d["resize_check_throws"], d["buffer_begin_throws"], d["prior_params"], d["planets_render_throws"], d["buffer_end_throws"], d["buffer_texture_present"], d["rect_planet_throws"], d["custom_background_callback"], d["custom_backgrounds"], d["custom_run_throws"])


func _op_names(r: Dictionary) -> Array:
	var names: Array = []
	for op in r.get("ops"):
		names.append(op[0])
	return names

func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	var t1: Dictionary = r1.get("tr1")
	proof["texture_loaded_scroll_rect_planet_custom_order"] = r1.get("ratio") == 2.0 and absf(r1.get("scroll_x") - 1.1) < 0.001 and absf(r1.get("scroll_y") + 0.3) < 0.001 and absf(t1.get("u") - 0.1) < 0.001 and absf(t1.get("u2") - 2.1) < 0.001 and absf(t1.get("v") + 0.3) < 0.001 and absf(t1.get("v2") - 0.7) < 0.001 and t1.get("width") == 256 and r1.get("draw_size") == 800.0 and r1.get("custom_ran") == true and r1.get("thrown_stage") == null and _op_names(r1) == ["assets_is_loaded", "assets_get", "tr1_set", "tr1_scroll", "draw_rect_texture", "resize_check", "draw_wrap", "draw_rect_planet", "custom_contains_key", "custom_run"]
	var r2a := _run({"background_texture": null})
	var r2b := _run({"draw_skybox": true})
	var r2c := _run({"planet_background_present": false, "draw_skybox": true})
	proof["texture_guard_short_circuit_skybox"] = not _op_names(r2a).has("assets_is_loaded") and _op_names(r2a).has("resize_check") and not _op_names(r2b).has("assets_is_loaded") and _op_names(r2b).has("draw_rect_planet") and _op_names(r2c).has("assets_is_loaded") and not _op_names(r2c).has("resize_check") and r2c.get("draw_size") == null
	var r3a := _run({"assets_loaded": false, "file_exists": false, "file_ext": "jpg"})
	var r3b := _run({"assets_loaded": false, "file_ext": "jpg"})
	var r3c := _run({"assets_loaded": false, "file_ext": "PNG"})
	proof["invalid_file_early_return"] = r3a.get("returned_early") == true and _op_names(r3a) == ["assets_is_loaded", "resolve_file", "file_exists"] and r3b.get("returned_early") == true and _op_names(r3b).slice(-1) == ["file_ext_equals"] and not _op_names(r3b).has("custom_run") and r3c.get("returned_early") == false and _op_names(r3c).slice(0, 6) == ["assets_is_loaded", "resolve_file", "file_exists", "file_ext_equals", "assets_load", "finish_loading_asset"]
	var r4a := _run({"assets_loaded": false, "resolve_throws": true})
	var r4b := _run({"assets_loaded": false, "assets_load_throws": true})
	var r4c := _run({"assets_loaded": false, "finish_loading_throws": true})
	var r4d := _run({"assets_get_throws": true})
	var r4e := _run({"texture_present": false})
	var r4f := _run({"is_loaded_throws": true})
	proof["load_finish_get_throws_stages"] = r4a.get("thrown_stage") == "resolve_file" and r4b.get("thrown_stage") == "assets_load" and not _op_names(r4b).has("finish_loading_asset") and r4c.get("thrown_stage") == "finish_loading_asset" and not _op_names(r4c).has("assets_get") and r4d.get("thrown_stage") == "assets_get" and r4e.get("thrown_stage") == "tr1_set" and r4e.get("tr1").get("texture") == "old" and r4f.get("thrown_stage") == "assets_is_loaded" and _op_names(r4f) == ["assets_is_loaded"]
	var r5a := _run({"background_speed": 0.000001, "background_offset_x": 0.0, "background_offset_y": 0.0})
	var r5b := _run({"camera_position_x": -150.0, "background_offset_x": 0.0, "camera_position_y": 0.0, "background_offset_y": 0.0})
	proof["scroll_zero_speed_and_wrap_sign"] = r5a.get("scroll_x") == 0.0 and r5a.get("scroll_y") == 0.0 and r5a.get("tr1").get("u") == 0.0 and r5a.get("tr1").get("u2") == 2.0 and absf(r5b.get("scroll_x") + 1.5) < 0.001 and absf(r5b.get("tr1").get("u") + 0.5) < 0.001 and absf(r5b.get("tr1").get("u2") - 1.5) < 0.001
	var r6a := _run({"background_buffer_present": false, "prior_buffer_width": 0, "prior_buffer_height": 0})
	var p6a: Dictionary = r6a.get("params")
	var r6b := _run({})
	var r6c := _run({"prior_buffer_width": 512})
	var r6d := _run({"prior_buffer_width": 512, "planets_render_throws": true})
	proof["planet_buffer_create_resize_params"] = _op_names(r6a).has("frame_buffer_create") and not _op_names(r6a).has("resize_check") and r6a.get("background_buffer_width") == 1024 and p6a.get("view_w") == 1024 and p6a.get("always_draw_atmosphere") == true and p6a.get("draw_ui") == false and not _op_names(r6b).has("planets_render") and r6b.get("params").get("view_w") == 10 and _op_names(r6c).has("planets_render") and r6c.get("background_buffer_width") == 1024 and r6d.get("thrown_stage") == "planets_render" and not _op_names(r6d).has("buffer_end") and r6d.get("params").get("view_w") == 1024
	var r7a := _run({"custom_background_callback": null})
	var r7b := _run({"custom_background_callback": "missing"})
	var r7c := _run({"custom_backgrounds": {"cb": null}})
	var r7d := _run({"custom_run_throws": true})
	proof["custom_callback_legs"] = not _op_names(r7a).has("custom_contains_key") and r7a.get("custom_ran") == false and _op_names(r7b).slice(-1) == ["custom_contains_key"] and r7b.get("custom_ran") == false and r7c.get("thrown_stage") == "custom_run" and r7c.get("custom_ran") == false and r7d.get("thrown_stage") == "custom_run" and r7d.get("custom_ran") == true
	var r8a := _run({"rect_texture_throws": true})
	var r8b := _run({"background_buffer_present": false, "frame_buffer_throws": true})
	var r8c := _run({"prior_buffer_width": 512, "buffer_begin_throws": true})
	var r8d := _run({"prior_buffer_width": 512, "buffer_end_throws": true})
	var r8e := _run({"buffer_texture_present": false})
	var r8f := _run({"resize_check_throws": true})
	proof["stage_throws_cut_later"] = r8a.get("thrown_stage") == "draw_rect_texture" and not _op_names(r8a).has("resize_check") and r8b.get("thrown_stage") == "frame_buffer_create" and r8b.get("background_buffer_present") == false and r8c.get("thrown_stage") == "buffer_begin" and r8c.get("params").get("view_w") == 10 and r8d.get("thrown_stage") == "buffer_end" and not _op_names(r8d).has("draw_wrap") and r8e.get("thrown_stage") == "draw_wrap" and not _op_names(r8e).has("custom_run") and r8f.get("thrown_stage") == "resize_check" and r8f.get("background_buffer_width") == 1024
	var matches := true
	for key in proof:
		if proof[key] != true:
			matches = false
	proof["matches"] = matches
	print("C_08RENDERER_DRAW_BACKGROUND_PROOF " + JSON.stringify(proof))
	get_tree().quit()
