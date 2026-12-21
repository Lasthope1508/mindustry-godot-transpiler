extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_mirror_filter_mirror_state(10, 10, 2.0, 3.0, 45, true, 0.0, 0.0, 1.0, 1.0)
	proof["rotational_rotate"] = r0.get("p") == Vector2(7, 6) and r0.get("rotational") == true and r0.get("a") == null and r0.get("angle_evaluated") == false
	var r1 := state.source_mirror_filter_mirror_state(10, 8, 2.0, 3.0, 45, false, 0.0, 0.0, 1.0, 1.0)
	proof["rotational_uneven_angle"] = r1.get("p") == Vector2(7, 4) and r1.get("rotational") == true and r1.get("angle_evaluated") == true
	var r2 := state.source_mirror_filter_mirror_state(10, 10, 2.0, 0.0, 45, false, 0.0, 0.0, 1.0, 1.0)
	proof["square_reflect"] = r2.get("p") == Vector2(0, 2) and r2.get("a") == 0.0 and r2.get("b") == 1.0
	var r3 := state.source_mirror_filter_mirror_state(10, 10, 2.0, 3.0, 0, false, 5.0, 0.0, 5.0, 10.0)
	proof["vertical_line"] = r3.get("p") == Vector2(8, 3) and r3.get("a") == -1.0 and r3.get("b") == 0.0
	var r4 := state.source_mirror_filter_mirror_state(10, 10, 1.0, 0.0, 0, false, 0.0, 0.0, 2.0, 1.0)
	proof["diagonal_line"] = absf(r4.get("p").x - 0.6) < 0.000001 and absf(r4.get("p").y - 0.8) < 0.000001 and absf(float(r4.get("a")) - 0.6) < 0.000001
	var r5 := state.source_mirror_filter_mirror_state(10, 8, 2.0, 3.0, 90, false, 0.0, 4.0, 10.0, 4.0)
	proof["angle_multiple_90"] = r5.get("rotational") == false and r5.get("p") == Vector2(2, 5)
	var r6 := state.source_mirror_filter_mirror_state(10, 10, 2.0, 3.0, 0, false, 1.0, 1.0, 1.0, 1.0)
	proof["degenerate_nan"] = is_nan(r6.get("p").x) and is_nan(float(r6.get("a")))
	var r7 := state.source_mirror_filter_mirror_state(10, 10, 1.0, 2.0, 0, false, 0.0, 0.0, 2.0, 1.0)
	proof["old_point_both_axes"] = absf(r7.get("p").x - 2.2) < 0.000001 and absf(r7.get("p").y + 0.4) < 0.000001
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_MIRROR_FILTER_MIRROR_PROOF " + JSON.stringify(proof))
	get_tree().quit()
