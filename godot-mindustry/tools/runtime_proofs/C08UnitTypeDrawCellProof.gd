extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var base := {"unit_null": false, "apply_color_throws": false, "cell_color": "cell_token", "cell_color_throws": false, "cell_region": "region_token", "unit_x": 10.0, "unit_y": 20.0, "unit_rotation": 45.0, "rect_throws": false}
	var run := func(over: Dictionary) -> Dictionary:
		var d := base.duplicate()
		d.merge(over, true)
		return state.source_unit_type_draw_cell_state(d["unit_null"], d["apply_color_throws"], d["cell_color"], d["cell_color_throws"], d["cell_region"], d["unit_x"], d["unit_y"], d["unit_rotation"], d["rect_throws"])
	var r1: Dictionary = run.call({})
	proof["full_op_order"] = r1.get("ops") == [["apply_color"], ["draw_color", "cell_token"], ["draw_rect", "region_token", 10.0, 20.0, -45.0], ["draw_reset"]] and r1.get("thrown_error") == null
	proof["rect_angle_rotation_minus_90"] = r1.get("rect_angle") == -45.0
	var r2: Dictionary = run.call({"apply_color_throws": true})
	proof["apply_color_throw_cuts_rest"] = r2.get("ops") == [["apply_color"]] and r2.get("thrown_stage") == "apply_color" and r2.get("reset_called") == false
	var r3: Dictionary = run.call({"cell_color_throws": true})
	proof["cell_color_throw_no_color_op"] = r3.get("ops") == [["apply_color"]] and r3.get("thrown_stage") == "cell_color" and r3.get("reset_called") == false
	var r4: Dictionary = run.call({"rect_throws": true})
	proof["rect_throw_skips_reset"] = r4.get("ops").size() == 3 and r4.get("thrown_stage") == "draw_rect" and r4.get("reset_called") == false and r4.get("rect_angle") == -45.0
	var r5: Dictionary = run.call({"unit_null": true})
	proof["unit_null_explodes_in_apply_color"] = r5.get("thrown_error") == "NullPointerException" and r5.get("thrown_stage") == "apply_color" and r5.get("ops") == [["apply_color"]]
	proof["reset_last_on_success"] = r1.get("reset_called") == true and r1.get("ops")[3] == ["draw_reset"]
	proof["color_forwarded_verbatim"] = r1.get("ops")[1] == ["draw_color", "cell_token"]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_UNIT_TYPE_DRAW_CELL_PROOF " + JSON.stringify(proof))
	get_tree().quit()
