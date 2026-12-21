extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var parent_stats := {"playtime": 10}
	var own_stats := {"playtime": 3}
	var r0 := state.source_planet_stats_state({"name": "sun"}, parent_stats, own_stats)
	proof["parent_leg"] = is_same(r0.get("stats"), parent_stats)
	proof["from_parent_true"] = r0.get("from_parent") == true
	var r1 := state.source_planet_stats_state(null, parent_stats, own_stats)
	proof["own_leg"] = is_same(r1.get("stats"), own_stats)
	proof["from_parent_false"] = r1.get("from_parent") == false
	var r2 := state.source_planet_stats_state({}, parent_stats, own_stats)
	proof["empty_parent_dict_is_present"] = is_same(r2.get("stats"), parent_stats)
	var r3 := state.source_planet_stats_state(null, {}, own_stats)
	proof["own_identity"] = is_same(r3.get("stats"), own_stats) and r3.get("stats").get("playtime") == 3
	var r4 := state.source_planet_stats_state("sun", parent_stats, {})
	proof["string_parent_present"] = is_same(r4.get("stats"), parent_stats)
	var r5 := state.source_planet_stats_state(null, parent_stats, {})
	proof["empty_own_stats"] = r5.get("stats") == {} and r5.get("from_parent") == false
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_PLANET_STATS_PROOF " + JSON.stringify(proof))
	get_tree().quit()
