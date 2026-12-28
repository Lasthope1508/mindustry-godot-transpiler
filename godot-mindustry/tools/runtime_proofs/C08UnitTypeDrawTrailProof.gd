extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var base := {"unit_null": false, "trail_present": false, "trail_length": 12, "trail_color": "trail_token", "team_null": false, "team_color": "team_token", "engine_size": 2.5, "time": 0.0, "use_engine_elevation": true, "unit_elevation": 0.5, "trail_scl": 1.0, "draw_throws": false}
	var run := func(over: Dictionary) -> Dictionary:
		var d := base.duplicate()
		d.merge(over, true)
		return state.source_unit_type_draw_trail_state(d["unit_null"], d["trail_present"], d["trail_length"], d["trail_color"], d["team_null"], d["team_color"], d["engine_size"], d["time"], d["use_engine_elevation"], d["unit_elevation"], d["trail_scl"], d["draw_throws"])
	var r1: Dictionary = run.call({})
	# time 0: absin=(0*0.625+0.625)/2=0.3125; width=(2.5+0.3125*0.5)*1=2.65625
	proof["creates_trail_when_absent"] = r1.get("trail_created") == true and r1.get("ops")[0] == ["trail_create", 12] and r1.get("thrown_error") == null
	var r2: Dictionary = run.call({"trail_present": true})
	proof["existing_trail_not_recreated"] = r2.get("trail_created") == false and r2.get("ops").size() == 1 and r2.get("ops")[0][0] == "trail_draw"
	var r3: Dictionary = run.call({"trail_color": null})
	proof["team_color_fallback"] = r3.get("color_used") == "team_token" and r3.get("ops")[1][1] == "team_token"
	var r4: Dictionary = run.call({"team_null": true})
	proof["explicit_color_skips_team"] = r4.get("color_used") == "trail_token" and r4.get("thrown_error") == null
	var r5: Dictionary = run.call({"trail_color": null, "team_null": true})
	proof["team_null_explodes_after_create"] = r5.get("thrown_error") == "NullPointerException" and r5.get("thrown_stage") == "team_color" and r5.get("trail_created") == true and r5.get("ops") == [["trail_create", 12]]
	proof["width_formula_elevation"] = absf(r1.get("width") - 2.65625) < 0.000001 and absf(r1.get("ops")[1][2] - 2.65625) < 0.000001
	var r6: Dictionary = run.call({"use_engine_elevation": false, "unit_elevation": 99.0, "trail_scl": 2.0})
	proof["width_no_elevation_factor_one"] = absf(r6.get("width") - 5.625) < 0.000001
	var r7: Dictionary = run.call({"unit_null": true})
	proof["unit_null_explodes"] = r7.get("thrown_error") == "NullPointerException" and r7.get("thrown_stage") == "unit_trail" and r7.get("ops") == [] and r7.get("trail_created") == false
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_UNIT_TYPE_DRAW_TRAIL_PROOF " + JSON.stringify(proof))
	get_tree().quit()
