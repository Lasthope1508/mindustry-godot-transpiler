extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	proof["key_1"] = state.source_unlockable_content_locked_state(true).get("locked") == false
	proof["key_2"] = state.source_unlockable_content_locked_state(false).get("locked") == true
	proof["key_3"] = state.source_unlockable_content_locked_state(true).keys() == ["locked"]
	proof["key_4"] = state.source_unlockable_content_locked_state(false).keys().size() == 1
	proof["key_5"] = state.source_unlockable_content_locked_state(true).get("missing") == null
	proof["key_6"] = state.source_unlockable_content_locked_state(false).get("locked") is bool
	proof["key_7"] = state.source_unlockable_content_locked_state(true).get("locked") is bool
	proof["key_8"] = not state.source_unlockable_content_locked_state(true).get("locked")
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_UNLOCKABLE_CONTENT_LOCKED_PROOF " + JSON.stringify(proof))
	get_tree().quit()
