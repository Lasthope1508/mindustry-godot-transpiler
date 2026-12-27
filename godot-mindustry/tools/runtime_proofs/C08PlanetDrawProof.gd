extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")

func _run(over: Dictionary) -> Dictionary:
	var d := {"mesh": "mesh_token", "params": "params_token", "projection": "proj_token", "transform": "trans_token", "render_throws": false}
	d.merge(over, true)
	return state.source_planet_draw_state(d["mesh"], d["params"], d["projection"], d["transform"], d["render_throws"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["render_forwards_args_in_order"] = r1.get("ops") == [["mesh_render", "params_token", "proj_token", "trans_token"]] and r1.get("render_called") == true and r1.get("thrown_error") == null
	var r2 := _run({"params": null, "projection": null, "transform": null})
	proof["null_args_forwarded_untouched"] = r2.get("ops") == [["mesh_render", null, null, null]] and r2.get("thrown_error") == null
	var r3 := _run({"mesh": null})
	proof["mesh_null_throws_no_guard"] = r3.get("thrown_error") == "NullPointerException" and r3.get("thrown_stage") == "mesh_render" and r3.get("render_called") == false
	proof["mesh_null_forwards_nothing"] = r3.get("ops") == []
	var r4 := _run({"render_throws": true})
	proof["render_throws_after_forward"] = r4.get("ops") == [["mesh_render", "params_token", "proj_token", "trans_token"]] and r4.get("thrown_error") == "RenderThrow" and r4.get("render_called") == true
	proof["render_called_only_with_mesh"] = r1.get("render_called") == true and r3.get("render_called") == false
	var r5 := _run({"mesh": null, "params": null, "projection": null, "transform": null})
	proof["no_cloud_mesh_guard_here"] = r5.get("thrown_error") == "NullPointerException" and r5.get("ops") == []
	proof["draw_before_fill_java_order"] = r1.get("thrown_stage") == null and r4.get("thrown_stage") == "mesh_render"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_PLANET_DRAW_PROOF " + JSON.stringify(proof))
	get_tree().quit()
