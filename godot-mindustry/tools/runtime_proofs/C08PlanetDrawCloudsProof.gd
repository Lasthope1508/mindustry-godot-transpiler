extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")

func _run(over: Dictionary) -> Dictionary:
	var d := {"cloud_mesh": "cloud_token", "params": "params_token", "projection": "proj_token", "transform": "trans_token", "render_throws": false}
	d.merge(over, true)
	return state.source_planet_draw_clouds_state(d["cloud_mesh"], d["params"], d["projection"], d["transform"], d["render_throws"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({"cloud_mesh": null})
	proof["cloud_mesh_null_no_op"] = r1.get("ops") == [] and r1.get("render_called") == false and r1.get("thrown_error") == null and r1.get("thrown_stage") == null
	var r2 := _run({"cloud_mesh": null, "params": null, "projection": null, "transform": null})
	proof["cloud_mesh_null_args_still_no_op"] = r2.get("ops") == [] and r2.get("thrown_error") == null
	var r3 := _run({})
	proof["render_forwards_args_in_order"] = r3.get("ops") == [["cloud_mesh_render", "params_token", "proj_token", "trans_token"]] and r3.get("render_called") == true and r3.get("thrown_error") == null
	var r4 := _run({"params": null, "projection": null, "transform": null})
	proof["null_args_forwarded_when_mesh_present"] = r4.get("ops") == [["cloud_mesh_render", null, null, null]] and r4.get("thrown_error") == null
	var r5 := _run({"render_throws": true})
	proof["render_throws_after_forward"] = r5.get("ops") == [["cloud_mesh_render", "params_token", "proj_token", "trans_token"]] and r5.get("thrown_error") == "RenderThrow" and r5.get("thrown_stage") == "cloud_mesh_render" and r5.get("render_called") == true
	proof["render_called_only_with_mesh"] = r3.get("render_called") == true and r1.get("render_called") == false
	var r6: Dictionary = state.source_planet_draw_state(null, "params_token", "proj_token", "trans_token", false)
	proof["guard_asymmetry_vs_draw"] = r6.get("thrown_error") == "NullPointerException" and r1.get("thrown_error") == null
	var r7 := _run({"cloud_mesh": null, "render_throws": true})
	proof["null_mesh_render_throws_flag_no_op"] = r7.get("ops") == [] and r7.get("thrown_error") == null and r7.get("render_called") == false
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_PLANET_DRAW_CLOUDS_PROOF " + JSON.stringify(proof))
	get_tree().quit()
