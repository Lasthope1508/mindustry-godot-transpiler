extends Node

const state := preload("res://src/game/SourceRendererState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"land_core": "core_a", "hide_config_throws": false, "hide_plan_config_throws": false, "hide_inv_throws": false, "launch_duration": 60.0, "launch_duration_throws": false, "begin_launch_throws": false, "previous_launch_animator": "core_old", "previous_launching": false, "previous_land_time": 7.0, "previous_camerascale": 9.0, "previous_targetscale": 4.0}
	d.merge(over, true)
	return state.source_renderer_show_launch_state(d["land_core"], d["hide_config_throws"], d["hide_plan_config_throws"], d["hide_inv_throws"], d["launch_duration"], d["launch_duration_throws"], d["begin_launch_throws"], d["previous_launch_animator"], d["previous_launching"], d["previous_land_time"], d["previous_camerascale"], d["previous_targetscale"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["happy_path_hides_then_assigns"] = r1.get("ops") == [["hide_config"], ["hide_plan_config"], ["hide_inv"], ["launch_duration"], ["begin_launch", true]] and r1.get("launch_animator") == "core_a" and r1.get("launching") == true and r1.get("land_time") == 60.0 and r1.get("camerascale") == 9.0 and r1.get("targetscale") == 4.0 and r1.get("thrown_error") == null and r1.get("thrown_stage") == null
	var r2 := _run({"hide_config_throws": true})
	proof["hide_config_throw_stops_all"] = r2.get("ops") == [["hide_config"]] and r2.get("hide_config_called") == true and r2.get("hide_plan_config_called") == false and r2.get("hide_inv_called") == false and r2.get("launch_animator") == "core_old" and r2.get("launching") == false and r2.get("land_time") == 7.0 and r2.get("thrown_error") == "hide_config_throw" and r2.get("thrown_stage") == "hide_config" and r2.get("launch_duration_called") == false
	var r3 := _run({"hide_plan_config_throws": true})
	proof["hide_plan_throw_keeps_fields"] = r3.get("ops") == [["hide_config"], ["hide_plan_config"]] and r3.get("hide_inv_called") == false and r3.get("launch_animator") == "core_old" and r3.get("launching") == false and r3.get("land_time") == 7.0 and r3.get("thrown_error") == "hide_plan_config_throw" and r3.get("thrown_stage") == "hide_plan_config"
	var r4 := _run({"hide_inv_throws": true})
	proof["hide_inv_throw_keeps_fields"] = r4.get("ops") == [["hide_config"], ["hide_plan_config"], ["hide_inv"]] and r4.get("launch_animator") == "core_old" and r4.get("launching") == false and r4.get("land_time") == 7.0 and r4.get("thrown_error") == "hide_inv_throw" and r4.get("thrown_stage") == "hide_inv" and r4.get("begin_launch_called") == false
	var r5 := _run({"land_core": null})
	proof["null_land_core_npe_after_hides_assign"] = r5.get("ops") == [["hide_config"], ["hide_plan_config"], ["hide_inv"], ["launch_duration"]] and r5.get("launch_animator") == null and r5.get("launching") == true and r5.get("land_time") == 7.0 and r5.get("camerascale") == 9.0 and r5.get("thrown_error") == "NullPointerException" and r5.get("thrown_stage") == "launch_duration" and r5.get("begin_launch_called") == false
	var r6 := _run({"launch_duration_throws": true})
	proof["duration_throw_keeps_land_time"] = r6.get("launch_animator") == "core_a" and r6.get("launching") == true and r6.get("land_time") == 7.0 and r6.get("thrown_error") == "launch_duration_throw" and r6.get("thrown_stage") == "launch_duration" and r6.get("begin_launch_called") == false
	var r7 := _run({"begin_launch_throws": true})
	proof["begin_launch_throw_after_assign"] = r7.get("ops") == [["hide_config"], ["hide_plan_config"], ["hide_inv"], ["launch_duration"], ["begin_launch", true]] and r7.get("launch_animator") == "core_a" and r7.get("launching") == true and r7.get("land_time") == 60.0 and r7.get("camerascale") == 9.0 and r7.get("thrown_error") == "begin_launch_throw" and r7.get("thrown_stage") == "begin_launch"
	var r8 := _run({"launch_duration": 0.1})
	proof["camerascale_untouched_float32"] = r8.get("camerascale") == 9.0 and r8.get("targetscale") == 4.0 and r8.get("land_time") == PackedFloat32Array([0.1])[0] and r8.get("land_time") != 0.1
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_RENDERER_SHOW_LAUNCH_PROOF " + JSON.stringify(proof))
	get_tree().quit()
