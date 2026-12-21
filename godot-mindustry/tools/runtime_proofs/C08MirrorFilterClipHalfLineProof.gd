extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_mirror_filter_clip_half_line_state(2.0, 1.0, -10.0, -10.0, 10.0, 10.0)
	proof["positive_clip"] = r0.get("v") == Vector2(10, 5) and r0.get("scale") == 5.0
	var r1 := state.source_mirror_filter_clip_half_line_state(-6.0, 2.0, -10.0, -10.0, 10.0, 10.0)
	proof["negative_clip"] = absf(r1.get("v").x + 10.0) < 0.000001 and absf(r1.get("v").y - 3.3333333) < 0.000001 and r1.get("x_ratio") == 0.6
	var r2 := state.source_mirror_filter_clip_half_line_state(8.0, 1.0, -10.0, -10.0, 10.0, 10.0)
	proof["x_dominant"] = r2.get("scale") == 1.25 and r2.get("v") == Vector2(10, 1.25)
	var r3 := state.source_mirror_filter_clip_half_line_state(1.0, -8.0, -10.0, -10.0, 10.0, 10.0)
	proof["y_dominant"] = r3.get("scale") == 1.25 and r3.get("v") == Vector2(1.25, -10) and r3.get("y_ratio") == 0.8
	var r4 := state.source_mirror_filter_clip_half_line_state(0.0, 0.0, -10.0, -10.0, 10.0, 10.0)
	proof["zero_vector_nan"] = is_inf(float(r4.get("scale"))) and is_nan(r4.get("v").x)
	var r5 := state.source_mirror_filter_clip_half_line_state(1.0, 1.0, -10.0, -10.0, 0.0, 10.0)
	proof["zero_bound_inf"] = is_inf(float(r5.get("x_ratio"))) and r5.get("scale") == 0.0 and r5.get("v") == Vector2(0, 0)
	var r6 := state.source_mirror_filter_clip_half_line_state(NAN, 1.0, -10.0, -10.0, 10.0, 10.0)
	proof["nan_propagates"] = is_nan(float(r6.get("scale"))) and is_nan(r6.get("v").y)
	var r7 := state.source_mirror_filter_clip_half_line_state(10.0, 0.0, -10.0, -10.0, 10.0, 10.0)
	proof["already_on_edge"] = r7.get("scale") == 1.0 and r7.get("v") == Vector2(10, 0)
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_MIRROR_FILTER_CLIP_HALF_LINE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
