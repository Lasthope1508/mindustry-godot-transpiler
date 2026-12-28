extends Node

const state := preload("res://src/game/SourceRendererState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"throw_stage": "", "camera_position_x": 10.0, "camera_position_y": 20.0, "player_x": 1.0, "player_y": 2.0, "clear_color": "clear", "animate_water": true, "animate_shields": true, "graphics_width": 800, "graphics_height": 600, "pixelate": true, "env_renderers": [[0, "env0"], [1, "env1"], [3, "env3"], [2, "env2"]], "rules_env": 1, "lighting": true, "draw_light": true, "enable_darkness": true, "bloom_present": true, "settings": {"bloomintensity": 10, "bloomblur": 3, "drawhitboxes": true}, "prior_bloom_blur_passes": 1, "shield_shader_present": true, "camerascale": 2.0, "objective_markers": [["obj_auto", true, true], ["obj_plain", true, false], ["obj_hidden", false, true]], "state_markers": [["state_auto", true, true]], "fog": true, "launch_animator_present": true, "land_time": 1.0, "invoke_lambda": "", "lambda_throw_stage": ""}
	d.merge(over, true)
	return state.source_renderer_draw_state(d["throw_stage"], d["camera_position_x"], d["camera_position_y"], d["player_x"], d["player_y"], d["clear_color"], d["animate_water"], d["animate_shields"], d["graphics_width"], d["graphics_height"], d["pixelate"], d["env_renderers"], d["rules_env"], d["lighting"], d["draw_light"], d["enable_darkness"], d["bloom_present"], d["settings"], d["prior_bloom_blur_passes"], d["shield_shader_present"], d["camerascale"], d["objective_markers"], d["state_markers"], d["fog"], d["launch_animator_present"], d["land_time"], d["invoke_lambda"], d["lambda_throw_stage"])


func _names(r: Dictionary) -> Array:
	var names: Array = []
	for op in r.get("ops"):
		names.append(op[0])
	return names


func _find(r: Dictionary, name: String) -> Array:
	for op in r.get("ops"):
		if op[0] == name:
			return op
	return []


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	var n1 := _names(r1)
	proof["full_success_order_layers"] = r1.get("thrown_stage") == null and n1.slice(0, 6) == ["fire", "check_previews", "camera_update", "clear", "draw_reset", "effect_buffer_resize"] and n1.slice(-5) == ["debug_collision_draw", "draw_reset", "draw_flush", "draw_sort", "fire"] and _find(r1, "draw") == ["draw", -10.0, "background"] and absf(_find(r1, "draw_range")[1] - 40.0) < 0.001 and n1.count("check_previews") == 2 and n1.count("draw_reset") == 4 and n1.has("pixelator_register") and n1.has("groups_draw")
	var nan_x := _run({"camera_position_x": NAN})
	var nan_y := _run({"camera_position_y": NAN})
	var cam_throw := _run({"throw_stage": "camera_update", "camera_position_x": NAN})
	proof["nan_position_short_circuit"] = nan_x.get("camera_position_x") == 1.0 and nan_x.get("camera_position_y") == 2.0 and nan_x.get("position_x_read") == true and nan_x.get("position_y_read") == false and nan_y.get("position_y_read") == true and nan_y.get("camera_position_x") == 1.0 and cam_throw.get("thrown_stage") == "camera_update" and cam_throw.get("position_x_read") == false and is_nan(cam_throw.get("camera_position_x"))
	var gated := _run({"pixelate": false, "animate_water": false, "animate_shields": false, "lighting": false, "enable_darkness": false, "fog": false})
	var gn := _names(gated)
	var env_tokens: Array = []
	for op in gated.get("ops"):
		if op[0] == "env_renderer_run":
			env_tokens.append(op[1])
	proof["gates_pixelate_env_light_darkness"] = not gn.has("pixelator_register") and not gn.has("effect_buffer_resize") and env_tokens == ["env0", "env1"] and _names(gated).count("draw_range") == 1
	var light_off := _run({"draw_light": false})
	var has_light := false
	for op in light_off.get("ops"):
		if op[0] == "draw" and op[2] == "light":
			has_light = true
	proof["gates_pixelate_env_light_darkness"] = proof["gates_pixelate_env_light_darkness"] and not has_light
	var bloom_absent := _run({"bloom_present": false})
	var bloom_defaults := _run({"settings": {}})
	var bloom_throw := _run({"throw_stage": "bloom_blur_settings"})
	proof["bloom_settings_and_absent"] = r1.get("bloom_intensity") == 3.5 and r1.get("bloom_blur_passes") == 3 and bloom_absent.get("bloom_intensity") == null and bloom_absent.get("bloom_blur_passes") == 1 and not _names(bloom_absent).has("bloom_resize") and bloom_defaults.get("bloom_intensity") == 2.5 and bloom_defaults.get("bloom_blur_passes") == 1 and bloom_throw.get("thrown_stage") == "bloom_blur_settings" and bloom_throw.get("bloom_intensity") == 3.5 and bloom_throw.get("bloom_blur_passes") == 1 and not _names(bloom_throw).has("draw_commanded")
	var shields_off := _run({"shield_shader_present": false})
	var end_throw := _run({"invoke_lambda": "shields_end", "lambda_throw_stage": "effect_buffer_end"})
	var end_ok := _run({"invoke_lambda": "build_beam_end"})
	var walls := _run({"invoke_lambda": "walls", "lambda_throw_stage": "floor_begin_draw"})
	proof["shields_range_and_lambda_end_throw"] = _names(r1).count("draw_range") == 3 and _names(shields_off).count("draw_range") == 1 and end_throw.get("lambda_ops") == [["effect_buffer_end"]] and end_throw.get("lambda_thrown_stage") == "effect_buffer_end" and end_ok.get("lambda_ops") == [["effect_buffer_end"], ["effect_buffer_blit", "buildBeam"]] and walls.get("lambda_ops") == [["floor_begin_draw"]] and walls.get("lambda_thrown_stage") == "floor_begin_draw"
	proof["markers_scale_factor_world_only"] = r1.get("scale_factor") == 2.0 and r1.get("marker_draws") == [["objective", "obj_auto", 2.0], ["objective", "obj_plain", 1.0], ["state", "state_auto", 2.0]]
	var space_zero := _run({"land_time": 0.0, "invoke_lambda": "space"})
	var space_live := _run({"land_time": 0.5, "invoke_lambda": "space"})
	var space_absent := _run({"launch_animator_present": false, "invoke_lambda": "space"})
	proof["space_lambda_vs_global_z_asymmetry"] = space_zero.get("lambda_ops") == [] and _names(space_zero).has("draw_launch_global_z") and space_live.get("lambda_ops") == [["draw_launch"]] and space_absent.get("lambda_ops") == [] and not _names(space_absent).has("draw_launch_global_z") and _names(space_absent).has("draw")
	var early := _run({"throw_stage": "blocks_process_blocks"})
	var mid := _run({"throw_stage": "draw_range_shields"})
	var global_throw := _run({"throw_stage": "draw_launch_global_z"})
	var flush_throw := _run({"throw_stage": "draw_flush"})
	proof["stage_throws_cut_registration"] = early.get("thrown_stage") == "blocks_process_blocks" and not _names(early).has("draw") and _names(early).count("fire") == 1 and mid.get("thrown_stage") == "draw_range_shields" and _names(mid).count("draw_range") == 2 and mid.get("scale_factor") == null and global_throw.get("thrown_stage") == "draw_launch_global_z" and _names(global_throw).slice(-2) == ["draw_z", "draw_launch_global_z"] and flush_throw.get("thrown_stage") == "draw_flush" and _names(flush_throw).count("draw_sort") == 1
	var matches := true
	for key in proof:
		if proof[key] != true:
			matches = false
	proof["matches"] = matches
	print("C_08RENDERER_DRAW_PROOF " + JSON.stringify(proof))
	get_tree().quit()
