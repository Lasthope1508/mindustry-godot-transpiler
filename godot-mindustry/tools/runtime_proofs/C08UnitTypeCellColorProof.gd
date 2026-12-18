extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")


func _close(a: float, b: float) -> bool:
	return absf(a - b) < 0.000001


func _ready() -> void:
	var proof: Dictionary = {}
	var team := Color(0.2, 0.4, 0.6, 0.8)
	# full health: f=1, absin magnitude 0, amount 1 -> team color exactly.
	var r0 := state.source_unit_type_cell_color_state(1.0, team, 123.0)
	proof["full_health_team_color"] = r0.get("color") == team and r0.get("f") == 1.0 and r0.get("amount") == 1.0
	# zero health at time 0: absin = (0+1)/2 * 1 = 0.5, amount 0.5 from black.
	var r1 := state.source_unit_type_cell_color_state(0.0, team, 0.0)
	var c1: Color = r1.get("color")
	proof["zero_health_half_absin"] = _close(r1.get("amount"), 0.5) and _close(c1.r, 0.1) and _close(c1.g, 0.2) and _close(c1.b, 0.3)
	# healthf above 1 clamps to 1.
	var r2 := state.source_unit_type_cell_color_state(2.5, team, 0.0)
	proof["clamp_above_one"] = r2.get("f") == 1.0 and r2.get("color") == team
	# healthf below 0 clamps to 0.
	var r3 := state.source_unit_type_cell_color_state(-0.75, team, 0.0)
	proof["clamp_below_zero"] = r3.get("f") == 0.0 and _close(r3.get("amount"), 0.5)
	# scl = max(f*5, 1): floor at low health, scaled at high health.
	var r4 := state.source_unit_type_cell_color_state(0.1, team, 0.0)
	var r5 := state.source_unit_type_cell_color_state(0.5, team, 0.0)
	proof["scl_floor_and_scale"] = r4.get("scl") == 1.0 and r5.get("scl") == 2.5 and _close(r5.get("amount"), 0.75)
	# absin varies with time: sin(pi/2)=1 at time=scl*pi gives full magnitude.
	var r6 := state.source_unit_type_cell_color_state(0.0, team, PI)
	proof["absin_time_variation"] = _close(r6.get("amount"), 1.0) and r6.get("color") == team
	# alpha lerps from black alpha 1 toward team alpha.
	proof["alpha_lerp"] = _close(c1.a, 0.9)
	# NaN healthf propagates through clamp/max/absin/lerp (Java semantics).
	var r7 := state.source_unit_type_cell_color_state(NAN, team, 0.0)
	var c7: Color = r7.get("color")
	proof["nan_healthf_propagates"] = is_nan(r7.get("f")) and is_nan(r7.get("amount")) and is_nan(c7.r) and is_nan(c7.a)
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_UNIT_TYPE_CELL_COLOR_PROOF " + JSON.stringify(proof))
	get_tree().quit()
