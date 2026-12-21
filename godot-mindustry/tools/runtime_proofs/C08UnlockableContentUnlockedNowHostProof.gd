extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	proof["key_1"] = state.source_unlockable_content_unlocked_now_host_state(false, false).get("unlocked_now_host") == true
	proof["key_2"] = state.source_unlockable_content_unlocked_now_host_state(false, false).get("host_evaluated") == false
	proof["key_3"] = state.source_unlockable_content_unlocked_now_host_state(false, true).get("host_evaluated") == false
	proof["key_4"] = state.source_unlockable_content_unlocked_now_host_state(true, true).get("unlocked_now_host") == true
	proof["key_5"] = state.source_unlockable_content_unlocked_now_host_state(true, false).get("unlocked_now_host") == false
	proof["key_6"] = state.source_unlockable_content_unlocked_now_host_state(true, true).get("host_evaluated") == true
	proof["key_7"] = state.source_unlockable_content_unlocked_now_host_state(true, false).get("host_evaluated") == true
	proof["key_8"] = state.source_unlockable_content_unlocked_now_host_state(false, true).get("unlocked_now_host") == true
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_UNLOCKABLE_CONTENT_UNLOCKED_NOW_HOST_PROOF " + JSON.stringify(proof))
	get_tree().quit()
