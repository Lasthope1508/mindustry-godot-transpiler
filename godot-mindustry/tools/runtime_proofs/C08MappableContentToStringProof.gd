extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	proof["key_1"] = state.source_mappable_content_to_string_state("copper").get("to_string") == "copper"
	proof["key_2"] = state.source_mappable_content_to_string_state("").get("to_string") == ""
	proof["key_3"] = state.source_mappable_content_to_string_state(null).get("to_string") == null
	proof["key_4"] = state.source_mappable_content_to_string_state("mod-item").get("to_string") == "mod-item"
	proof["key_5"] = state.source_mappable_content_to_string_state("Copper").get("to_string") == "Copper"
	proof["key_6"] = state.source_mappable_content_to_string_state("a b").get("to_string") == "a b"
	proof["key_7"] = state.source_mappable_content_to_string_state("x#1").get("to_string") == "x#1"
	proof["key_8"] = state.source_mappable_content_to_string_state(" lead").get("to_string") == " lead"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_MAPPABLE_CONTENT_TO_STRING_PROOF " + JSON.stringify(proof))
	get_tree().quit()
