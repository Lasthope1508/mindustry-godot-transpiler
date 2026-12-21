extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	proof["key_1"] = state.source_unlockable_content_get_dependencies_state("c").get("ops") == []
	proof["key_2"] = state.source_unlockable_content_get_dependencies_state("c").get("cons_called") == false
	proof["key_3"] = state.source_unlockable_content_get_dependencies_state(null).get("cons") == null
	proof["key_4"] = state.source_unlockable_content_get_dependencies_state("c").get("cons") == "c"
	proof["key_5"] = state.source_unlockable_content_get_dependencies_state(7).get("cons") == 7
	proof["key_6"] = state.source_unlockable_content_get_dependencies_state("c").keys().size() == 3
	proof["key_7"] = state.source_unlockable_content_get_dependencies_state([]).get("ops").size() == 0
	proof["key_8"] = state.source_unlockable_content_get_dependencies_state("c").get("missing") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_UNLOCKABLE_CONTENT_GET_DEPENDENCIES_PROOF " + JSON.stringify(proof))
	get_tree().quit()
