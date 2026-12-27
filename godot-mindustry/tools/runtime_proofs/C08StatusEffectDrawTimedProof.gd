extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")

func _run(over: Dictionary) -> Dictionary:
	var d := {"unit": "unit_token", "time": 1.5, "draw_throws": false}
	d.merge(over, true)
	return state.source_status_effect_draw_timed_state(d["unit"], d["time"], d["draw_throws"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["draw_forwards_unit"] = r1.get("ops") == [["draw", "unit_token"]] and r1.get("draw_called") == true and r1.get("thrown_error") == null
	var r2 := _run({"time": -5.0})
	proof["time_ignored_negative"] = r2.get("ops") == r1.get("ops") and r2.get("thrown_error") == null
	var r3 := _run({"time": NAN})
	proof["time_ignored_nan"] = r3.get("ops") == r1.get("ops") and r3.get("draw_called") == true
	proof["time_never_forwarded"] = r1.get("time_forwarded") == false and r2.get("time_forwarded") == false and r3.get("time_forwarded") == false
	var r4 := _run({"unit": null})
	proof["null_unit_forwarded"] = r4.get("ops") == [["draw", null]] and r4.get("thrown_error") == null
	var r5 := _run({"unit": null, "draw_throws": true})
	proof["override_throw_propagates"] = r5.get("thrown_error") == "DrawThrow" and r5.get("thrown_stage") == "draw_unit" and r5.get("ops") == [["draw", null]]
	proof["base_body_not_run"] = r5.get("draw_called") == true and r4.get("thrown_error") == null
	var r6 := _run({"time": INF})
	proof["timed_stem_reserves_root"] = r6.get("ops") == r1.get("ops") and r6.get("time_forwarded") == false
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_STATUS_EFFECT_DRAW_TIMED_PROOF " + JSON.stringify(proof))
	get_tree().quit()
