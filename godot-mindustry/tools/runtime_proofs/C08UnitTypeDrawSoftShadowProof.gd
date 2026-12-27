extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")

func _run(over: Dictionary) -> Dictionary:
	var d := {"unit": "unit_token", "delegate_throws": false}
	d.merge(over, true)
	return state.source_unit_type_draw_soft_shadow_state(d["unit"], d["delegate_throws"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["alpha_default_one_inserted"] = r1.get("ops") == [["draw_soft_shadow", "unit_token", 1.0]] and r1.get("alpha_forwarded") == 1.0
	proof["unit_forwarded_untouched"] = r1.get("ops")[0][1] == "unit_token" and r1.get("thrown_error") == null
	var r2 := _run({"unit": null})
	proof["null_unit_forwarded_then_throws"] = r2.get("ops") == [["draw_soft_shadow", null, 1.0]] and r2.get("thrown_error") == "NullPointerException"
	proof["null_unit_stage_unit_x"] = r2.get("thrown_stage") == "delegate_unit_x" and r2.get("alpha_forwarded") == 1.0
	var r3 := _run({"delegate_throws": true})
	proof["delegate_throw_propagates"] = r3.get("thrown_error") == "DelegateThrow" and r3.get("thrown_stage") == "delegate" and r3.get("ops") == r1.get("ops")
	proof["alpha_exactly_one_float"] = typeof(r1.get("alpha_forwarded")) == TYPE_FLOAT and r1.get("alpha_forwarded") == 1.0
	proof["shadow_before_alpha_overload"] = r1.get("thrown_stage") == null and r3.get("thrown_stage") == "delegate"
	proof["no_rotation_read_here"] = r2.get("ops").size() == 1 and r2.get("ops")[0].size() == 3
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_UNIT_TYPE_DRAW_SOFT_SHADOW_PROOF " + JSON.stringify(proof))
	get_tree().quit()
