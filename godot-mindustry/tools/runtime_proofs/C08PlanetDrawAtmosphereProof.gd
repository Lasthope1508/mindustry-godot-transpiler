extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")

func _run(over: Dictionary) -> Dictionary:
	var d := {"atmosphere": "mesh_token", "cam": "cam_token", "planet": "planet_token", "shader_present": true, "prior_shader_camera": "old_cam", "prior_shader_planet": "old_planet", "prior_depth_mask": false, "prior_blending": "disabled", "bind_throws": false, "apply_throws": false, "render_throws": false}
	d.merge(over, true)
	return state.source_planet_draw_atmosphere_state(d["atmosphere"], d["cam"], d["planet"], d["shader_present"], d["prior_shader_camera"], d["prior_shader_planet"], d["prior_depth_mask"], d["prior_blending"], d["bind_throws"], d["apply_throws"], d["render_throws"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["full_sequence_ops_in_order"] = r1.get("ops") == [["depth_mask", false], ["blending", "additive"], ["shader_camera", "cam_token"], ["shader_planet", "planet_token"], ["shader_bind"], ["shader_apply"], ["atmosphere_render", "atmosphere_shader", 4], ["blending", "normal"], ["depth_mask", true]] and r1.get("render_called") == true and r1.get("thrown_error") == null
	proof["final_state_restored"] = r1.get("depth_mask") == true and r1.get("blending") == "normal" and r1.get("shader_camera") == "cam_token" and r1.get("shader_planet") == "planet_token"
	var r2 := _run({"shader_present": false})
	proof["shader_null_npe_after_gl_change"] = r2.get("thrown_error") == "NullPointerException" and r2.get("thrown_stage") == "shader_camera_assign" and r2.get("ops") == [["depth_mask", false], ["blending", "additive"]] and r2.get("depth_mask") == false and r2.get("blending") == "additive" and r2.get("shader_camera") == "old_cam" and r2.get("render_called") == false
	var r3 := _run({"cam": null})
	proof["cam_null_assigned_then_apply_npe"] = r3.get("thrown_error") == "NullPointerException" and r3.get("thrown_stage") == "shader_apply" and r3.get("shader_camera") == null and r3.get("shader_planet") == "planet_token" and r3.get("ops").size() == 6 and r3.get("depth_mask") == false and r3.get("blending") == "additive" and r3.get("render_called") == false
	var r4 := _run({"atmosphere": null})
	proof["atmosphere_null_render_npe_stuck"] = r4.get("thrown_error") == "NullPointerException" and r4.get("thrown_stage") == "atmosphere_render" and r4.get("ops").size() == 6 and r4.get("depth_mask") == false and r4.get("blending") == "additive" and r4.get("render_called") == false
	var r5 := _run({"bind_throws": true})
	proof["bind_throws_cuts_rest_stuck"] = r5.get("thrown_error") == "BindThrow" and r5.get("thrown_stage") == "shader_bind" and r5.get("ops").size() == 5 and r5.get("shader_camera") == "cam_token" and r5.get("depth_mask") == false and r5.get("blending") == "additive"
	var r6 := _run({"apply_throws": true})
	proof["apply_throws_no_render_stuck"] = r6.get("thrown_error") == "ApplyThrow" and r6.get("thrown_stage") == "shader_apply" and r6.get("ops").size() == 6 and r6.get("render_called") == false and r6.get("depth_mask") == false and r6.get("blending") == "additive"
	var r7 := _run({"render_throws": true})
	proof["render_throws_no_restore_stuck"] = r7.get("thrown_error") == "RenderThrow" and r7.get("thrown_stage") == "atmosphere_render" and r7.get("ops").size() == 7 and r7.get("render_called") == true and r7.get("depth_mask") == false and r7.get("blending") == "additive"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_PLANET_DRAW_ATMOSPHERE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
