extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_team_entries_load_state()
	proof["ops_empty"] = r0.get("ops") == []
	proof["entries_empty"] = r0.get("entries") == []
	proof["error_null"] = r0.get("error") == null
	var r1 := state.source_team_entries_load_state()
	proof["repeat_identical"] = r1 == r0
	proof["result_keys_exact"] = r0.keys() == ["ops", "entries", "error"]
	proof["no_team_entries_created"] = r0.get("entries").size() == 0 and r1.get("entries").size() == 0
	var r2 := state.source_team_entries_load_state()
	proof["idempotent_third_call"] = r2 == r0 and r2.get("ops").size() == 0
	r0.get("ops").append("mutated")
	proof["fresh_arrays_each_call"] = r1.get("ops") == [] and r2.get("ops") == []
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_TEAM_ENTRIES_LOAD_PROOF " + JSON.stringify(proof))
	get_tree().quit()
