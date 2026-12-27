extends Node

const state := preload("res://src/game/SourceRendererState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"land_core": "core_a", "launch_duration": 60.0, "launch_duration_throws": false, "begin_launch_throws": false, "zoom_launch": 2.5, "zoom_launch_throws": false, "previous_launch_animator": "core_old", "previous_launching": true, "previous_land_time": 7.0, "previous_camerascale": 9.0, "previous_targetscale": 4.0}
	d.merge(over, true)
	return state.source_renderer_show_landing_state(d["land_core"], d["launch_duration"], d["launch_duration_throws"], d["begin_launch_throws"], d["zoom_launch"], d["zoom_launch_throws"], d["previous_launch_animator"], d["previous_launching"], d["previous_land_time"], d["previous_camerascale"], d["previous_targetscale"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["happy_path_assigns_all"] = r1.get("launch_animator") == "core_a" and r1.get("launching") == false and r1.get("land_time") == 60.0 and r1.get("camerascale") == 2.5 and r1.get("targetscale") == 4.0 and r1.get("thrown_error") == null and r1.get("thrown_stage") == null
	var r2 := _run({"land_core": null})
	proof["null_land_core_npe_after_assign"] = r2.get("launch_animator") == null and r2.get("launching") == false and r2.get("land_time") == 7.0 and r2.get("camerascale") == 9.0 and r2.get("thrown_error") == "NullPointerException" and r2.get("thrown_stage") == "launch_duration" and r2.get("begin_launch_called") == false and r2.get("zoom_launch_called") == false and r2.get("ops") == [["launch_duration"]]
	var r3 := _run({"launch_duration_throws": true})
	proof["duration_throw_keeps_land_time"] = r3.get("launch_animator") == "core_a" and r3.get("launching") == false and r3.get("land_time") == 7.0 and r3.get("camerascale") == 9.0 and r3.get("thrown_error") == "launch_duration_throw" and r3.get("thrown_stage") == "launch_duration" and r3.get("begin_launch_called") == false and r3.get("ops") == [["launch_duration"]]
	var r4 := _run({"begin_launch_throws": true})
	proof["begin_launch_throw_keeps_camerascale"] = r4.get("land_time") == 60.0 and r4.get("camerascale") == 9.0 and r4.get("thrown_error") == "begin_launch_throw" and r4.get("thrown_stage") == "begin_launch" and r4.get("zoom_launch_called") == false and r4.get("ops") == [["launch_duration"], ["begin_launch", false]]
	var r5 := _run({"zoom_launch_throws": true})
	proof["zoom_throw_after_begin_launch"] = r5.get("land_time") == 60.0 and r5.get("camerascale") == 9.0 and r5.get("begin_launch_called") == true and r5.get("thrown_error") == "zoom_launch_throw" and r5.get("thrown_stage") == "zoom_launch" and r5.get("ops") == [["launch_duration"], ["begin_launch", false], ["zoom_launch"]]
	var r6 := _run({})
	proof["begin_launch_false_no_hides"] = r6.get("ops") == [["launch_duration"], ["begin_launch", false], ["zoom_launch"]] and r6.get("targetscale") == 4.0 and r6.get("launch_duration_called") == true and r6.get("begin_launch_called") == true and r6.get("zoom_launch_called") == true
	var r7 := _run({})
	var at_start: Dictionary = state.source_renderer_get_land_time_in_state(true, r7.get("land_time"), 60.0, r7.get("launching"))
	var halfway: Dictionary = state.source_renderer_get_land_time_in_state(true, 30.0, 60.0, r7.get("launching"))
	proof["land_time_in_relation"] = at_start.get("land_time_in") == 0.0 and halfway.get("land_time_in") == 0.5
	var r8 := _run({"launch_duration": 0.1, "zoom_launch": 0.3})
	proof["float32_fields"] = r8.get("land_time") == PackedFloat32Array([0.1])[0] and r8.get("land_time") != 0.1 and r8.get("camerascale") == PackedFloat32Array([0.3])[0] and r8.get("camerascale") != 0.3
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_RENDERER_SHOW_LANDING_PROOF " + JSON.stringify(proof))
	get_tree().quit()
