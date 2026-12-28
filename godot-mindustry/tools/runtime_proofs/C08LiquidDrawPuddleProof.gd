extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var base := {"puddle_null": false, "amount": 70.0, "x": 0.0, "y": 0.0, "content_id": 7, "color": Color(0.5, 0.25, 0.1, 0.9), "light_color": Color(1, 1, 1, 0.5), "tile_null": false, "floor_null": false, "floor_is_liquid": false, "time": 0.0, "throw_at": ""}
	var run := func(over: Dictionary) -> Dictionary:
		var d := base.duplicate()
		d.merge(over, true)
		return state.source_liquid_draw_puddle_state(d["puddle_null"], d["amount"], d["x"], d["y"], d["content_id"], d["color"], d["light_color"], d["tile_null"], d["floor_null"], d["floor_is_liquid"], d["time"], d["throw_at"])
	var r1: Dictionary = run.call({})
	# f=clamp(70/(70/1.5))=1; ops color, main r8, 3 loop r5, reset, light
	proof["main_and_loop_circles"] = r1.get("ops").size() == 7 and r1.get("ops")[1][0] == "fill_circle" and absf(r1.get("ops")[1][3] - 8.0) < 0.000001 and absf(r1.get("ops")[2][3] - 5.0) < 0.000001 and r1.get("ops")[5] == ["draw_color_reset"] and r1.get("ops")[6][0] == "light" and absf(r1.get("ops")[6][3] - 30.0) < 0.000001 and absf(r1.get("ops")[6][5] - 0.72) < 0.000001 and r1.get("light_drawn") == true
	var r2: Dictionary = run.call({"amount": 35.0, "floor_is_liquid": true})
	var r2b: Dictionary = run.call({"amount": 35.0})
	proof["f_clamp_smag"] = absf(r2.get("f") - 0.75) < 0.000001 and absf(r2.get("smag") - 0.8) < 0.000001 and r2b.get("smag") == 0.0 and absf(r2b.get("ops")[1][1]) < 0.000001 and absf(r2b.get("ops")[1][2]) < 0.000001
	# seed 7 draws: angle 30.90645, dist 4.99532 -> center ~(4.286, 2.566), smag 0
	proof["rand_seed_sequence"] = absf(r1.get("ops")[2][1] - 4.286) < 0.01 and absf(r1.get("ops")[2][2] - 2.566) < 0.01
	var r4: Dictionary = run.call({"light_color": Color(1, 1, 1, 0.001)})
	var r4b: Dictionary = run.call({"amount": 0.0})
	proof["light_gate_strict"] = r4.get("light_drawn") == false and r4b.get("light_drawn") == false and r4b.get("f") == 0.0
	var r5: Dictionary = run.call({"puddle_null": true})
	proof["puddle_null_explodes"] = r5.get("thrown_error") == "NullPointerException" and r5.get("thrown_stage") == "puddle_amount" and r5.get("ops") == [] and r5.get("f") == null
	var r6: Dictionary = run.call({"tile_null": true})
	proof["tile_null_explodes"] = r6.get("thrown_stage") == "tile_floor" and r6.get("ops") == [] and absf(r6.get("f") - 1.0) < 0.000001
	var shifted: Color = r1.get("ops")[0][1]
	proof["color_shift_value"] = absf(shifted.r - 0.45) < 0.001 and absf(shifted.g - 0.225) < 0.001 and absf(shifted.b - 0.09) < 0.001 and absf(shifted.a - 0.9) < 0.000001
	var r8: Dictionary = run.call({"throw_at": "loop_circle"})
	proof["loop_throw_keeps_ops"] = r8.get("thrown_stage") == "loop_circle" and r8.get("ops").size() == 3 and r8.get("light_drawn") == false
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_LIQUID_DRAW_PUDDLE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
