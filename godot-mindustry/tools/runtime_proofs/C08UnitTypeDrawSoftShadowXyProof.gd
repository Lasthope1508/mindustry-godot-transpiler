extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var base := {"x": 10.0, "y": 20.0, "rotation": 45.0, "alpha": 2.0, "region_null": false, "region_width": 30, "region_height": 10, "region_scale": 2.0, "draw_scl": 0.5, "soft_shadow_scl": 1.5, "soft_shadow_region": "soft_token", "draw_xscl": 2.0, "draw_yscl": 0.5, "rect_throws": false}
	var run := func(over: Dictionary) -> Dictionary:
		var d := base.duplicate()
		d.merge(over, true)
		return state.source_unit_type_draw_soft_shadow_xy_state(d["x"], d["y"], d["rotation"], d["alpha"], d["region_null"], d["region_width"], d["region_height"], d["region_scale"], d["draw_scl"], d["soft_shadow_scl"], d["soft_shadow_region"], d["draw_xscl"], d["draw_yscl"], d["rect_throws"])
	var r1: Dictionary = run.call({})
	# color alpha 0.4*2=0.8 unclamped; size=max(30,10)*(2*0.5)*1.5=45; rect 45*1.6*2=144 x 45*1.6*0.5=36
	proof["color_alpha_unclamped"] = absf(r1.get("color_alpha") - 0.8) < 0.00001 and r1.get("ops")[0][0] == "draw_color"
	proof["size_max_region_scl"] = absf(r1.get("size") - 45.0) < 0.00001
	proof["rect_dims_xscl_yscl"] = absf(r1.get("rect_width") - 144.0) < 0.0001 and absf(r1.get("rect_height") - 36.0) < 0.0001 and r1.get("ops")[1][0] == "draw_rect"
	var r2: Dictionary = run.call({"region_null": true})
	proof["region_null_after_color"] = r2.get("thrown_error") == "NullPointerException" and r2.get("thrown_stage") == "region_width" and r2.get("ops").size() == 1 and r2.get("size") == null and r2.get("reset_called") == false
	var r3: Dictionary = run.call({"rect_throws": true})
	proof["rect_throw_skips_reset"] = r3.get("thrown_error") == "DrawRectThrow" and r3.get("thrown_stage") == "draw_rect" and r3.get("reset_called") == false and r3.get("ops").size() == 2
	proof["reset_last"] = r1.get("reset_called") == true and r1.get("ops").size() == 3 and r1.get("ops")[2] == ["draw_reset"] and r1.get("thrown_error") == null
	var r4: Dictionary = run.call({"alpha": -1.0})
	proof["alpha_negative_passes"] = absf(r4.get("color_alpha") + 0.4) < 0.00001 and r4.get("thrown_error") == null
	proof["rotation_minus_90"] = r1.get("rect_angle") == -45.0
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_UNIT_TYPE_DRAW_SOFT_SHADOW_XY_PROOF " + JSON.stringify(proof))
	get_tree().quit()
