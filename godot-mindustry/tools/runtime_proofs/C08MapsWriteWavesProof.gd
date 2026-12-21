extends Node

const state := preload("res://src/game/SourceMapsState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_maps_write_waves_state(false, [], -1, "")
	proof["null_groups"] = r0.get("waves") == "[]" and r0.get("ops") == [] and r0.get("completed") == true
	var r1 := state.source_maps_write_waves_state(true, [], -1, "")
	proof["empty_groups"] = r1.get("waves") == "[]" and r1.get("ops").size() == 3
	var r2 := state.source_maps_write_waves_state(true, ["{\"type\":\"dagger\"}"], -1, "")
	proof["single_group"] = r2.get("waves") == "[{\"type\":\"dagger\"}]"
	var r3 := state.source_maps_write_waves_state(true, ["{\"a\":1}", "{\"b\":2}"], -1, "")
	proof["multi_group"] = r3.get("waves") == "[{\"a\":1},{\"b\":2}]"
	proof["ops_order"] = r3.get("ops") == [["set_writer"], ["write_array_start"], ["write_object_start", "SpawnGroup", "SpawnGroup"], ["group_write", 0], ["write_object_end"], ["write_object_start", "SpawnGroup", "SpawnGroup"], ["group_write", 1], ["write_object_end"], ["write_array_end"]]
	var r4 := state.source_maps_write_waves_state(true, ["{\"a\":1}", "{\"b\":2}"], 1, "boom")
	proof["throw_partial"] = r4.get("waves") == null and r4.get("completed") == false and r4.get("error") == "boom" and not r4.get("ops").has(["write_array_end"])
	var r5 := state.source_maps_write_waves_state(true, [null], -1, "")
	proof["null_group_npe"] = r5.get("waves") == null and r5.get("error") == "NullPointerException" and r5.get("ops").has(["write_object_start", "SpawnGroup", "SpawnGroup"])
	proof["object_class_args"] = r2.get("ops")[2] == ["write_object_start", "SpawnGroup", "SpawnGroup"]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_MAPS_WRITE_WAVES_PROOF " + JSON.stringify(proof))
	get_tree().quit()
