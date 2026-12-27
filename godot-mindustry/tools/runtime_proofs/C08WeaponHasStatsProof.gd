extends Node

const state := preload("res://src/game/SourceWeaponsCoreState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"display": true, "unit_type": "unit_type_token"}
	d.merge(over, true)
	return state.source_weapon_has_stats_state(d["display"], d["unit_type"])


func _ready() -> void:
	var proof: Dictionary = {}
	proof["display_true_returns_true"] = _run({}).get("has_stats") == true
	proof["display_false_returns_false"] = _run({"display": false}).get("has_stats") == false
	proof["null_unit_type_still_returns_display"] = _run({"unit_type": null}).get("has_stats") == true
	proof["null_unit_type_display_false"] = _run({"display": false, "unit_type": null}).get("has_stats") == false
	proof["unit_type_token_ignored"] = _run({"unit_type": {"kind": "other"}}).get("has_stats") == true and _run({"display": false, "unit_type": {"kind": "other"}}).get("has_stats") == false
	proof["unit_type_ignored_flag_true"] = _run({}).get("unit_type_ignored") == true and _run({"unit_type": null}).get("unit_type_ignored") == true
	proof["display_echoed"] = _run({}).get("display") == true and _run({"display": false}).get("display") == false
	proof["result_tracks_display_only"] = _run({"display": true, "unit_type": null}).get("has_stats") != _run({"display": false, "unit_type": "x"}).get("has_stats")
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_WEAPON_HAS_STATS_PROOF " + JSON.stringify(proof))
	get_tree().quit()
