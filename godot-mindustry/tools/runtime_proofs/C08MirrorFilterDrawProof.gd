extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")

func _run(over: Dictionary) -> Dictionary:
	var d := {"image_null": false, "image_width": 200.0, "image_height": 100.0, "drawable_null": false, "drawable_min_width": 50.0, "drawable_min_height": 50.0, "angle": 90, "image_x": 10.0, "image_y": 20.0, "scl_thickness": 6.0, "tmp_v1_before_x": 1.0, "tmp_v1_before_y": 2.0, "tmp_v2_before_x": 3.0, "tmp_v2_before_y": 4.0, "stroke_throws": false, "line_throws": false}
	d.merge(over, true)
	return state.source_mirror_filter_draw_state(d["image_null"], d["image_width"], d["image_height"], d["drawable_null"], d["drawable_min_width"], d["drawable_min_height"], d["angle"], d["image_x"], d["image_y"], d["scl_thickness"], d["tmp_v1_before_x"], d["tmp_v1_before_y"], d["tmp_v2_before_x"], d["tmp_v2_before_y"], d["stroke_throws"], d["line_throws"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["center_line_endpoints_and_ops"] = r1.get("image_get_width") == 100.0 and r1.get("image_get_height") == 50.0 and r1.get("size") == 100.0 and r1.get("vsize") == Vector2(50, 50) and r1.get("tmp_v1") == Vector2(160, 70) and r1.get("tmp_v2") == Vector2(60, 70) and r1.get("ops") == [["super_draw"], ["scaling_fit", 50.0, 50.0, 100.0, 50.0], ["trns", 0, 100.0], ["clip_half_line", -50.0, -50.0, 50.0, 50.0], ["stroke", 6.0, "accent"], ["line", 160.0, 70.0, 60.0, 70.0], ["draw_reset"]] and r1.get("reset_called") == true and r1.get("thrown_error") == null
	var r2 := _run({"image_null": true})
	proof["image_null_super_draw_no_throw_then_get_width"] = r2.get("ops") == [["super_draw"]] and r2.get("thrown_stage") == "image_get_width" and r2.get("tmp_v1") == Vector2(1, 2) and r2.get("tmp_v2") == Vector2(3, 4) and r2.get("vsize") == null and r2.get("reset_called") == false
	var r3 := _run({"drawable_null": true})
	proof["drawable_null_after_size"] = r3.get("image_get_width") == 100.0 and r3.get("size") == 100.0 and r3.get("thrown_stage") == "drawable_get_min_width" and r3.get("ops") == [["super_draw"]] and r3.get("tmp_v1") == Vector2(1, 2)
	var r4 := _run({"drawable_min_width": 200.0})
	proof["scaling_fit_wide_source"] = r4.get("vsize") == Vector2(100, 25) and r4.get("tmp_v1") == Vector2(210, 70) and r4.get("tmp_v2") == Vector2(10, 70) and r4.get("thrown_error") == null
	var r5 := _run({"drawable_min_width": 0.0, "drawable_min_height": 0.0})
	var v5: Vector2 = r5.get("vsize")
	var t5: Vector2 = r5.get("tmp_v1")
	proof["zero_min_size_nan_vsize"] = is_nan(v5.x) and is_nan(v5.y) and is_nan(t5.x) and r5.get("reset_called") == true and r5.get("thrown_error") == null
	var r6 := _run({"image_height": 200.0, "drawable_min_width": 100.0, "drawable_min_height": 100.0, "angle": 45, "image_x": 0.0, "image_y": 0.0})
	var a6: Vector2 = r6.get("tmp_v1")
	var b6: Vector2 = r6.get("tmp_v2")
	proof["angle_45_diagonal_clip"] = absf(a6.x - 200.0) < 0.01 and absf(a6.y) < 0.01 and absf(b6.x) < 0.01 and absf(b6.y - 200.0) < 0.01
	var r7 := _run({"stroke_throws": true})
	proof["stroke_throw_skips_line_reset"] = r7.get("thrown_stage") == "lines_stroke" and r7.get("reset_called") == false and r7.get("ops")[r7.get("ops").size() - 1] == ["stroke", 6.0, "accent"] and r7.get("tmp_v1") == Vector2(160, 70)
	var r8 := _run({"line_throws": true})
	proof["line_throw_skips_reset"] = r8.get("thrown_stage") == "lines_line" and r8.get("reset_called") == false and r8.get("ops")[r8.get("ops").size() - 1] == ["line", 160.0, 70.0, 60.0, 70.0]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_MIRROR_FILTER_DRAW_PROOF " + JSON.stringify(proof))
	get_tree().quit()
