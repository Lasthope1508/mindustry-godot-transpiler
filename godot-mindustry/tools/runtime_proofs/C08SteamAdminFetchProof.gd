extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_steam_admin_fetch_state()
	proof["delegate_op"] = r0.get("ops") == [["fetch", false]]
	proof["cache_bust_false"] = r0.get("cache_bust") == false
	proof["single_op"] = r0.get("ops").size() == 1
	proof["result_shape"] = r0.keys() == ["ops", "cache_bust"]
	proof["idempotent"] = state.source_steam_admin_fetch_state() == r0
	proof["bool_type"] = typeof(r0.get("cache_bust")) == TYPE_BOOL
	proof["repeat_stable"] = state.source_steam_admin_fetch_state().get("ops") == [["fetch", false]]
	proof["no_inputs"] = r0.get("ops")[0].size() == 2
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_STEAM_ADMIN_FETCH_PROOF " + JSON.stringify(proof))
	get_tree().quit()
