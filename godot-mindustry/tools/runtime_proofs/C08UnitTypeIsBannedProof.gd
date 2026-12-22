extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	proof["banned_true"] = state.source_unit_type_is_banned_state(true, "dagger").get("is_banned") == true
	proof["banned_false"] = state.source_unit_type_is_banned_state(false, "dagger").get("is_banned") == false
	proof["bool_not_int"] = typeof(state.source_unit_type_is_banned_state(true, "x").get("is_banned")) == TYPE_BOOL
	proof["ops_carries_self"] = state.source_unit_type_is_banned_state(true, "dagger").get("ops") == [["is_banned", "dagger"]]
	proof["ops_single"] = state.source_unit_type_is_banned_state(false, "x").get("ops").size() == 1
	proof["repeat_call_same"] = state.source_unit_type_is_banned_state(true, "x") == state.source_unit_type_is_banned_state(true, "x")
	proof["null_self_still_delegates"] = state.source_unit_type_is_banned_state(true, null).get("is_banned") == true
	var inp := "dagger"
	state.source_unit_type_is_banned_state(true, inp)
	proof["input_unchanged"] = inp == "dagger"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_UNIT_TYPE_IS_BANNED_PROOF " + JSON.stringify(proof))
	get_tree().quit()
